"""F-D2-21 recheck (T-AUD-666, 2026-12-13): re-runs the report scan for STOICHIOMETRIC_BURN in the comlab tests.

Run: C:/4DApp/.venv/Scripts/python -I -B audit/recheck_20261213/probes_D2/F-D2-21.py (read-only; prints one RESULT line)
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.stdout.reconfigure(encoding="utf-8")  # pyright: ignore[reportAttributeAccessIssue]

files = [p.relative_to(ROOT).as_posix() for p in sorted((ROOT / "labs/comlab/tests").rglob("*"))
         if p.suffix in {".py", ".json"} and "STOICHIOMETRIC_BURN" in p.read_text(encoding="utf-8", errors="replace")]
print("\n".join(files))
ing = (ROOT / "labs/comlab/comlab/schemas/ingestion.py").read_text(encoding="utf-8").splitlines()
print("\n".join(f"ingestion.py:{i}: {ln.strip()}" for i, ln in enumerate(ing, 1) if re.match(r"^    chemical_state: str", ln)))
print("RESULT:", "defect reproduces" if files else "defect gone", f"({len(files)} test files)")
