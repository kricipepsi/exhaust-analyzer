"""Probe D5: no path in build_corpus produces disposition 'relabel' or sets relabel_to (dead branch and counter)."""

from __future__ import annotations

import ast
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
SRC = ROOT / "labs/comlab/registry/tools/build_corpus.py"


def main() -> int:
    tree = ast.parse(SRC.read_text(encoding="utf-8"))
    producers = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "CaseMeta":
            for kw in node.keywords:
                if kw.arg == "relabel_to":
                    producers += 1
                # A non-literal disposition could carry 'relabel'; count it as a producer.
                if kw.arg == "disposition" and not (isinstance(kw.value, ast.Constant)
                                                    and kw.value.value != "relabel"):
                    producers += 1
    # Re-cut by Cowork (T-AUD-906): removing the unproduced 'relabel' disposition is the other accepted fix.
    relabel_declared = any(
        isinstance(n, ast.Constant) and n.value == "relabel" for n in ast.walk(tree)
    )
    if producers == 0 and not relabel_declared:
        print("NOREPRO D5 the 'relabel' disposition is gone (no producer needed)")
        return 1
    if producers == 0:
        print("REPRO D5 CaseMeta(disposition='relabel' or relabel_to=...) producers=0 "
              "vs >=1 (Disposition literal, relabel_count, main() keeps 'relabel' rows)")
        return 0
    print("NOREPRO D5")
    return 1


if __name__ == "__main__":
    sys.exit(main())
