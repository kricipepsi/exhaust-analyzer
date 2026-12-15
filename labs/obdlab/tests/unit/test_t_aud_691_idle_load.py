"""Unit tests for T-AUD-691: load gate on RPM-only fallback in OBDLab state bucketing."""

import logging

import pytest

from obdlab.core.state_bucketing import compute_bucket
from obdlab.schemas.dna_view import ObdLabDnaView
from obdlab.schemas.vocabulary import RpmStateBucket


def _make_view(**overrides: int) -> ObdLabDnaView:
    return ObdLabDnaView.model_validate({
        "air_metering_strategy": "DUAL_MAF_MAP_CROSSCHECK",
        "upstream_o2_type": "NARROWBAND_0_TO_1V",
        "induction_type": "NATURALLY_ASPIRATED",
        "confidence": "HIGH",
        **overrides,
    })


def test_idle_rpm_with_high_load_is_off_test_point(caplog: pytest.LogCaptureFixture) -> None:
    """P1/P2: 800 rpm at 80% load is outside STABILIZED_IDLE load < 30% -> OFF_TEST_POINT."""
    caplog.set_level(logging.INFO)
    pids = {
        "engine_rpm": 800,
        "calculated_engine_load_pct": 80.0,
        "coolant_temp_c": 90.0,
    }
    bucket = compute_bucket(pids, None)
    assert bucket == RpmStateBucket.OFF_TEST_POINT
    assert "bucket_load_out_of_band" in caplog.text


@pytest.mark.parametrize(
    "pids",
    [
        {"engine_rpm": 800, "coolant_temp_c": 90.0},
        {"engine_rpm": 800, "calculated_engine_load_pct": None, "coolant_temp_c": 90.0},
    ],
)
def test_idle_rpm_with_absent_load_keeps_stabilized_idle(
    pids: dict[str, float | int | None],
    caplog: pytest.LogCaptureFixture,
) -> None:
    """When load is absent (omitted or None), RPM-only pass still returns STABILIZED_IDLE."""
    caplog.set_level(logging.INFO)
    bucket = compute_bucket(pids, None)
    assert bucket == RpmStateBucket.STABILIZED_IDLE
    assert "bucket_load_out_of_band" not in caplog.text


@pytest.mark.parametrize(
    ("rpm", "load", "dna_overrides"),
    [
        (2700, 70.0, {}),
        (2700, 0.0, {}),
        (3700, 80.0, {"stress_idle_rpm_target": 3750}),
    ],
)
def test_other_rules_out_of_band_load_return_off_test_point(
    rpm: int,
    load: float,
    dna_overrides: dict[str, int],
    caplog: pytest.LogCaptureFixture,
) -> None:
    """R1: Present out-of-band load returns OFF_TEST_POINT for every rule (including load=0.0)."""
    caplog.set_level(logging.INFO)
    view = _make_view(**dna_overrides) if dna_overrides else None
    pids = {
        "engine_rpm": rpm,
        "calculated_engine_load_pct": load,
        "coolant_temp_c": 90.0,
    }
    bucket = compute_bucket(pids, view)
    assert bucket == RpmStateBucket.OFF_TEST_POINT
    assert "bucket_load_out_of_band" in caplog.text
