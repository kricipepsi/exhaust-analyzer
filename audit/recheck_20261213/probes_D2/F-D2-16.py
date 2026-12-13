"""F-D2-16 recheck (T-AUD-666, 2026-12-13): re-runs the report script d2_bdd_trace.py comlab.

Run: C:/4DApp/.venv/Scripts/python -I -B audit/recheck_20261213/probes_D2/F-D2-16.py (read-only; prints one RESULT line)
"""
from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.stdout.reconfigure(encoding="utf-8")  # pyright: ignore[reportAttributeAccessIssue]

env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONDONTWRITEBYTECODE="1")
out = subprocess.run([sys.executable, "-B", "audit/scratch/D2/d2_bdd_trace.py", "comlab"], cwd=ROOT,
                     capture_output=True, text=True, encoding="utf-8", env=env).stdout.strip().splitlines()
print("ELSEWHERE:", sum(ln.startswith("ELSEWHERE") for ln in out))
print("RESULT:", out[-1])
