"""T-AUD-853 (T-AUD-676 D2): the S3 gate type-checks the three boolean C3/C9 OBD flags.

A non-bool flag returns the structured OBD_INPUT_OUT_OF_RANGE abort instead of raising (CHARTER B3).
Tags: NEW fails on the base 57c18af9 (diagnose raised a pydantic ValidationError).
"""

from __future__ import annotations

from typing import Any

import pytest

from wired.composition import diagnose

_FLAGS = (
    "bidirectional_fuel_response_ok_bool",
    "readiness_supported_complete_bool",
    "clear_counters_unsupported_bool",
)


def _case(flag: str, value: Any) -> dict[str, Any]:
    return {
        "vin": "UNKNOWNVIN0000000",
        "gas": {"hc": 20, "co": 0.1, "co2": 14.8, "o2": 0.2, "nox": 50},
        "obd": {
            "engine_rpm": 800,
            "coolant_temp_c": 90.0,
            "shrtft1": 2.0,
            "longft1": 1.0,
            "pid_oxygen_sensor_volts": 0.45,
            "number_of_banks": 1,
            flag: value,
        },
    }


@pytest.mark.parametrize("flag", _FLAGS)
def test_non_bool_flag_aborts(flag: str) -> None:
    """NEW: flag="maybe" gives the OBD_INPUT_OUT_OF_RANGE abort naming the flag, no raise."""
    res = diagnose(_case(flag, "maybe"))
    v = res.diagnostic_verdict
    assert res.execution_meta.degradation_mode == "FATAL_INCOMPLETE"
    assert v.fault_code == "OBD_INPUT_OUT_OF_RANGE"
    assert flag in v.actionable_remediation


@pytest.mark.parametrize("flag", _FLAGS)
@pytest.mark.parametrize("value", [True, False, None])
def test_bool_or_none_flag_passes(flag: str, value: Any) -> None:
    """GUARD: True, False and None pass the gate and return a verdict."""
    res = diagnose(_case(flag, value))
    assert res.diagnostic_verdict.fault_code != "OBD_INPUT_OUT_OF_RANGE"
    assert res.execution_meta.degradation_mode != "FATAL_INCOMPLETE"
