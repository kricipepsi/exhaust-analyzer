"""T-AUD-826 (T-AUD-672 D12): ``_maf_per_litre`` abstains below the Stabilised Idle floor (650 rpm).

An engine-off sample (rpm 0) gave MAF per litre 0.0, which matched a low-airflow fault row. The OBDLab wiki SI band is
650-900 RPM, warm; below 650 the ratio means nothing, as above 1100.
Tags: NEW fails on the base (rpm 0 and 600 returned a number).
"""

from __future__ import annotations

import pytest

from registry.integration_shim import _maf_per_litre


@pytest.mark.parametrize("rpm", [0.0, 600.0])
def test_below_si_floor_is_none(rpm: float) -> None:
    assert _maf_per_litre(4.0, 2.0, rpm, 90.0) is None


@pytest.mark.parametrize("rpm", [650.0, 800.0])
def test_inside_si_band_is_a_number(rpm: float) -> None:
    assert _maf_per_litre(4.0, 2.0, rpm, 90.0) == pytest.approx(2.0)
