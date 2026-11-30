"""Run one candidate chain in an isolated process; write result to pickle."""
import io
import pickle
import sys
from pathlib import Path


def main():
    sys.path.insert(0, str((Path(__file__).resolve().parent / "cpython/Lib")))
    out_path, code_path, seed_path, targets_path = sys.argv[1:5]
    code = Path(code_path).read_text()
    seed = pickle.loads(Path(seed_path).read_bytes())
    targets = set(pickle.loads(Path(targets_path).read_bytes()))
    lines = set()

    def tr(frame, event, arg):
        if event == "line" and Path(frame.f_code.co_filename).name in targets:
            lines.add(frame.f_lineno)
        return tr

    old_stdin = sys.stdin
    sys.stdin = io.StringIO("")
    sys.settrace(tr)
    err = None
    scope = {"fuzz_input": seed}
    try:
        exec(code, scope)
    except BaseException as e:
        err = (type(e).__module__, type(e).__name__)
    finally:
        sys.settrace(None)
        sys.stdin = old_stdin
    results = [k for k in scope if k.startswith("result") and k[6:].isdigit()]
    value = scope[max(results, key=lambda k: int(k[6:]))] if results else None
    marker = (type(value).__name__, repr(value)[:120]) if type(value) in (
        str, bytes, int, float, bool, type(None)
    ) else None
    Path(out_path).write_bytes(pickle.dumps((lines, err, marker)))


if __name__ == "__main__":
    main()
