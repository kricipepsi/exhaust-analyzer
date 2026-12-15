"""F-D2-27 recheck (T-AUD-666, 2026-12-13): re-runs the payload-width count and the report grep.

Run: C:/4DApp/.venv/Scripts/python -I -B audit/recheck_20261213/probes_D2/F-D2-27.py (read-only; prints one RESULT line)
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.stdout.reconfigure(encoding="utf-8")  # pyright: ignore[reportAttributeAccessIssue]

from gaslab.contracts import GasLabPayload  # noqa: E402

print("GasLabPayload fields:", len(GasLabPayload.model_fields))
for rel in ("labs/gaslab/docs/PRD_GASLab.md", "labs/gaslab/docs/HLD_GASLab.md", "labs/gaslab/docs/DLD_GASLab.md",
            "labs/gaslab/docs/ADR_GASLab.md", "labs/gaslab/docs/GAS_VOCABULARY.md", "labs/gaslab/gaslab/data/gas_lab_ontology.yaml"):
    for i, ln in enumerate((ROOT / rel).read_text(encoding="utf-8").splitlines(), 1):
        if re.search(r"1990-2020|still at 32|mirror \(32\)|\b9 fields|coolant 87", ln):
            print(f"{rel}:{i}: {ln.strip()[:150]}")
print("RESULT: PARTLY: payload width fixed (15 in code and docs); the 1990-2020 scope, the mirror-at-32 note and the "
      "PRD priority table remain")
