"""F-D3-4 recheck (T-AUD-667): a live assignment (Agy -> T-V3-P4-C5B, done) and two rules that disagree on whether
the assignment or the ledger picks the task.
Read-only. Usage (repo root): PYTHONUTF8=1 python -B audit/recheck_20261213/probes_D3_R0/F-D3-4.py"""
from __future__ import annotations

import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[3]
CHECKS = [
    ("live Agy assignment", ".agent/assignments.md", r"^Agy → T-V3-P4-C5B"),
    ("any uncommented live assignment", ".agent/assignments.md", r"^[A-Z][A-Za-z]+ → T-"),
    ("old AGENTS", "AGENTS.md", r"the `labs/<lab>/tasks/<id>\.md` the manager assigned"),
    ("old START_HERE", "START_HERE.md", r"task ID the manager assigned"),
    ("new AGENTS", "AGENTS.md", r"the one the ledger picks"),
    ("new START_HERE", "START_HERE.md", r"task the ledger picks"),
    ("4DLab rule", "4DLab_CLAUDE.md", r"Run the task the ledger picks"),
]

for label, pattern, rx in CHECKS:
    hits = [f"{p.relative_to(ROOT).as_posix()}:{n}: {line.strip()[:140]}"
            for p in sorted(ROOT.glob(pattern))
            for n, line in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), 1)
            if re.search(rx, line)]
    print(f"[{label}] /{rx}/ in {pattern}: " + (f"{len(hits)} hit(s)" if hits else "NOT FOUND"))
    for h in hits[:6]:
        print("   ", h)
