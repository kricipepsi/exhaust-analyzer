"""F-D2-11 recheck (T-AUD-666, 2026-12-13): projects an LLD §3.2-shaped VinDNA (equipment flags only under `emissions`)
through the composition builders that replaced COMLab's projector (0e0f2095).

Run: C:/4DApp/.venv/Scripts/python -I -B audit/recheck_20261213/probes_D2/F-D2-11.py (read-only; prints one RESULT line)
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT), str(ROOT / "apps/ui"), str(ROOT / "apps/wired"), str(ROOT / "labs/comlab")]
sys.stdout.reconfigure(encoding="utf-8")  # pyright: ignore[reportAttributeAccessIssue]

from wired.composition import _build_dtc_dna_view, _build_obd_dna_view  # noqa: E402

vin = {"engine_displacement_liters": 1.6, "cylinder_count": 4, "number_of_banks": 1, "euro_emission_category": "EURO_3",
       "fuel_delivery_type": "PORT_INJECTION", "induction_type": "NATURALLY_ASPIRATED",
       "make": "VW", "model": "Golf", "model_year": 2002, "air_metering_strategy": "MAF_ONLY",
       "resolved_horizon": "HORIZON_ADAPTIVE", "confidence": "HIGH",
       "emissions": {"upstream_o2_type": "NARROWBAND_0_TO_1V", "downstream_o2_present": True,
                     "has_catalyst": False, "egr_equipped": True}}
dtc = _build_dtc_dna_view(vin)
obd = _build_obd_dna_view(vin)
print("dtc emissions:", dtc.emissions if dtc else None, "| obd upstream_o2_type:", obd.upstream_o2_type)
print("top-level flags in the input:", [k for k in ("has_catalyst", "egr_equipped", "upstream_o2_type") if k in vin])
ok = dtc is not None and dtc.emissions.has_catalyst is False and dtc.emissions.egr_equipped is True
print("RESULT:", "defect gone: nested emissions.* flags project" if ok else "defect reproduces")
