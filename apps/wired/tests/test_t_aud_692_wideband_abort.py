"""T-AUD-692 R1b: out-of-range wideband lambda aborts cleanly in wired.diagnose.

R1 made OBDLab raise PIDValidationError instead of clamping pid_wideband_equivalence_ratio
outside [_LAMBDA_MIN, _LAMBDA_MAX] (0.7-1.3). R1b ensures diagnose() catches out-of-range
values up front and returns the structured OBD_INPUT_OUT_OF_RANGE abort instead of raising.
"""

from __future__ import annotations

from typing import Any

import pytest

from wired.composition import diagnose

_TRIAGE: dict[str, Any] = {
    "tier_1": "lack_of_power_hesitation",
    "tier_2": "flat_sluggish_always",
    "occurs_during": "always",
    "engine_state": "running",
    "load_state": "idle",
}
_GAS: dict[str, Any] = {
    "hc": 80,
    "co": 0.3,
    "co2": 14.8,
    "o2": 0.3,
    "nox": 50,
    "engine_state": "STABILIZED_IDLE",
}


def _wideband_case(ratio: float) -> dict[str, Any]:
    return {
        "vin": "UNKNOWNVIN0000000",
        "triage": dict(_TRIAGE),
        "gas": dict(_GAS),
        "overrides": {"upstream_o2_type": "WIDEBAND_AFR"},
        "obd": {
            "pid_wideband_equivalence_ratio": ratio,
            "shrtft1": 1.0,
            "longft1": 2.0,
            "engine_rpm": 800,
            "coolant_temp_c": 90.0,
            "number_of_banks": 1,
            "shrtft2": None,
            "longft2": None,
        },
    }


@pytest.mark.parametrize("ratio", [0.65, 1.35])
def test_diagnose_wideband_out_of_range_aborts(ratio: float) -> None:
    """NEW (R1b): 0.65 and 1.35 return OBD_INPUT_OUT_OF_RANGE naming key and range, no raise."""
    res = diagnose(_wideband_case(ratio))
    v = res.diagnostic_verdict
    assert res.execution_meta.degradation_mode == "FATAL_INCOMPLETE"
    assert v.fault_family == "invalid_input"
    assert v.fault_code == "OBD_INPUT_OUT_OF_RANGE"
    assert "pid_wideband_equivalence_ratio" in v.actionable_remediation
    assert "0.7" in v.actionable_remediation
    assert "1.3" in v.actionable_remediation


@pytest.mark.parametrize("ratio", [0.7, 1.3])
def test_diagnose_wideband_in_range_returns_verdict(ratio: float) -> None:
    """PIN (R1b): boundary values 0.7 and 1.3 pass through and return a verdict."""
    res = diagnose(_wideband_case(ratio))
    assert res.execution_meta.degradation_mode != "FATAL_INCOMPLETE"
    assert res.diagnostic_verdict.fault_family != "invalid_input"
