"""Check one v1 test retirement slice (T-AUD-147, 151-155) against codeaudit/v1_test_slices.md.

Run from repo/labs/comlab:  python -I ../../apps/wired/audit_tasks/codeaudit/v1_slice_check.py T-AUD-147
Prints one line per kept or deleted test, then `SLICE OK <row> deleted D kept K` or `SLICE FAIL <row> <n> error(s)`.
A V1_ONLY or MIXED test that is still defined is an error. A kept SHARED test is an error when its body still names
the v1 switch or it takes the v1 module fixture `router` (converted tests use `router_v2`).
"""
import ast
import re
import sys
from pathlib import Path

SLICES = Path(__file__).with_name("v1_test_slices.md")
V1 = re.compile(r"use_v2_registry\s*=\s*False|USE_V2_REGISTRY.{0,4}0|execute_triage_loop")


def rows(row: str) -> list[tuple[str, str, str]]:
    out, on = [], False
    for line in SLICES.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            on = line.startswith(f"## {row} ")
        elif on and line.startswith("| tests/"):
            c = [x.strip() for x in line.strip("|").split("|")]
            out.append((c[0], c[2].strip("`"), c[3]))
    return out


def find(path: Path, name: str) -> ast.AST | None:
    if not path.exists():
        return None
    cls, _, fn = name.rpartition("::")
    tree = ast.parse(path.read_text(encoding="utf-8"))
    scope = tree.body
    if cls:
        scope = next((n.body for n in tree.body if isinstance(n, ast.ClassDef) and n.name == cls), [])
    return next((n for n in scope if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name == fn), None)


def main() -> int:
    row = sys.argv[1]
    tests = rows(row)
    if not tests:
        print(f"SLICE FAIL {row} no tests listed")
        return 1
    errors = deleted = kept = 0
    for file, name, cls in tests:
        path = Path(file)
        node = find(path, name)
        if node is None:
            deleted += 1
            print(f"deleted {file}::{name} ({cls})")
            continue
        kept += 1
        src = ast.get_source_segment(path.read_text(encoding="utf-8"), node) or ""
        args = {a.arg for a in node.args.args}
        why = []
        if cls != "SHARED":
            why.append(f"{cls} still defined")
        if V1.search(src):
            why.append("body names the v1 switch")
        if "router" in args:
            why.append("takes the v1 fixture `router`")
        errors += bool(why)
        print(f"{'ERROR' if why else 'kept'} {file}::{name} ({cls}){': ' + '; '.join(why) if why else ''}")
    if errors:
        print(f"SLICE FAIL {row} {errors} error(s)")
        return 1
    print(f"SLICE OK {row} deleted {deleted} kept {kept}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
