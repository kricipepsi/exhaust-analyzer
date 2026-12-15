"""Unit tests for T-AUD-692: OBDLab input units (R1, R2).

Covers:
- R1 (F-C3-8): Wideband equivalence ratio outside [0.7, 1.3] raises PIDValidationError
  naming the value and the range; values inside [0.7, 1.3] are unchanged.
- R2 (F-C3-16): manifold_vacuum_inhg is gauge vacuum converted to absolute MAP kPa via
  101.325 - inHg * 3.38639 (18 inHg -> 40.37 +/- 0.01 kPa); result <= 0 raises PIDValidationError.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from obdlab.core.exceptions import PIDValidationError
from obdlab.core.o2_normalizer import O2Normalizer
from obdlab.core.pid_ingestion_validator import PIDIngestionValidator
from obdlab.schemas.dna_view import (
    AirMeteringStrategy,
    InductionType,
    O2SensorType,
    ObdLabDnaView,
    VinConfidence,
)
from obdlab.schemas.vocabulary import O2NormalizationMode

_BOUNDS_CONFIG = (
    Path(__file__).resolve().parents[2]
    / "obdlab"
    / "config"
    / "physical_sensor_bounds.json"
)


def _wideband_dna() -> ObdLabDnaView:
    return ObdLabDnaView(
        engine_displacement_liters=2.0,
        air_metering_strategy=AirMeteringStrategy.DUAL_MAF_MAP_CROSSCHECK,
        upstream_o2_type=O2SensorType.WIDEBAND_LINEAR,
        induction_type=InductionType.NATURALLY_ASPIRATED,
        confidence=VinConfidence.HIGH,
    )


def test_r1_wideband_out_of_range_raises() -> None:
    """R1 (F-C3-8): wideband lambda outside [0.7, 1.3] raises PIDValidationError naming value and range."""
    normalizer = O2Normalizer()
    dna = _wideband_dna()

    for bad_ratio in (0.5, 0.69, 1.31, 1.6):
        with pytest.raises(PIDValidationError) as exc_info:
            normalizer.normalize({"pid_wideband_equivalence_ratio": bad_ratio}, dna)
        msg = str(exc_info.value)
        assert str(bad_ratio) in msg
        assert "0.7" in msg and "1.3" in msg

    for good_ratio in (0.7, 1.0, 1.3):
        lam, mode, _failure = normalizer.normalize(
            {"pid_wideband_equivalence_ratio": good_ratio}, dna
        )
        assert lam == good_ratio
        assert mode == O2NormalizationMode.WIDEBAND_PASSTHROUGH


def test_r2_manifold_vacuum_inhg_gauge_to_absolute_map() -> None:
    """R2 (F-C3-16): 18 inHg gauge vacuum converts to 40.37 +/- 0.01 kPa absolute MAP at 101.325 kPa."""
    validator = PIDIngestionValidator(_BOUNDS_CONFIG)
    result = validator.validate_and_convert({"manifold_vacuum_inhg": 18.0})
    assert "manifold_vacuum_inhg" not in result
    assert result["manifold_vacuum_kpa"] == pytest.approx(40.37, abs=0.01)


def test_r2_manifold_vacuum_inhg_non_positive_map_raises() -> None:
    """R2 (F-C3-16): vacuum inHg converting to <= 0 kPa absolute MAP raises PIDValidationError."""
    validator = PIDIngestionValidator(_BOUNDS_CONFIG)

    for excessive_inhg in (101.325 / 3.38639, 30.0):
        with pytest.raises(PIDValidationError):
            validator.validate_and_convert({"manifold_vacuum_inhg": excessive_inhg})
