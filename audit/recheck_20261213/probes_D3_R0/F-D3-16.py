"""F-D3-16 recheck (T-AUD-667): non-canonical follow-up statuses (`pending-for-v3`) and FU-1..FU-4 reused across
ledgers with unrelated meanings.
Read-only. Usage (repo root): PYTHONUTF8=1 python -B audit/recheck_20261213/probes_D3_R0/F-D3-16.py"""
from __future__ import annotations

import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[3]
CHECKS = [
    ("FL pending-for-v3", "apps/wired/fl_tasks/FL_PROGRESS.md", r"FL-V3-ORACLE-MW-MISFIRE.*pending-for-v3"),
    ("FL row now", "apps/wired/fl_tasks/FL_PROGRESS.md", r"^\| FL-V3-ORACLE-MW-MISFIRE"),
    ("gaslab FU", "labs/gaslab/tasks/PROGRESS.md", r"^\| FU-[1-4] \|"),
    ("symptomlab_graph FU", "planning/symptomlab_graph/SYMPTOMLAB_GRAPH_PROGRESS.md", r"^\| FU-[1-4] \|"),
]

for label, pattern, rx in CHECKS:
    hits = [f"{p.relative_to(ROOT).as_posix()}:{n}: {line.strip()[:110]} ... {line.strip()[-40:]}"
            for p in sorted(ROOT.glob(pattern))
            for n, line in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), 1)
            if re.search(rx, line)]
    print(f"[{label}] /{rx}/ in {pattern}: " + (f"{len(hits)} hit(s)" if hits else "NOT FOUND"))
    for h in hits[:4]:
        print("   ", h)
