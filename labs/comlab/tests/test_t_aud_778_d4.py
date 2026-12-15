"""T-AUD-778 D4 (T-AUD-880): `_validate_dtc_list` rejects a DTC with a trailing newline (CHARTER B6)."""

import pytest
from pydantic import ValidationError

from comlab.schemas.ingestion import DTCLabPayload

FREEZE_FRAME = {
    "calculated_load_pct": 20.0, "engine_rpm": 800, "coolant_temp_c": 90.0, "short_term_ft1": 0.0,
    "long_term_ft1": 0.0, "manifold_pressure_kpa": 30.0, "vehicle_speed_kmh": 0, "ignition_advance_deg": 10.0,
    "intake_air_temp_c": 20.0, "maf_gps": 3.0, "throttle_pos_pct": 0.0, "fuel_system_status": "CL",
}


def _payload(dtcs: list[str]) -> dict:
    return {
        "active_mil": True, "mil_flashing": False, "confirmed_dtcs": dtcs,
        "historical_fault_context": "UNKNOWN", "freeze_frame": FREEZE_FRAME,
    }


def test_trailing_newline_rejected() -> None:
    with pytest.raises(ValidationError):
        DTCLabPayload.model_validate(_payload(["P0300\n"]))


def test_plain_code_accepted() -> None:
    assert DTCLabPayload.model_validate(_payload(["P0300"])).confirmed_dtcs == ["P0300"]
