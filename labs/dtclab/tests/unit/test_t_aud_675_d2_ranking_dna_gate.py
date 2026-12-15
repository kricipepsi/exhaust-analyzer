"""T-AUD-849 (logic defect T-AUD-675 D2): DTCLab ranking applies each rule's dna_gate (DTC_VOCABULARY section 4.1).

The DTC-evidence loop discarded the rule's dna_gate, so a HIGH-confidence car without a catalyst still ranked
catalyst_failure from P0420 while routing (RoutingTagMapper) gave no tag.
"""

from __future__ import annotations

from dtclab.ranking import classify_top3
from dtclab.schemas.dna_view import VinConfidence
from tests.conftest import make_dna_view, run_sanitize


def _top3(has_catalyst: bool, confidence: VinConfidence) -> list[str]:
    dna = make_dna_view(has_catalyst=has_catalyst, confidence=confidence)
    payload, error = run_sanitize(["P0420"], dna_view=dna)
    assert error is None
    return [family for family, _ in classify_top3(payload, dna_view=dna)]


def test_high_without_catalyst_gives_no_catalyst_candidate() -> None:
    """NEW. Kills: the evidence loop ignoring dna_gate."""
    assert "catalyst_failure" not in _top3(False, VinConfidence.HIGH)


def test_high_with_catalyst_keeps_candidate() -> None:
    """PIN: the hardware is present, the gate holds."""
    assert "catalyst_failure" in _top3(True, VinConfidence.HIGH)


def test_partial_without_catalyst_keeps_downgraded_candidate() -> None:
    """PIN: PARTIAL confidence emits with a downgrade (section 14.2), as the mapper does."""
    assert "catalyst_failure" in _top3(False, VinConfidence.PARTIAL)
