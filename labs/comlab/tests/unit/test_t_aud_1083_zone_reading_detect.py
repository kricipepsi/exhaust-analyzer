"""T-AUD-1083: unit tests for zone-mapped O2 reading suppression in perception_contradiction.detect."""

from __future__ import annotations

import pytest

from comlab.core.perception_contradiction import detect
from comlab.schemas.vocabulary import ChemicalSignature


def test_zone_rich_reading_at_1_05_is_suppressed_and_guarded() -> None:
    result = detect(
        lambda_chem=1.05,
        normalized_obd_lambda=0.95,
        era_lambda_tolerance=0.02,
        reading_is_zone=True,
    )

    assert result.bias_verdict is None
    assert result.guard_suppressed is True
    assert result.lambda_perception_delta == pytest.approx(-0.10)


def test_zone_rich_reading_at_1_06_fires_biased_high() -> None:
    result = detect(
        lambda_chem=1.06,
        normalized_obd_lambda=0.95,
        era_lambda_tolerance=0.02,
        reading_is_zone=True,
    )

    assert result.bias_verdict is ChemicalSignature.O2_SENSOR_BIASED_HIGH
    assert result.guard_suppressed is False
    assert result.lambda_perception_delta == pytest.approx(-0.11)


def test_zone_lean_reading_at_0_97_is_suppressed_and_guarded() -> None:
    result = detect(
        lambda_chem=0.97,
        normalized_obd_lambda=1.05,
        era_lambda_tolerance=0.02,
        reading_is_zone=True,
    )

    assert result.bias_verdict is None
    assert result.guard_suppressed is True
    assert result.lambda_perception_delta == pytest.approx(0.08)


def test_zone_lean_reading_at_0_96_fires_biased_low() -> None:
    result = detect(
        lambda_chem=0.96,
        normalized_obd_lambda=1.05,
        era_lambda_tolerance=0.02,
        reading_is_zone=True,
    )

    assert result.bias_verdict is ChemicalSignature.O2_SENSOR_BIASED_LOW
    assert result.guard_suppressed is False
    assert result.lambda_perception_delta == pytest.approx(0.09)


def test_zone_stoich_reading_at_1_00_is_not_verdict_and_not_guarded() -> None:
    result = detect(
        lambda_chem=1.00,
        normalized_obd_lambda=1.00,
        era_lambda_tolerance=0.02,
        reading_is_zone=True,
    )

    assert result.bias_verdict is None
    assert result.guard_suppressed is False
    assert result.lambda_perception_delta == pytest.approx(0.0)


def test_non_zone_default_rich_reading_at_1_00_fires_biased_high() -> None:
    result = detect(
        lambda_chem=1.00,
        normalized_obd_lambda=0.95,
        era_lambda_tolerance=0.02,
    )

    assert result.bias_verdict is ChemicalSignature.O2_SENSOR_BIASED_HIGH
    assert result.guard_suppressed is False
    assert result.lambda_perception_delta == pytest.approx(-0.05)
