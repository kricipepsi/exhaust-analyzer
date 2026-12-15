"""F-D3-20 recheck (T-AUD-667): Windows (`C:\\Users\\muto`) and owner-desktop (`/home/m/`) paths in tracked command
blocks, against CLAUDE.md:49 (machine paths live in the git-ignored CLAUDE.local.md).
Read-only. Usage (repo root): PYTHONUTF8=1 python -B audit/recheck_20261213/probes_D3_R0/F-D3-20.py"""
from __future__ import annotations

import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[3]
CHECKS = [
    ("gpf_removal muto", "planning/gpf_removal/GPF_REMOVAL_START_HERE.md", r"C:\\Users\\muto"),
    ("symptomlab_graph muto", "planning/symptomlab_graph/SYMPTOMLAB_GRAPH_START_HERE.md", r"C:\\Users\\muto"),
    ("v7 casesextra", "apps/wired/v7_tasks/*.md", r"/home/m/Desktop/casesextra"),
    ("4DLab /home/m", "4DLab_CLAUDE.md", r"/home/m/"),
    ("CLAUDE /home/m", "CLAUDE.md", r"/home/m/"),
    ("CLAUDE machine-path rule", "CLAUDE.md", r"CLAUDE\.local\.md"),
]

for label, pattern, rx in CHECKS:
    hits = [f"{p.relative_to(ROOT).as_posix()}:{n}: {line.strip()[:120]}"
            for p in sorted(ROOT.glob(pattern))
            for n, line in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), 1)
            if re.search(rx, line)]
    print(f"[{label}] /{rx}/ in {pattern}: " + (f"{len(hits)} hit(s)" if hits else "NOT FOUND"))
    for h in hits[:4]:
        print("   ", h)
