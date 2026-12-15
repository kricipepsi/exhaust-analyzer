"""T-AUD-864 (T-AUD-774 D7): the narrowband voltage to lambda mapping has a lean zone."""

from __future__ import annotations

import pytest

from comlab.analytics.power_loss_analytics import PowerLossAnalytics


@pytest.mark.parametrize(
    ("volt", "expected"),
    [(0.15, 1.05), (0.39, 1.05), (0.40, 1.00), (0.45, 1.00), (0.50, 1.00), (0.70, 0.95)],
)
def test_three_zone_mapping(volt: float, expected: float) -> None:
    assert PowerLossAnalytics.derive_pre_cat_lambda("HORIZON_LEGACY", pre_cat_narrowband_volt=volt) == expected


def test_lean_voltage_reads_lean() -> None:
    assert PowerLossAnalytics.derive_pre_cat_lambda("HORIZON_LEGACY", pre_cat_narrowband_volt=0.15) > 1.0
