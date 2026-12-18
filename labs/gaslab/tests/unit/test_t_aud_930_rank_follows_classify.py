"""T-AUD-930 (T-AUD-921 residual): rank_candidates() orders candidates as classify() does.

On the T-AUD-673 D3 reading (hc=250, co=0.05, co2=11.0, o2=5.0, nox=100), classify()
selects LEAN_MISFIRE via ``_candidate_rank``. Re-sorting by ``_sort_key`` (``-raw_score``
from raw-width ``_specificity``) used to put LEAN_MIXTURE ahead of LEAN_MISFIRE.
"""

from __future__ import annotations

import pytest

from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.ranking import rank_candidates
from gaslab.rule_engine import _candidate_rank, classify

_D3_DNA = GasLabDnaView(
    engine_displacement_liters=2.0,
    cylinder_count=4,
    number_of_banks=1,
    euro_emission_category="EURO_4",
    fuel_delivery_type="PORT_INJECTION",
    induction_type="NATURALLY_ASPIRATED",
    upstream_o2_type="NARROWBAND",
    has_catalyst=True,
    egr_equipped=False,
    confidence="HIGH",
)
_D3_READING = GasReading(hc=250, co=0.05, co2=11.0, o2=5.0, nox=100)


@pytest.fixture(scope="module")
def ontology() -> dict:
    """Load the production ontology once for T-AUD-930 tests."""
    return load_ontology()


def test_d3_rank_candidates_first_is_lean_misfire_and_matches_classify(ontology: dict) -> None:
    """Decisive case: D3 reading ranks LEAN_MISFIRE first, matching classify()."""
    chem, _validity = classify(_D3_READING, _D3_DNA, EngineStateBucket.STABILIZED_IDLE, ontology)
    ranked = rank_candidates(_D3_READING, _D3_DNA, EngineStateBucket.STABILIZED_IDLE, ontology)

    assert chem == ChemicalSignature.LEAN_MISFIRE
    assert ranked[0].signature == ChemicalSignature.LEAN_MISFIRE
    assert ranked[0].signature == chem
    assert {c.signature for c in ranked} >= {
        ChemicalSignature.LEAN_MISFIRE,
        ChemicalSignature.LEAN_MIXTURE,
    }
    assert all(c.raw_score > 0.0 and c.specificity_inverse > 0.0 for c in ranked)


def test_d3_rank_candidates_follows_candidate_rank_order(ontology: dict) -> None:
    """Guard: returned order matches rule_engine._candidate_rank (catch-all last)."""
    faults = ontology["faults"]
    ranked = rank_candidates(_D3_READING, _D3_DNA, EngineStateBucket.STABILIZED_IDLE, ontology)

    assert [c.signature for c in ranked] == [
        c.signature
        for c in sorted(ranked, key=lambda c: _candidate_rank(c.signature.value, faults))
    ]
