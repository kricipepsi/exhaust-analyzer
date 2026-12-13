"""F-D3-14 recheck (T-AUD-667): done rows whose recorded deliverables are missing (T-SHIP-2 spec; gate blocks of
T-GV2-16, T-SHIP-5, T-PREP-WIRE-1; the T-GV2-6d study). Gate test as in audit/scratch/D3/ledgers.py progress_note().
Read-only. Usage (repo root): PYTHONUTF8=1 python -B audit/recheck_20261213/probes_D3_R0/F-D3-14.py"""
from __future__ import annotations

import pathlib
import subprocess

ROOT = pathlib.Path(__file__).resolve().parents[3]
spec = ROOT / "apps/wired/ship_tasks/T-SHIP-2_scoreboard_synthetic_split.md"
print(f"T-SHIP-2 spec {spec.relative_to(ROOT).as_posix()}: {'present' if spec.exists() else 'MISSING'}")
for note in ("labs/gaslab/tasks/progress_notes/T-GV2-16.md", "apps/wired/ship_tasks/progress_notes/T-SHIP-5.md",
             "apps/wired/wiring_prep_tasks/progress_notes/T-PREP-WIRE-1.md"):
    p = ROOT / note
    up = p.read_text(encoding="utf-8", errors="replace").upper() if p.exists() else ""
    print(f"{note}: exists={p.exists()} VERIFICATION GATE={'VERIFICATION GATE' in up} CODE REVIEW={'CODE REVIEW' in up}")
files = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True).stdout.splitlines()
print("STUDY_ecu_fault_gas_signatures_merge.md tracked:", [f for f in files if f.endswith("STUDY_ecu_fault_gas_signatures_merge.md")])
