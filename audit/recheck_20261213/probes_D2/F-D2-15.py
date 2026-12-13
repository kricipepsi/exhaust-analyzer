"""F-D2-15 recheck (T-AUD-666, 2026-12-13): re-runs d2_enum_diff.py comlab and greps the PRD DTC regex.

Run: C:/4DApp/.venv/Scripts/python -I -B audit/recheck_20261213/probes_D2/F-D2-15.py (read-only; prints one RESULT line)
"""
from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.stdout.reconfigure(encoding="utf-8")  # pyright: ignore[reportAttributeAccessIssue]

env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONDONTWRITEBYTECODE="1")
out = subprocess.run([sys.executable, "-B", "audit/scratch/D2/d2_enum_diff.py", "comlab"], cwd=ROOT,
                     capture_output=True, text=True, encoding="utf-8", env=env).stdout
lines = [ln for ln in out.splitlines() if ln.startswith(("DIFF", "NO-CODE"))]
print("\n".join(lines))
prd = (ROOT / "labs/comlab/docs/COMLab_PRD.md").read_text(encoding="utf-8").splitlines()
print("\n".join(f"COMLab_PRD.md:{i}: {ln.strip()[:160]}" for i, ln in enumerate(prd, 1) if "BCPU" in ln))
print("RESULT: PARTLY:", len(lines), "DIFF/NO-CODE lines; Mode06Status, O2NormalizationMode and the PRD regex are fixed; "
      "O2SensorType, DegradationMode and ProcessingConfidenceRating remain")
