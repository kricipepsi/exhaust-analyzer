"""R0-3 recheck (T-AUD-667): AGENTS.md rule 5 said "No cross-lab Python imports" with no exception, while ADR-0002
sanctions dnalab -> vinlab + symptomlab. Does rule 5 now name the ADR edge?
Read-only. Usage (repo root): PYTHONUTF8=1 python -B audit/recheck_20261213/probes_D3_R0/R0-3.py"""
from __future__ import annotations

import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[3]
CHECKS = [
    ("rule 5 now", "AGENTS.md", r"No cross-lab Python imports"),
    ("ADR edge named in rule 5", "AGENTS.md", r"ADR-0002"),
    ("ADR itself", "labs/dnalab/docs/ADR_DNALab.md", r"ADR-0002"),
]

for label, pattern, rx in CHECKS:
    hits = [f"{p.relative_to(ROOT).as_posix()}:{n}: {line.strip()[:140]}"
            for p in sorted(ROOT.glob(pattern))
            for n, line in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), 1)
            if re.search(rx, line)]
    print(f"[{label}] /{rx}/ in {pattern}: " + (f"{len(hits)} hit(s)" if hits else "NOT FOUND"))
    for h in hits[:3]:
        print("   ", h)
