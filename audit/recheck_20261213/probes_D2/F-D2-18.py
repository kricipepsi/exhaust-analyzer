"""F-D2-18 recheck (T-AUD-666, 2026-12-13): re-runs the report's existence checks for the DLD/LLD release-blocker gates.

Run: C:/4DApp/.venv/Scripts/python -I -B audit/recheck_20261213/probes_D2/F-D2-18.py (read-only; prints one RESULT line)
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.stdout.reconfigure(encoding="utf-8")  # pyright: ignore[reportAttributeAccessIssue]

paths = ("scripts/build_validate.py", "labs/comlab/scripts", ".github/workflows", "labs/comlab/tests/fixtures/cases",
         "labs/comlab/tests/fixtures/inbound", "labs/comlab/tests/fixtures/vehicle_dna",
         "labs/comlab/tests/unit/test_ingestion_schema.py", "labs/comlab/tests/unit/test_response_schema.py")
missing = [p for p in paths if not (ROOT / p).exists()]
for p in paths:
    print(p, "MISSING" if p in missing else "EXISTS")
src = "\n".join(p.read_text(encoding="utf-8") for p in (ROOT / "labs/comlab/comlab").rglob("*.py"))
print("run_orchestrator defined:", "def run_orchestrator" in src)
dld = (ROOT / "labs/comlab/docs/COMLab_DLD.md").read_text(encoding="utf-8").splitlines()
for i, ln in enumerate(dld, 1):
    if re.search(r"release blocker|Not implemented \(T-AUD-18c\)", ln):
        print(f"COMLab_DLD.md:{i}: {ln.strip()[:160]}")
print("RESULT:", f"defect reproduces: {len(missing)}/{len(paths)} gate artefacts missing; DLD still calls them release blockers"
      if missing else "defect gone")
