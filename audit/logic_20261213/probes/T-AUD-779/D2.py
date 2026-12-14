"""Probe D2 (T-AUD-779, Lead L1): OBDLivePayload.fuel_system_status is required; the COMLab mirror is Optional."""

from __future__ import annotations

import logging
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "apps" / "wired")]

logging.disable(logging.CRITICAL)

from comlab.schemas.ingestion import OBDLiveDataPayload  # noqa: E402
from obdlab.schemas.payload import OBDLivePayload  # noqa: E402
from pydantic import ValidationError  # noqa: E402

VALID = {
    "engine_warmed": True,
    "rpm_state_bucket": "STABILIZED_IDLE",
    "engine_rpm": 850,
    "coolant_temp_c": 90.0,
    "calculated_engine_load_pct": 20.0,
    "shrtft1": 0.0,
    "longft1": 0.0,
    "total_trim_correction_delta": 0.0,
    "normalized_obd_lambda": 1.0,
    "ve_pct": 80.0,
    "ve_validity": "VALID",
    "trim_analytics_gate": "VALID",
    "maf_status": "REAL_SENSOR_FEED",
    "map_status": "REAL_SENSOR_FEED",
    "o2_failure_mode": "NO_FAULT",
    "fuel_system_status": "CL",
    "intake_air_temp_c": 25.0,
    "throttle_pos_pct": 5.0,
}


def main() -> int:
    OBDLivePayload(**VALID)  # the baseline is valid
    mirror = OBDLiveDataPayload.model_fields["fuel_system_status"]
    try:
        OBDLivePayload(**{**VALID, "fuel_system_status": None})
    except ValidationError as exc:
        print(
            f"REPRO D2 OBDLivePayload(fuel_system_status=None) raises {type(exc).__name__} "
            f"({exc.error_count()} error) vs None accepted, as the COMLab mirror does "
            f"(ingestion.py:372 annotation {mirror.annotation}, default {mirror.default!r})"
        )
        return 0
    print("NOREPRO D2 OBDLivePayload accepts fuel_system_status=None")
    return 1


if __name__ == "__main__":
    sys.exit(main())
