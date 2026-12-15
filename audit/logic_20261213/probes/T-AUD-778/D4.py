"""Probe D4: DTCLabPayload accepts a DTC with a trailing newline (re.match + `$` matches before a final \n)."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
p = str(ROOT / "labs/comlab")
if p not in sys.path:
    sys.path.insert(0, p)

from pydantic import ValidationError  # noqa: E402

from comlab.schemas.ingestion import DTCLabPayload  # noqa: E402

FREEZE_FRAME = {
    "calculated_load_pct": 20.0, "engine_rpm": 800, "coolant_temp_c": 90.0, "short_term_ft1": 0.0,
    "long_term_ft1": 0.0, "manifold_pressure_kpa": 30.0, "vehicle_speed_kmh": 0, "ignition_advance_deg": 10.0,
    "intake_air_temp_c": 20.0, "maf_gps": 3.0, "throttle_pos_pct": 0.0, "fuel_system_status": "CL",
}


def main() -> int:
    try:
        payload = DTCLabPayload.model_validate({
            "active_mil": True, "mil_flashing": False, "confirmed_dtcs": ["P0300\n"],
            "historical_fault_context": "UNKNOWN", "freeze_frame": FREEZE_FRAME,
        })
    except ValidationError:
        print(r"NOREPRO D4 'P0300\n' rejected")
        return 1
    print(
        f"REPRO D4 confirmed_dtcs={payload.confirmed_dtcs!r} accepted vs ValidationError "
        r"(CHARTER B6: every code matches ^[BCPU][0-3][0-9A-F]{3}$; 'P0300\n' == 'P0300' is False downstream)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
