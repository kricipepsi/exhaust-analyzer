"""R0-2 recheck (T-AUD-667): COMLab tests import apps/wired (v7, wired, fl_tasks); lab isolation (AGENTS.md rule 5).
Re-runs the baseline probe `audit/tools/isolation.py` (2026-10-17: 4 violations).
Read-only. Usage (repo root): PYTHONUTF8=1 python -B audit/recheck_20261213/probes_D3_R0/R0-2.py"""
from __future__ import annotations

import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
r = subprocess.run([sys.executable, "-B", "audit/tools/isolation.py"], cwd=ROOT, capture_output=True, text=True,
                   encoding="utf-8", errors="replace")
print(r.stdout.strip())
print(f"isolation.py exit {r.returncode}")
