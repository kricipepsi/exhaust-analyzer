"""F-D3-2 recheck (T-AUD-667): the COMLab ledger's first `pending` rows were done tasks; the same staleness in
gaslab FU-1/FU-4 ("open" for work that is done) and REGISTRY_PROGRESS "bump to 73".
Read-only. Usage (repo root): PYTHONUTF8=1 python -B audit/recheck_20261213/probes_D3_R0/F-D3-2.py"""
from __future__ import annotations

import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[3]
CHECKS = [
    ("old comlab :66", "labs/comlab/tasks/PROGRESS.md", r"T-GV2-2` `pending`"),
    ("new comlab :66", "labs/comlab/tasks/PROGRESS.md", r"REG-V2-CHEMSIG-34` `done`"),
    ("comlab pending rows", "labs/comlab/tasks/PROGRESS.md", r"^\|.*\| `?pending`? \|"),
    ("gaslab FU-1/FU-4 still open", "labs/gaslab/tasks/PROGRESS.md", r"^\| FU-[14] \|.*\| open"),
    ("registry bump-to-73 pending", "labs/comlab/registry/docs/REGISTRY_PROGRESS.md", r"bump to 73.*pending|pending.*bump to 73"),
    ("guard value", "apps/wired/wired/registry_guard.py", r"_EXPECTED_RULE_COUNT = "),
]

for label, pattern, rx in CHECKS:
    hits = [f"{p.relative_to(ROOT).as_posix()}:{n}: {line.strip()[:140]}"
            for p in sorted(ROOT.glob(pattern))
            for n, line in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), 1)
            if re.search(rx, line)]
    print(f"[{label}] /{rx}/ in {pattern}: " + (f"{len(hits)} hit(s)" if hits else "NOT FOUND"))
    for h in hits[:6]:
        print("   ", h)
