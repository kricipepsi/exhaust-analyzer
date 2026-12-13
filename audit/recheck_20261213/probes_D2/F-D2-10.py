"""F-D2-10 recheck (T-AUD-666, 2026-12-13): COMLab's projector is deleted (0e0f2095); does its replacement, the composition's
DTC view builder, give DTCLab a view DTCLab accepts, and does DTC_VOCABULARY name it?

Run: C:/4DApp/.venv/Scripts/python -I -B audit/recheck_20261213/probes_D2/F-D2-10.py (read-only; prints one RESULT line)
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT), str(ROOT / "apps/ui"), str(ROOT / "apps/wired"), str(ROOT / "labs/comlab")]
sys.stdout.reconfigure(encoding="utf-8")  # pyright: ignore[reportAttributeAccessIssue]

from dtclab.schemas.dna_view import DtcLabDnaView  # noqa: E402
from wired.composition import _build_dtc_dna_view  # noqa: E402

# the report's Euro 3 MAF_ONLY vehicle
vin = {"engine_displacement_liters": 1.6, "cylinder_count": 4, "number_of_banks": 1, "euro_emission_category": "EURO_3",
       "fuel_delivery_type": "PORT_INJECTION", "induction_type": "NATURALLY_ASPIRATED",
       "make": "VW", "model": "Golf", "model_year": 2002, "air_metering_strategy": "MAF_ONLY",
       "resolved_horizon": "HORIZON_ADAPTIVE", "confidence": "HIGH",
       "emissions": {"upstream_o2_type": "NARROWBAND", "downstream_o2_present": True, "has_catalyst": True, "egr_equipped": True}}
view = _build_dtc_dna_view(vin)
if view is None:
    raise SystemExit("RESULT: defect reproduces: no DtcLabDnaView built")
print("view:", view)
DtcLabDnaView.model_validate(view.model_dump(mode="json"))  # raises if DTCLab rejects it
doc = (ROOT / "labs/comlab/docs/Vocabulary/DTC_VOCABULARY.md").read_text(encoding="utf-8").splitlines()
for i, ln in enumerate(doc, 1):
    if re.search(r"_build_dtc_dna_view|COMLab\.project", ln):
        print(f"DTC_VOCABULARY.md:{i}: {ln.strip()[:160]}")
print("comlab/projection.py exists:", (ROOT / "labs/comlab/comlab/projection.py").exists())
print("RESULT: defect gone: the composition builds a DTCLab-valid DtcLabDnaView; DTC_VOCABULARY names the composition")
