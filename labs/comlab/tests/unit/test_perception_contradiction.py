"""Unit tests for perception-contradiction detector.

Covers the 5 cases in T-FX-6 Success criteria plus edge cases.
"""

from __future__ import annotations

import pytest

from comlab.core.perception_contradiction import (
    detect,
    select_perception_lambda,
    PerceptionContradictionResult,
    QUALIFIER_RAIL_OUT_OF_BAND,
)
from comlab.schemas.vocabulary import ChemicalSignature


# -- Case 1: within tolerance → no bias, delta reported --------------------


def test_no_bias_when_within_tolerance():
    """lambda_chem ≈ normalized_obd_lambda → no bias finding, delta reported."""
    result = detect(lambda_chem=1.00, normalized_obd_lambda=1.01, era_lambda_tolerance=0.05)
    assert isinstance(result, PerceptionContradictionResult)
    assert result.lambda_perception_delta == pytest.approx(0.01)
    assert result.bias_verdict is None
    assert result.guard_suppressed is False
    assert result.qualifiers == ()  # T-AUD-1033 review: no retired qualifier comes back


def test_no_bias_exact_match():
    """Exact match → zero delta, no bias."""
    result = detect(lambda_chem=1.00, normalized_obd_lambda=1.00, era_lambda_tolerance=0.02)
    assert result.lambda_perception_delta == pytest.approx(0.0)
    assert result.bias_verdict is None
    assert result.guard_suppressed is False


def test_no_bias_at_tolerance_boundary():
    """Delta exactly at tolerance → no bias (must exceed, not equal)."""
    result = detect(lambda_chem=1.00, normalized_obd_lambda=1.05, era_lambda_tolerance=0.05)
    assert result.bias_verdict is None


# -- Case 2: OBD lambda lean by > tolerance → O2_SENSOR_BIASED_LOW --------


def test_biased_low_when_obd_lean():
    """normalized_obd_lambda lean by > tolerance → O2_SENSOR_BIASED_LOW."""
    result = detect(lambda_chem=1.00, normalized_obd_lambda=1.12, era_lambda_tolerance=0.02)
    assert result.lambda_perception_delta == pytest.approx(0.12)
    assert result.bias_verdict is ChemicalSignature.O2_SENSOR_BIASED_LOW
    assert result.guard_suppressed is False


def test_biased_low_modern_tight_tolerance():
    """MODERN era (tolerance=0.02) — small divergence triggers bias."""
    result = detect(lambda_chem=0.99, normalized_obd_lambda=1.02, era_lambda_tolerance=0.02)
    assert result.lambda_perception_delta == pytest.approx(0.03)
    assert result.bias_verdict is ChemicalSignature.O2_SENSOR_BIASED_LOW


# -- Case 3: OBD lambda rich by > tolerance → O2_SENSOR_BIASED_HIGH ----------


def test_biased_high_when_obd_rich():
    """normalized_obd_lambda rich by > tolerance → O2_SENSOR_BIASED_HIGH."""
    result = detect(lambda_chem=1.00, normalized_obd_lambda=0.88, era_lambda_tolerance=0.02)
    assert result.lambda_perception_delta == pytest.approx(-0.12)
    assert result.bias_verdict is ChemicalSignature.O2_SENSOR_BIASED_HIGH
    assert result.guard_suppressed is False
    assert result.qualifiers == ()  # T-AUD-1033 review: no retired qualifier comes back


def test_biased_high_legacy_wide_tolerance():
    """LEGACY era (tolerance=0.10) — only large divergence triggers."""
    # Just below tolerance → no bias
    result = detect(lambda_chem=1.00, normalized_obd_lambda=0.91, era_lambda_tolerance=0.10)
    assert result.bias_verdict is None
    # Well below tolerance → bias
    result = detect(lambda_chem=1.00, normalized_obd_lambda=0.85, era_lambda_tolerance=0.10)
    assert result.bias_verdict is ChemicalSignature.O2_SENSOR_BIASED_HIGH


# -- Case 4: Lambda Truth guard — suppress when gas chemistry deeply abnormal


def test_guard_suppresses_when_lambda_chem_low():
    """lambda_chem < 0.90 → bias suppressed (real rich mixture dominates)."""
    result = detect(lambda_chem=0.82, normalized_obd_lambda=1.12, era_lambda_tolerance=0.02)
    assert result.guard_suppressed is True
    assert result.bias_verdict is None
    # delta still reported for UI transparency
    assert result.lambda_perception_delta == pytest.approx(0.30)
    assert result.qualifiers == ()  # T-AUD-1033 review: no retired qualifier comes back


def test_guard_suppresses_when_lambda_chem_high():
    """lambda_chem > 1.10 → bias suppressed (real lean mixture dominates)."""
    result = detect(lambda_chem=1.18, normalized_obd_lambda=0.88, era_lambda_tolerance=0.02)
    assert result.guard_suppressed is True
    assert result.bias_verdict is None
    assert result.lambda_perception_delta == pytest.approx(-0.30)


def test_guard_boundary_low():
    """lambda_chem exactly at 0.90 → guard NOT triggered (boundary is exclusive)."""
    result = detect(lambda_chem=0.90, normalized_obd_lambda=1.05, era_lambda_tolerance=0.02)
    assert result.guard_suppressed is False
    assert result.bias_verdict is ChemicalSignature.O2_SENSOR_BIASED_LOW


def test_guard_boundary_high():
    """lambda_chem exactly at 1.10 → guard NOT triggered (boundary is exclusive)."""
    result = detect(lambda_chem=1.10, normalized_obd_lambda=0.95, era_lambda_tolerance=0.02)
    assert result.guard_suppressed is False
    assert result.bias_verdict is ChemicalSignature.O2_SENSOR_BIASED_HIGH


# -- Case 5: OBD channel absent → detector inert, no crash -----------------


def test_inert_when_obd_absent():
    """normalized_obd_lambda is None → detector inert, no finding, no crash."""
    result = detect(lambda_chem=1.00, normalized_obd_lambda=None, era_lambda_tolerance=0.02)
    assert result.lambda_perception_delta == pytest.approx(0.0)
    assert result.bias_verdict is None
    assert result.guard_suppressed is False
    assert result.qualifiers == ()  # T-AUD-1033 review: no retired qualifier comes back


# -- T-COMV2-VPWR-GATE-1: control-module rail pre-check -------------------


def test_vpwr_inert_when_off():
    """Flag-off low rail and flag-on healthy rail preserve the baseline result."""
    baseline = detect(
        lambda_chem=1.00,
        normalized_obd_lambda=1.12,
        era_lambda_tolerance=0.02,
    )
    flag_off = detect(
        lambda_chem=1.00,
        normalized_obd_lambda=1.12,
        era_lambda_tolerance=0.02,
        control_module_voltage_v=11.0,
        enable_vpwr_gate=False,
    )
    healthy_rail = detect(
        lambda_chem=1.00,
        normalized_obd_lambda=1.12,
        era_lambda_tolerance=0.02,
        control_module_voltage_v=14.0,
        enable_vpwr_gate=True,
    )

    assert flag_off == baseline
    assert healthy_rail == baseline
    assert QUALIFIER_RAIL_OUT_OF_BAND not in baseline.qualifiers


def test_vpwr_low_rail_qualifies():
    """A low control-module rail qualifies and suppresses sensor-bias routing."""
    result = detect(
        lambda_chem=1.00,
        normalized_obd_lambda=1.12,
        era_lambda_tolerance=0.02,
        control_module_voltage_v=11.0,
        enable_vpwr_gate=True,
    )

    assert result.lambda_perception_delta == pytest.approx(0.12)
    assert result.bias_verdict is None
    assert result.guard_suppressed is False
    assert QUALIFIER_RAIL_OUT_OF_BAND in result.qualifiers


def test_vpwr_high_rail_qualifies():
    """A high control-module rail follows the same qualifier-only suppression path."""
    result = detect(
        lambda_chem=1.00,
        normalized_obd_lambda=0.88,
        era_lambda_tolerance=0.02,
        control_module_voltage_v=15.6,
        enable_vpwr_gate=True,
    )

    assert result.lambda_perception_delta == pytest.approx(-0.12)
    assert result.bias_verdict is None
    assert result.guard_suppressed is False
    assert QUALIFIER_RAIL_OUT_OF_BAND in result.qualifiers


# -- T-FX-7: select_perception_lambda + no-OBD path -----------------------


def test_select_obd_wins_when_present():
    """OBD lambda is returned when both sources are present (OBD wins)."""
    result = select_perception_lambda(normalized_obd_lambda=1.05, lambda_measured=1.12)
    assert result == 1.05



def test_select_falls_back_to_measured_when_obd_absent():
    """GASLab measured lambda is returned when OBD channel absent."""
    result = select_perception_lambda(normalized_obd_lambda=None, lambda_measured=1.12)
    assert result == 1.12


def test_select_returns_none_when_neither_present():
    """None returned when both sources absent -- detector will be inert."""
    result = select_perception_lambda(normalized_obd_lambda=None, lambda_measured=None)
    assert result is None


def test_no_obd_measured_diverges_fires_bias():
    """No OBD channel + lambda_measured diverges beyond tolerance -> bias fires.

    lambda_chem=1.00 (stoich, guard not triggered), lambda_measured=1.12
    (deviation=0.12 > MODERN tolerance 0.02) -> O2_SENSOR_BIASED_LOW.
    T-FX-7 Success criteria case 1.
    """
    perception = select_perception_lambda(normalized_obd_lambda=None, lambda_measured=1.12)
    result = detect(lambda_chem=1.00, normalized_obd_lambda=perception, era_lambda_tolerance=0.02)
    assert result.bias_verdict is ChemicalSignature.O2_SENSOR_BIASED_LOW
    assert result.guard_suppressed is False


def test_no_obd_measured_absent_detector_inert():
    """No OBD channel + lambda_measured absent -> detector inert, no crash.

    T-FX-7 Success criteria case 2.
    """
    perception = select_perception_lambda(normalized_obd_lambda=None, lambda_measured=None)
    result = detect(lambda_chem=1.00, normalized_obd_lambda=perception, era_lambda_tolerance=0.02)
    assert result.lambda_perception_delta == pytest.approx(0.0)
    assert result.bias_verdict is None
    assert result.guard_suppressed is False


def test_obd_present_measured_lambda_has_no_effect():
    """OBD channel present -> lambda_measured does not affect delta (OBD wins).

    lambda_chem=1.00, normalized_obd_lambda=1.01 (within tolerance),
    lambda_measured=1.12 (would trigger bias if selected) -> no bias because
    OBD lambda is selected and is within tolerance.
    T-FX-7 Success criteria case 3.
    """
    perception = select_perception_lambda(normalized_obd_lambda=1.01, lambda_measured=1.12)
    result = detect(lambda_chem=1.00, normalized_obd_lambda=perception, era_lambda_tolerance=0.05)
    assert result.bias_verdict is None
    assert result.lambda_perception_delta == pytest.approx(0.01)


# -- Result type is frozen -------------------------------------------------


def test_result_is_frozen():
    """PerceptionContradictionResult is immutable."""
    result = detect(lambda_chem=1.00, normalized_obd_lambda=1.00, era_lambda_tolerance=0.02)
    with pytest.raises(Exception):
        result.lambda_perception_delta = 99.0  # type: ignore[misc]
