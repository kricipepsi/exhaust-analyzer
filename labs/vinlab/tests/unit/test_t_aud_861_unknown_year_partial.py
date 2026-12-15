"""T-AUD-861: an unknown (passthrough) model year downgrades the decode from HIGH (T-AUD-678 D4).

Year code Z is a SAE J853 passthrough, so the model year is unknown and the decode is PARTIAL (basic mode,
FieldMap section 1.2); a decode with a known in-scope year keeps HIGH.
"""

from __future__ import annotations

import vinlab


def test_passthrough_year_is_partial():
    dna = vinlab.decode("VBANE5350ZA123456")  # BMW N52B30, Euro 4; year code Z
    assert dna.model_year is None
    assert dna.confidence == "PARTIAL"


def test_known_year_keeps_high():
    dna = vinlab.decode("VF7SA5FR8AW511081")
    assert dna.model_year is not None
    assert dna.confidence == "HIGH"
