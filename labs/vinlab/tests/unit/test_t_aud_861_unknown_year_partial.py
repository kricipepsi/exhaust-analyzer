"""T-AUD-861 (re-pinned by T-AUD-858 R2/R3): an unknown (passthrough) model year goes to basic mode.

Year code Z is a SAE J853 passthrough, so the model year is unknown and raises YearOutOfScopeError (basic mode,
T-AUD-858); a decode with a known in-scope year keeps HIGH.
"""

from __future__ import annotations

import pytest

import vinlab
from vinlab import YearOutOfScopeError


def test_passthrough_year_is_partial():
    with pytest.raises(YearOutOfScopeError, match="(?i)unknown"):
        vinlab.decode("VBANE5350ZA123456")  # BMW N52B30, Euro 4; year code Z


def test_known_year_keeps_high():
    dna = vinlab.decode("VF7SA5FR8AW511081")
    assert dna.model_year is not None
    assert dna.confidence == "HIGH"
