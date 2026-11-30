# PROBLEM: tinyfuzz — mất chain gây bug `string.Formatter.format_field`

> Tài liệu bàn giao. Mọi con số dưới đây đều lấy từ lệnh/log thực tế, không phải suy đoán.
> Những chỗ chưa verify được đánh rõ **CHƯA VERIFY**.

---

## 1. Mục tiêu dự án

tinyfuzz là bản re-implement PyRTFuzz, nhưng **thay phần app-diversity của PyGen bằng chain generation kiểu SnakeCharmer**:

```
static AST scan + tracer(test file) -> apisec.json (có input/output type)
        -> buildChains (4 case + BFS AB+BC->ABC)
        -> findEmtpyArgs (resolve arg không phải fuzz point)
        -> correctness analysis (§4.3.3 SnakeCharmer)
        -> valid_harness.py + fuzz.py (L1 driver + L2 worker)
        -> Atheris fuzz
```

- Target: **CPython 3.9.15** (`cpython/Include/patchlevel.h` = `"3.9.15"`), đúng bản paper PyRTFuzz dùng.
- Runtime fuzz: Python 3.14 (`~/venv` có Atheris bản thường: `Setup`/`Fuzz`, **không có** `SetLv2Driver`/`FuzzLv2` của fork PyRTFuzz).

---

## 2. Trạng thái đã đạt

- **Type recovery: 77,38%** — `7013/9063` API có `input_types` hoặc `output_types`.
  Nguồn: bảng `NAME_TYPES` (~1040 tên param → type, học từ XML `CPY_3.9.15_apispec.xml` của PyRTFuzz),
  cộng suy type từ default value và từ expression `return`.
  Con số đo bằng lệnh đếm độc lập trên `apisec.json`.
  Goal "70% type" đã từng đạt và commit (`update mapping for wellknown args names`), sau đó goal bị cancel.
- Pipeline chạy được端到端 (đã có lúc `python3 shit.py build` rc=0, ra ~114 chain hợp lệ).
- Có guard chặn API phá hủy (`chmod`, `remove`, `rmtree`, `unlink`, `rename`, `popen`, ...) và module tương tác (`getpass`, `cmd`, `pydoc`, `tkinter`, ...).
- Correctness analysis chạy mỗi chain trong **subprocess riêng** (`exec_chain.py`, timeout 3s, ghi file pickle) — thay `multiprocessing.Queue` vì bản đó bị `ConnectionResetError`.
- L1 driver so `best_cov` **giữa các chain**, không so `cov` đầu/cuối cùng subprocess (lỗi cũ làm kẹt 1 chain).

---

## 3. Vấn đề hiện tại (cần fix)

### 3.1 Triệu chứng

Chain gây bug gốc **không được sinh ra** nữa.

Bug gốc (PyRTFuzz PoC `MemoryError-string.Formatter.format_field`) đã từng tinyfuzz bắt được trong ~30s với chain dạng **value-flow 2 API**:

```python
import string
result0 = string.capwords(fuzz_input)       # fuzz point ở arg 's' của capwords
arg0 = 6
obj0 = string.Formatter()
result1 = obj0.format_field(arg0, result0)  # output capwords -> format_spec
arg1 = 'foo{1}{}'
result2 = obj0.format(arg1)
```

Atheris mutate `fuzz_input` thành chuỗi số dài → `result0` thành format spec dài → `format_field(6, '3333...')` cấp phát khổng lồ → **MemoryError**.

Chain hiện tại sinh ra chỉ là:

```python
# harness.py block 5969
import string
obj0 = string.Formatter()
arg0 = '^AK>yztq8\t b\r76"P'
result0 = obj0.format_field(fuzz_input, arg0)     # fuzz_input ở 'value'
# harness.py block 5970
result0 = obj0.format_field(arg0, fuzz_input)     # fuzz_input ở 'format_spec'
```

Hai chain này **không phải chain gây bug**: `format_spec` hoặc `value` là chuỗi rác cố định → `ValueError: Unknown format code` ngay → correctness drop (coverage không đổi).

### 3.2 Đã verify bằng lệnh

| Kiểm tra | Kết quả |
|---|---|
| `capwords.output_types` | `{'str'}` |
| `format_field.input_types` | `{'value': {'str'}, 'format_spec': {'str'}}` |
| Type khớp cho case 2 (output→input) | **Có** |
| Link `capwords → format_field` trong `outgoing_links` | **Có, 2 link** (case 2, `target_arg` 0 và 1) |
| Fuzz point `capwords` | Có (`s`, `sep`, type `str`) |
| Fuzz point `format_field` | Có (`value`, `format_spec`, type `str`) |
| `capwords` nằm trong `queue` khi vào BFS | Có, vị trí **133** và **1610** / queue 7831 |
| Vào vòng BFS | Có: `ENTER queue=7831 full=7831 cap=24000` |
| `harness.py` sau build với `max_chains=12000` | **24000 block**, `grep 'capwords.*format_field\|format_field.*capwords'` = **0** |

→ Link có, fuzz point có, BFS vào, **nhưng chain 2 API vẫn không được sinh**.

### 3.3 CHƯA VERIFY

Tại sao BFS không mở link `capwords → format_field` dù link tồn tại và `capwords` ở vị trí 133 — **chưa có câu trả lời**.

Các lần thử debug trước đó đều không lấy được log: override `builtins.print` trong namespace `exec` làm log không ra; lần cuối dùng file log thì lệnh bị `aborted` trước khi có kết quả `VISIT_ALL`. Hiện chưa có dữ liệu để kết luận nguyên nhân.

---

## 4. Các fix đã áp dụng trong `shit.py` (đừng làm lại)

1. `NAME_TYPES` ~1040 rule tên param → type (nhúng thẳng vào `phase1_global`), học từ XML PyRTFuzz.
2. Fallback type từ `defaults` (`ast.literal_eval`) và từ expression `return` (`infer_return`).
3. **Fake `__init__`** cho mọi class không định nghĩa constructor riêng → codegen ra `obj0 = Class()` (trước đây `string.Formatter` mất object, gọi tĩnh `string.Formatter.format_field(...)` → TypeError).
4. `constructors` key theo **`(module, class)`**, không chỉ tên class (có 2 class `Formatter`: `logging` và `string`).
5. Khi không có `constructor_link` → vẫn tạo chain entrypoint riêng (không `continue`).
6. `BLOCK_MODULES` + `BLOCK_FUNCS` chặn API phá hủy/tương tác khỏi fuzz point.
7. `max_chains = 12000`, `queue_limit = 12000`, `bfs_cap = max_chains * 2`; sửa cả 2 chỗ `break` trong BFS để dùng `bfs_cap`.
8. L1 driver: `best_cov` so giữa các chain.
9. `exec_chain.py` worker riêng + `subprocess` (thay multiprocessing).
10. Progress log `print(f"[correctness] {idx}/{len(full_chains)} kept=...", flush=True)` mỗi 100 chain — **không dùng `progressbar`** (ModuleNotFoundError trong venv dùng để build).
11. Guard `sys.stdin = io.StringIO("")` trong correctness (dù worker đã tách process).

---

## 5. Cách chạy pipeline (đúng thứ tự)

```bash
cd /home/hibwyli/UNI/whogiveafuck/tinyfuzz

# 1. Sinh apisec (bắt buộc trước build)
python3 shit.py genspec

# 2. Build chain + correctness + sinh file kết quả
python3 shit.py build < /dev/null > /tmp/opencode/build.log 2>&1
```

- **`harness.py` được ghi ở đầu build**, trước correctness → có thể check chain ngay bằng:
  ```bash
  grep -c '^# Chain' harness.py
  grep -c 'capwords.*format_field\|format_field.*capwords' harness.py
  ```
  `harness.py` ghi trước correctness, nên thời điểm check chain là ngay sau khi build bắt đầu.
- Checkpoint correctness: `valid_harness.jsonl` (mỗi dòng JSON `{"idx":..., "code":...}`), ghi liên tục → nếu kill vẫn giữ được.
- Kết quả cuối: `valid_harness.py`, `fuzz.py`.
- progress: `tail -1 /tmp/opencode/build.log`.

---

## 6. Trạng thái file hiện tại

Đã xóa theo yêu cầu: `apisec.json`, `data.json`, `harness.py`, `valid_harness.py`, `fuzz.py`, `valid_harness.jsonl`, `typespec.pkl`, `typespec_done.txt`, cộng ~23 file rác do fuzz tạo.

Sau đó:
- `python3 shit.py genspec` **đã chạy xong** → `apisec.json` tồn tại lại (`apisec written: 1356 functions`, log `/tmp/opencode/fresh_genspec.log`).
- `python3 shit.py build` chạy riêng → `harness.py` **24000 block** (nhưng vẫn 0 chain `capwords → format_field`).
- Job build đã bị **kill** để không phí thời gian → `valid_harness.py` / `fuzz.py` / checkpoint **chưa được sinh lại từ lần này**.

Source giữ lại: `shit.py`, `tracer.py`, `gentypes.py`, `exec_chain.py`, `har.py`, `asttest.py`, `PLAN.md`, `flow.md`, `README.md`, `shit.md`, `untype.md`, `26FSE-b.pdf`, `cpython/`, `.git`, `.gitignore`.

Quyền thư mục `tinyfuzz` đã khôi phục `755` (từng bị `000` do chain gọi `os.chmod(fuzz_input, 0)` — giờ đã có guard).

---

## 7. Lịch sử lỗi đã gặp (để tránh lặp)

| Lỗi | Nguyên nhân | Trạng thái |
|---|---|---|
| `ModuleNotFoundError: progressbar` | import thừa trong `shit.py` | Đã xóa |
| `ConnectionResetError` multiprocessing.Queue | terminate lúc handshake | Đã thay bằng subprocess + file pickle |
| `NameError: os is not defined` | dùng `os.getpid()` nhưng thiếu import | Đã thêm `import os` |
| Build treo `GetPassWarning` lặp | chain gọi `getpass` / interactive | Đã lọc BLOCK_MODULES |
| Thư mục project thành `000` | chain gọi `os.chmod` | Đã chmod 755 + guard BLOCK_FUNCS |
| Rác file/thư mục tên lạ | chain gọi API ghi file | Đã dọn; guard chặn |
| `apisec.json` mất rule type | tracer/gentypes ghi đè | Chạy `genspec` lại trước build |
| Debug không ra log | override `builtins.print` trong ns exec | Ghi log ra file |
| `CHAINS[index]` KeyError | test bằng chain id cũ | Lấy id từ `CHAINS` hiện tại |
| `SRE module mismatch` | chạy module CPython 3.9 bằng Python 3.14 | Cẩn thận khi chạy fuzz bằng `~/venv` |

---

## 8. Ghi chú về paper (để không hiểu nhầm)

- PyRTFuzz **không có chain đa-API**: mỗi APP = 1 API + lệnh random `Call/Print/For`. Diversity kiểu `A.output → B.arg` là của **SnakeCharmer**, chính là thứ tinyfuzz đang mượn.
- SnakeCharmer correctness drop chain khi: (a) interpreter error trên well-formed input, (b) coverage không đổi giữa các seed, (c) coverage không có dòng mới so với chain trước, (d) trùng chain cũ. Library-raised exception thì không drop.
- 61 bug PyRTFuzz trên CPython: ~35 MemoryError, 7 OOM, 9 RecursionError, 5 HangUp, 5 StackOverflow; 45 unique sau dedup. Phần lớn là input-triggered — direct-API harness đủ bắt, nhưng mất bug ngữ nghĩa kiểu SnakeCharmer.
- tinyfuzz hiện tại **chưa có direct-API harness**; đã thảo luận và quyết định ưu tiên chain trước, không thêm direct-API (dễ làm loãng corpus).
