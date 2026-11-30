"""Type recovery PyRTFuzz-style: trace tests, update spec objects in place."""
import inspect
import os
import signal
import sys
import threading
from pathlib import Path

import pickle

LIB = Path("cpython/Lib").resolve()
BUILT_LIB = Path(os.__file__).resolve().parent   # Lib của python đang chạy tracer
TESTS = LIB / "test"
SPEC = Path("apisec.json")
DONE = Path("typespec_done.txt")
LIMIT = int(os.getenv("TYPESPEC_LIMIT", "0"))

spec = pickle.loads(SPEC.read_bytes())
apis = spec["functions"] + [m for c in spec["classes"] for m in c["functions"]]
for api in apis:
    api.setdefault("input_types", {})
    api.setdefault("output_types", set())
    api.setdefault("input_values", {})

by_file = {}
for api in apis:
    by_file.setdefault(api["api_id"][0], []).append(api)

done = set(DONE.read_text().splitlines()) if DONE.exists() else set()
hits = set()


def spec_path(fn):
    fn = Path(fn).resolve()
    if LIB in fn.parents:
        return str(fn)
    if BUILT_LIB in fn.parents:
        mapped = LIB / fn.relative_to(BUILT_LIB)
        return str(mapped) if mapped.exists() else None
    return None


def module_name(filename):
    rel = Path(filename).resolve()
    if BUILT_LIB in rel.parents:
        rel = LIB / rel.relative_to(BUILT_LIB)
    rel = rel.relative_to(LIB)
    return ".".join(rel.with_suffix("").parts)


def tracer(frame, event, arg):
    fn = Path(frame.f_code.co_filename).resolve()
    if TESTS in fn.parents:
        return tracer
    mapped = spec_path(fn)
    if mapped is None:
        return tracer
    fn = mapped
    mod = module_name(fn)
    if mod.startswith("_"):
        return tracer
    name = frame.f_code.co_name
    if name == "<module>":
        return tracer
    api = None
    self_obj = frame.f_locals.get("self")
    cls_name = self_obj.__class__.__name__ if self_obj is not None else None
    cands = by_file.get(str(fn), [])
    if cls_name:
        api = next((x for x in cands
                    if x["api_id"][1] == f"{cls_name}.{name}"), None)
    if api is None:
        api = next((x for x in cands if x["api_id"][1] == name), None)
    if api is None and cls_name:
        api = next((x for x in cands
                    if x["api_id"][1].endswith(f".{cls_name}.{name}")), None)
    if api is None:
        return tracer
    hits.add(id(api))
    if event == "call":
        info = inspect.getargvalues(frame)
        for p in info.args:
            if p in ("self", "cls"):
                continue
            value = info.locals[p]
            api["input_types"].setdefault(p, set()).add(type(value).__name__)
            vals = api["input_values"].setdefault(p, [])
            if type(value) in (str, int, float, bool, bytes, type(None)) and len(vals) < 8:
                vals.append(value)
    elif event == "return":
        api["output_types"].add(type(arg).__name__)
    return tracer


def save():
    SPEC.write_bytes(pickle.dumps(spec))
    DONE.write_text("\n".join(sorted(done)))


files = sorted(p for p in TESTS.rglob("test*.py"))
print("test files:", len(files), "done:", len(done), flush=True)

sys.path.insert(0, str(LIB))
signal.signal(signal.SIGALRM, lambda *_: (_ for _ in ()).throw(TimeoutError()))
count = 0
for path in files:
    rel = str(path)
    if rel in done:
        continue
    if LIMIT and count >= LIMIT:
        break
    count += 1
    g = {"__file__": rel, "__name__": "__main__", "__package__": None}
    signal.alarm(20)
    sys.settrace(tracer)
    threading.settrace(tracer)
    try:
        exec(compile(path.read_bytes(), rel, "exec"), g, g)
    except BaseException:
        pass
    finally:
        sys.settrace(None)
        threading.settrace(None)
        signal.alarm(0)
    done.add(rel)
    if count % 20 == 0:
        save()
        print("processed:", count, "hits:", len(hits), flush=True)

save()
print("done. hits:", len(hits),
      "typed APIs:", sum(1 for x in apis if x.get("input_types")), flush=True)
