"""Unit tests for T-AUD-692: OBDLab input units (R1).

Covers:
- R1 (F-C3-8): Wideband equivalence ratio outside [0.7, 1.3] raises PIDValidationError
  naming the value and the range; values inside [0.7, 1.3] are unchanged.
"""

from __future__ import annotations

import pytest

from obdlab.core.exceptions import PIDValidationError
from obdlab.core.o2_normalizer import O2Normalizer
from obdlab.schemas.dna_view import (
    O2SensorType,
    ObdLabDnaView,
    VinConfidence,
)
from obdlab.schemas.vocabulary import O2NormalizationMode


def _wideband_dna() -> ObdLabDnaView:
    return ObdLabDnaView(
        upstream_o2_type=O2SensorType.WIDEBAND_LINEAR,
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
        lam, mode = normalizer.normalize(
            {"pid_wideband_equivalence_ratio": good_ratio}, dna
        )
        assert lam == good_ratio
        assert mode == O2NormalizationMode.WIDEBAND_PASSTHROUGH
