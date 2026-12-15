"""F-D3-15 recheck (T-AUD-667): VINLab/SymptomLab specs outside any ledger; three labs lack the per-lab ledger and
drill that CLAUDE.md promises.
Read-only. Usage (repo root): PYTHONUTF8=1 python -B audit/recheck_20261213/probes_D3_R0/F-D3-15.py"""
from __future__ import annotations

import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[3]
claude = (ROOT / "CLAUDE.md").read_text(encoding="utf-8").splitlines()
print("CLAUDE.md promise:", [f"CLAUDE.md:{n}" for n, line in enumerate(claude, 1) if "Per-lab ledger + drill" in line])
for lab in ("dtclab", "vinlab", "symptomlab"):
    tdir = ROOT / "labs" / lab / "tasks"
    print(f"{lab}: tasks dir={tdir.exists()} PROGRESS.md={(tdir / 'PROGRESS.md').exists()} "
          f"drill={[p.name for p in tdir.glob('*_TASKS_START_HERE.md')]}")
ledgers = [p for p in ROOT.rglob("*PROGRESS*.md") if ".git" not in p.parts]
text = "\n".join(p.read_text(encoding="utf-8", errors="replace") for p in ledgers)
for sid in ("T-VIN-ENG-1", "T-VIN-ENG-2", "T-VIN-FIX-1", "T-VIN-FIX-2", "T-VIN-VREF-1", "T-UI-SYNC-1"):
    print(f"{sid} in a ledger row: {bool(re.search(r'^\|[^\n]*' + re.escape(sid) + r'\b', text, re.M))}")
