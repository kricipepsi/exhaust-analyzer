"""T-AUD-1071: a healthy de-catted car gets no catalyst fault from ``diagnose``; a compensating trim still gets a fault."""

from __future__ import annotations

import pytest

from wired.composition import diagnose


@pytest.mark.parametrize(("idle_trim", "family"), [
    (0.0, "no_fault"),
    (15.0, "lean_condition"),
    (-15.0, "rich_mixture"),
])
def test_decat_engine_out_idle(idle_trim: float, family: str) -> None:
    raw = {
        "vin": "VF7SA5FR8AW511081",  # HIGH confidence, closed loop
        "triage": {
            "tier_1": "rough_idle_shudder", "tier_2": "constant_vibration_shudder", "occurs_during": "always",
            "engine_state": "running", "load_state": "idle",
        },
        "gas": {"hc": 100, "co": 0.7, "co2": 14.0, "o2": 0.5, "nox": 60, "engine_state": "STABILIZED_IDLE"},
        "obd": {
            "pid_oxygen_sensor_volts": 0.45, "engine_rpm": 800.0, "coolant_temp_c": 90.0, "fuel_system_status": "CL",
            "shrtft1": idle_trim, "longft1": 0.0, "stft_idle_pct": idle_trim, "ltft_idle_pct": 0.0,
            "stft_2500_pct": 0.0, "ltft_2500_pct": 0.0,
        },
        "overrides": {"de_cat": True},
    }
    assert diagnose(raw).diagnostic_verdict.fault_family == family
