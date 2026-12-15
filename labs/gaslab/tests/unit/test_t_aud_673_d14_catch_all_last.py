"""T-AUD-834 (logic defect T-AUD-673 D14): rank_candidates() keeps CATCH_ALL candidates after every other one.

The re-sort by score used to discard the `_candidate_rank` order (rule_engine.py, GAS_WIKI §10.5).
"""

from __future__ import annotations

from gaslab.contracts import EngineStateBucket, GasReading
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.ranking import MatchType, rank_candidates

_DNA_GDI = GasLabDnaView(
    engine_displacement_liters=2.0, cylinder_count=4, number_of_banks=1, euro_emission_category="EURO_4",
    fuel_delivery_type="GDI", induction_type="NATURALLY_ASPIRATED", upstream_o2_type="NARROWBAND",
    has_catalyst=True, egr_equipped=False, confidence="HIGH",
)


def test_catch_all_ranked_after_specific() -> None:
    """Kills: score-only sort (EVAP_CANISTER_SATURATED 0.8335 CATCH_ALL ahead of GDI 0.8334 SPECIFIC)."""
    ranked = rank_candidates(GasReading(hc=200, co=1.2, co2=12.8, o2=0.2, nox=50), _DNA_GDI,
                             EngineStateBucket.STABILIZED_IDLE, load_ontology())
    flags = [c.match_type == MatchType.CATCH_ALL for c in ranked]
    assert True in flags and False in flags
    assert flags == sorted(flags), [(c.signature.value, c.match_type.value) for c in ranked]
