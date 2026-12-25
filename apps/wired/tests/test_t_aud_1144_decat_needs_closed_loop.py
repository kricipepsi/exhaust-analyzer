"""T-AUD-1144: a de-catted car gets no healthy verdict from ``diagnose`` unless OBDLab proves closed loop.

Tags: NEW fails on the base (no_fault on an unproven loop); PIN passes on the base and after.
"""

from __future__ import annotations

import pytest

from wired.composition import diagnose

_ABSENT = object()  # the OBD block has no fuel status
_NO_OBD = object()  # the form has no OBD block


def _raw(status) -> dict:
    obd = {
        "pid_oxygen_sensor_volts": 0.45, "engine_rpm": 800.0, "coolant_temp_c": 90.0,
        "shrtft1": 0.0, "longft1": 0.0, "stft_idle_pct": 0.0, "ltft_idle_pct": 0.0,
        "stft_2500_pct": 0.0, "ltft_2500_pct": 0.0,
    }
    if status is not _ABSENT:
        obd["fuel_system_status"] = status
    raw = {
        "vin": "VF7SA5FR8AW511081",
        "triage": {
            "tier_1": "rough_idle_shudder", "tier_2": "constant_vibration_shudder", "occurs_during": "always",
            "engine_state": "running", "load_state": "idle",
        },
        "gas": {"hc": 100, "co": 0.7, "co2": 14.0, "o2": 0.5, "nox": 60, "engine_state": "STABILIZED_IDLE"},
        "obd": obd,
        "overrides": {"de_cat": True},
    }
    if status is _NO_OBD:
        del raw["obd"]
    return raw


@pytest.mark.parametrize("status", ["OL_FAULT", _ABSENT, _NO_OBD])
def test_unproven_loop_is_not_no_fault(status):
    """NEW: a faulted open loop, an unknown loop status or no OBD data gives no healthy verdict."""
    assert diagnose(_raw(status)).diagnostic_verdict.fault_family != "no_fault"


def test_proven_closed_loop_is_no_fault():
    """PIN: fuel status CL with a VALID trim gate keeps the healthy verdict."""
    assert diagnose(_raw("CL")).diagnostic_verdict.fault_family == "no_fault"
