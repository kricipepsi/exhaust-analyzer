"""T-AUD-1085: rich gas with idle-only positive trims is a false-lean reading, never a lean condition (LC-001 on the base)."""

from __future__ import annotations

import copy

import pytest

from wired import diagnose

from test_composition import _WIDEBAND_RAW


@pytest.mark.parametrize(("hc", "co2", "code", "score"), [(100, 12.2, "SF-002", 0.95), (200, 12.5, "EL-001", 0.901)])
def test_rich_gas_with_high_idle_trims_is_not_lean(hc, co2, code, score) -> None:
    raw = copy.deepcopy(_WIDEBAND_RAW)
    gas = {"hc": hc, "co": 4.0, "co2": co2, "o2": 0.2, "nox": 30}
    raw["gas"].update(gas, lambda_measured=0.88, lambda_2500=0.88, **{f"{k}_high": v for k, v in gas.items()})
    raw["obd"].pop("pid_wideband_equivalence_ratio", None)
    raw["obd"].update(
        pid_oxygen_sensor_volts=0.15, mass_airflow_gps=3.0, fuel_system_status="CL",
        shrtft1=0.0, longft1=22.0, stft_idle_pct=0.0, ltft_idle_pct=22.0, stft_2500_pct=0.0, ltft_2500_pct=0.0,
    )
    raw.setdefault("overrides", {})["upstream_o2_type"] = "NARROWBAND"
    verdict = diagnose(raw).diagnostic_verdict
    assert verdict.fault_code == code
    assert verdict.confidence_score == pytest.approx(score)
    assert not any(s.fault_family == "lean_condition" for s in verdict.differential_siblings)
