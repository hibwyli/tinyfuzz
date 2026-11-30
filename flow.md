1. API spec — static AST scan toàn Lib + tracer chạy test*.py để gom type/value → apisec.json. (Đang chạy lại kiểu PyRTFuzz: ghi thẳng vào spec.)
2. Nối API — buildChains tạo 4 loại cạnh: case 1/2 (output→input), case 3 (shared arg), case 4 (shared object).
3. BFS — từ fuzz point, đi theo outgoing links: AB + BC → ABC, tối đa 5 API / 1000 chain.
4. Resolve arg — findEmtpyArgs điền arg còn thiếu: observed value từ test file (50%) hoặc random/constructor, có retry khi fail.
5. Chain → source — chain_to_source dùng AST sinh code: arg0 = ..., obj0 = ..., result0 = ..., import đúng module theo api_id.
6. Correctness analysis (§4.3.3) — đây là chỗ bạn chưa rõ:
- Với mỗi chain, chạy exec(chain, fuzz_input=seed) trên các seed lấy từ observed values của chính fuzz point + vài giá trị fallback.
- Theo dõi 3 tín hiệu:
- interpreter error trên well-formed seed → drop chain (retry tối đa 3 lần, re-roll arg).
- library error → coi là expected, không drop; exception trên invalid seed → gom vào expected_exceptions (filter cho harness).
- coverage variation (coverage đổi giữa các seed) + novel coverage (dòng code mới so với chain trước) → giữ; ngược lại drop.
- Kết quả: valid_harness.py.
7. Sinh fuzz.py — 1 file, 2 chế độ:
- python fuzz.py: L1 driver — random chain → spawn subprocess chạy Atheris với budget → đọc cov: đầu/cuối + returncode → cov tăng thì giữ chain/tăng budget, cov đứng thì đổi chain, crash thì ghi artifact rồi đổi chain.
- python fuzz.py --chain=N: L2 worker — Atheris thuần, TestOneInput(data) chạy đúng chain N, exception filter từ apisec.
