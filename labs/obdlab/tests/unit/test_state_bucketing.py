"""Unit tests for OBDLab engine state bucketing (curb, high idle, stress idle)."""

import logging

import pytest

from obdlab.core.state_bucketing import compute_bucket
from obdlab.schemas.dna_view import ObdLabDnaView
from obdlab.schemas.vocabulary import RpmStateBucket


def _make_pids(engine_rpm: int) -> dict[str, float | int]:
    return {
        "engine_rpm": engine_rpm,
        "calculated_engine_load_pct": 25.0,
        "coolant_temp_c": 90.0,
    }


def _make_view(**overrides: int) -> ObdLabDnaView:
    return ObdLabDnaView.model_validate({
        "air_metering_strategy": "DUAL_MAF_MAP_CROSSCHECK",
        "upstream_o2_type": "NARROWBAND_0_TO_1V",
        "induction_type": "NATURALLY_ASPIRATED",
        "confidence": "HIGH",
        **overrides,
    })


def test_curb_idle_default_band_when_view_none(caplog) -> None:
    caplog.set_level(logging.INFO)
    bucket = compute_bucket(_make_pids(800), None)
    assert bucket == RpmStateBucket.STABILIZED_IDLE
    assert "bucket_fallback" not in caplog.text


def test_curb_idle_per_vehicle_dna_value(caplog) -> None:
    caplog.set_level(logging.INFO)
    bucket = compute_bucket(_make_pids(1050), _make_view(idle_rpm_low=1000))
    assert bucket == RpmStateBucket.STABILIZED_IDLE
    assert "bucket_fallback" not in caplog.text


def test_high_idle_default_band_when_view_none() -> None:
    assert compute_bucket(_make_pids(2700), None) == RpmStateBucket.REGULATORY_HIGH_IDLE


def test_high_idle_default_excludes_2400_when_view_none() -> None:
    assert compute_bucket(_make_pids(2400), None) != RpmStateBucket.REGULATORY_HIGH_IDLE


def test_high_idle_per_vehicle_dna_value() -> None:
    bucket = compute_bucket(_make_pids(2300), _make_view(idle_rpm_high=2427))
    assert bucket == RpmStateBucket.REGULATORY_HIGH_IDLE


def test_high_idle_floor_blocks_below_2000_even_within_dna_band() -> None:
    bucket = compute_bucket(_make_pids(1950), _make_view(idle_rpm_high=2100))
    assert bucket != RpmStateBucket.REGULATORY_HIGH_IDLE


def test_stress_idle_per_vehicle_dna_value() -> None:
    bucket = compute_bucket(_make_pids(3700), _make_view(stress_idle_rpm_target=3750))
    assert bucket == RpmStateBucket.STRESS_IDLE


@pytest.mark.parametrize("rpm", [1500, 2400])
def test_off_test_point_when_rpm_matches_no_band(rpm: int, caplog) -> None:
    caplog.set_level(logging.INFO)
    bucket = compute_bucket(_make_pids(rpm), None)
    assert bucket == RpmStateBucket.OFF_TEST_POINT
    assert "bucket_fallback" in caplog.text


@pytest.mark.parametrize(
    ("rpm", "load", "expected"),
    [
        (800, 35.0, RpmStateBucket.STABILIZED_IDLE),
        (2700, 50.0, RpmStateBucket.REGULATORY_HIGH_IDLE),
    ],
)
def test_out_of_band_load_keeps_rpm_test_point(
    rpm: int, load: float, expected: RpmStateBucket, caplog
) -> None:
    caplog.set_level(logging.INFO)
    pids = {**_make_pids(rpm), "calculated_engine_load_pct": load}
    bucket = compute_bucket(pids, None)
    assert bucket == expected
    assert "bucket_load_out_of_band" in caplog.text
