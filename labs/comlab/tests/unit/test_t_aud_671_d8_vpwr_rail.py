"""T-AUD-821 (T-AUD-671 D8): the VPWR rail qualifier is present before detect()'s early returns.

Mutant: the rail check placed after the no-OBD-lambda and Lambda Truth returns; (a) and (b) fail.
"""

from __future__ import annotations

import pytest

from comlab.core.perception_contradiction import QUALIFIER_RAIL_OUT_OF_BAND, detect


def test_low_rail_qualifies_without_obd_lambda():
    """(a) VPWR 10.5 V with no OBD lambda still reports RAIL_OUT_OF_BAND."""
    result = detect(
        lambda_chem=1.00,
        normalized_obd_lambda=None,
        era_lambda_tolerance=0.05,
        control_module_voltage_v=10.5,
        enable_vpwr_gate=True,
    )

    assert QUALIFIER_RAIL_OUT_OF_BAND in result.qualifiers
    assert result.lambda_perception_delta == 0.0
    assert result.bias_verdict is None
    assert result.guard_suppressed is False


def test_low_rail_qualifies_on_lambda_truth_path():
    """(b) VPWR 10.5 V on the Lambda Truth path reports RAIL_OUT_OF_BAND and keeps the guard."""
    result = detect(
        lambda_chem=1.15,
        normalized_obd_lambda=1.00,
        era_lambda_tolerance=0.05,
        control_module_voltage_v=10.5,
        enable_vpwr_gate=True,
    )

    assert QUALIFIER_RAIL_OUT_OF_BAND in result.qualifiers
    assert result.lambda_perception_delta == pytest.approx(-0.15)
    assert result.bias_verdict is None
    assert result.guard_suppressed is True


@pytest.mark.parametrize(
    ("lambda_chem", "normalized_obd_lambda"),
    [(1.00, None), (1.15, 1.00)],
)
def test_healthy_rail_gives_no_qualifier(lambda_chem, normalized_obd_lambda):
    """(c) VPWR 13.8 V is in band: no RAIL_OUT_OF_BAND on either early-return path."""
    result = detect(
        lambda_chem=lambda_chem,
        normalized_obd_lambda=normalized_obd_lambda,
        era_lambda_tolerance=0.05,
        control_module_voltage_v=13.8,
        enable_vpwr_gate=True,
    )

    assert QUALIFIER_RAIL_OUT_OF_BAND not in result.qualifiers
