"""T-AUD-846 (logic defect T-AUD-674 D14): MAF two-point linearity abstains on a zero theoretical airflow.

Before the fix a zero W_theo set that point's relative error to 0.0, so the delta was invented from the other point.
Tags: NEW fails on the base; PIN passes there and after.
"""

from __future__ import annotations

import pytest

from obdlab.core.maf_linearity import calculate_sensor_error_delta


@pytest.mark.parametrize(("w_stress", "w_idle"), [(0.0, 3.0), (30.0, 0.0), (0.0, 0.0)])
def test_zero_w_theo_abstains(w_stress: float, w_idle: float) -> None:
    """NEW: either theoretical airflow at 0.0 gives None."""
    assert calculate_sensor_error_delta(10.0, w_stress, 3.5, w_idle) is None


def test_positive_w_theo_computes() -> None:
    """PIN: positive theoretical airflows still give a delta."""
    assert calculate_sensor_error_delta(30.0, 30.0, 3.0, 3.0) == 0.0
