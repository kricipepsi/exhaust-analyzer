"""T-AUD-1083: narrowband zone-mapped readings suppress SF-001 unless gas is opposite-side."""

from __future__ import annotations

import copy

import pytest
from test_composition import _WIDEBAND_RAW

from wired import diagnose

_HEALTHY_GAS: dict[str, float | int] = {
    "hc": 15,
    "hc_high": 10,
    "co": 0.05,
    "co_high": 0.05,
    "co2": 15.2,
    "co2_high": 15.3,
    "o2": 0.1,
    "o2_high": 0.1,
    "nox": 20,
    "nox_high": 30,
    "lambda_measured": 1.0,
    "lambda_2500": 1.0,
}

_LEAN_GAS: dict[str, float | int] = {
    **_HEALTHY_GAS,
    "hc": 40,
    "co2": 14.0,
    "co2_high": 14.0,
    "o2": 1.5,
    "o2_high": 1.5,
    "lambda_measured": 1.07,
    "lambda_2500": 1.07,
}


def _build_case(
    gas: dict[str, float | int],
    *,
    is_wideband: bool,
    reading: float,
    long_trim: float,
) -> dict:
    raw = copy.deepcopy(_WIDEBAND_RAW)
    raw["gas"].update(gas)
    raw["obd"].update(
        {
            "shrtft1": 0.0,
            "longft1": long_trim,
            "stft_idle_pct": 0.0,
            "ltft_idle_pct": long_trim,
            "stft_2500_pct": 0.0,
            "ltft_2500_pct": long_trim,
            "mass_airflow_gps": 3.0,
        }
    )
    raw["obd"].pop("pid_wideband_equivalence_ratio", None)
    raw["obd"].pop("pid_oxygen_sensor_volts", None)
    if is_wideband:
        raw["obd"]["pid_wideband_equivalence_ratio"] = reading
        raw["overrides"] = {"upstream_o2_type": "WIDEBAND_LAMBDA"}
    else:
        raw["obd"]["pid_oxygen_sensor_volts"] = reading
        raw["overrides"] = {"upstream_o2_type": "NARROWBAND"}
    return raw


@pytest.mark.parametrize(
    ("gas", "is_wideband", "reading", "long_trim", "expected_fault", "expected_bias"),
    [
        pytest.param(_HEALTHY_GAS, False, 0.66, 0.0, "OPTIMAL_HEALTH", None, id="NEW-healthy-nb-0.66V-T0"),
        pytest.param(_HEALTHY_GAS, False, 0.75, 0.0, "OPTIMAL_HEALTH", None, id="NEW-healthy-nb-0.75V-T0"),
        pytest.param(_HEALTHY_GAS, False, 0.75, -12.0, "OPTIMAL_HEALTH", None, id="NEW-healthy-nb-0.75V-T-12"),
        pytest.param(_HEALTHY_GAS, False, 0.30, 0.0, "OPTIMAL_HEALTH", None, id="PIN-healthy-nb-0.30V-T0"),
        pytest.param(
            _HEALTHY_GAS, False, 1.00, 0.0, "SF-001", "O2_SENSOR_BIASED_HIGH", id="PIN-healthy-nb-1.00V-T0"
        ),
        pytest.param(
            _LEAN_GAS, False, 0.80, -12.0, "SF-001", "O2_SENSOR_BIASED_HIGH", id="PIN-lean-nb-0.80V-T-12"
        ),
        pytest.param(
            _HEALTHY_GAS, True, 0.90, 0.0, "SF-001", "O2_SENSOR_BIASED_HIGH", id="PIN-healthy-wb-0.90-T0"
        ),
    ],
)
def test_zone_reading_bias_through_diagnose(
    gas: dict[str, float | int],
    is_wideband: bool,
    reading: float,
    long_trim: float,
    expected_fault: str,
    expected_bias: str | None,
) -> None:
    raw = _build_case(gas, is_wideband=is_wideband, reading=reading, long_trim=long_trim)

    result = diagnose(raw)

    assert result.diagnostic_verdict.fault_code == expected_fault
    assert result.performance_analytics.o2_sensor_bias_verdict == expected_bias
