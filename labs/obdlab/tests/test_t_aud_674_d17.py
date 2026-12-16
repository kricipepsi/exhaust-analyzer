"""T-AUD-674 D17: bucketing logs bucket_load_out_of_band only when load is present.

Before the fix, the RPM-only pass logged bucket_load_out_of_band before it tested
load_present, so an RPM-only match with no load logged a misleading record.
"""
from __future__ import annotations

import logging

import pytest

from obdlab.core.state_bucketing import compute_bucket
from obdlab.schemas.vocabulary import RpmStateBucket


@pytest.mark.parametrize(
    "pids",
    [
        {"engine_rpm": 800, "coolant_temp_c": 90.0},
        {"engine_rpm": 800, "calculated_engine_load_pct": None, "coolant_temp_c": 90.0},
    ],
)
def test_rpm_only_match_without_load_logs_no_out_of_band(
    pids: dict[str, float | int | None], caplog: pytest.LogCaptureFixture
) -> None:
    caplog.set_level(logging.INFO, logger="obdlab.core.state_bucketing")
    bucket = compute_bucket(pids, None)
    assert bucket == RpmStateBucket.STABILIZED_IDLE
    assert not any("bucket_load_out_of_band" in r.getMessage() for r in caplog.records)


def test_rpm_only_match_with_out_of_band_load_still_logs(caplog: pytest.LogCaptureFixture) -> None:
    caplog.set_level(logging.INFO, logger="obdlab.core.state_bucketing")
    bucket = compute_bucket(
        {"engine_rpm": 800, "calculated_engine_load_pct": 80.0, "coolant_temp_c": 90.0}, None
    )
    assert bucket == RpmStateBucket.OFF_TEST_POINT
    assert any("bucket_load_out_of_band" in r.getMessage() for r in caplog.records)
