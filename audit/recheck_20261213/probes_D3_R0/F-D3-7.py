"""F-D3-7 recheck (T-AUD-667): boot docs inherit infra from the off-mount root `4DLab/CLAUDE.md` and the obsolete
`.sandbox-py` ritual, against 4DLab_CLAUDE.md ("There is no .sandbox-py").
Read-only. Usage (repo root): PYTHONUTF8=1 python -B audit/recheck_20261213/probes_D3_R0/F-D3-7.py"""
from __future__ import annotations

import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[3]
CHECKS = [
    ("root docs: legacy pointer", "*.md", r"`4DLab/CLAUDE\.md`"),
    ("HARNESS: legacy pointer", "harness/HARNESS_START_HERE.md", r"4DLab/CLAUDE\.md"),
    ("gaslab ledger: legacy pointer", "labs/gaslab/tasks/PROGRESS.md", r"4DLab/CLAUDE\.md"),
    ("Vault packs: legacy pointer", "Vault/tasks/*_START_HERE.md", r"4DLab/CLAUDE\.md"),
    ("comlab ledger: sandbox-py", "labs/comlab/tasks/PROGRESS.md", r"\.sandbox-py/bin/python3\.14"),
    ("4DLab: no sandbox", "4DLab_CLAUDE.md", r"There is no `\.sandbox-py`"),
    ("AGENTS: bare python3", "AGENTS.md", r"`python3 (scripts|_skills)/"),
]

for label, pattern, rx in CHECKS:
    hits = [f"{p.relative_to(ROOT).as_posix()}:{n}: {line.strip()[:140]}"
            for p in sorted(ROOT.glob(pattern))
            for n, line in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), 1)
            if re.search(rx, line)]
    print(f"[{label}] /{rx}/ in {pattern}: " + (f"{len(hits)} hit(s)" if hits else "NOT FOUND"))
    for h in hits[:6]:
        print("   ", h)
