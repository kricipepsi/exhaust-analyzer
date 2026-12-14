"""Probe D7: render_case_library.main computes meta_family_counts from corpus_meta.json and never reads it."""

from __future__ import annotations

import ast
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
SRC = ROOT / "labs/comlab/registry/tools/render_case_library.py"


def main() -> int:
    tree = ast.parse(SRC.read_text(encoding="utf-8"))
    fn = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "main")
    # A read is a Load of the name outside the assignments that build it (the dict init and the item store).
    builders = [n for n in ast.walk(fn) if isinstance(n, ast.Assign)
                and any("meta_family_counts" in ast.unparse(t) for t in n.targets)]
    inside = {id(x) for b in builders for x in ast.walk(b)}
    reads = [n for n in ast.walk(fn) if isinstance(n, ast.Name) and n.id == "meta_family_counts"
             and isinstance(n.ctx, ast.Load) and id(n) not in inside]
    if builders and not reads:
        print(f"REPRO D7 meta_family_counts reads=0 (builders={len(builders)}) vs >=1 read")
        return 0
    print("NOREPRO D7")
    return 1


if __name__ == "__main__":
    sys.exit(main())
