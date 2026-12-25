"""T-AUD-1240: an idle sample never names EGR_STUCK_CLOSED; its NOx band is a load value (wiki 06b: "idle normal").

Tags: NEW fails on the base (the idle box matches, the key is absent).
"""

from __future__ import annotations

from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.ranking import rank_candidates
from gaslab.rule_engine import classify

_IDLE = EngineStateBucket.STABILIZED_IDLE
_DNA = GasLabDnaView(
    engine_displacement_liters=1.6, cylinder_count=4, number_of_banks=1, euro_emission_category="Euro 3",
    fuel_delivery_type="PORT_INJECTION", induction_type="NATURALLY_ASPIRATED", upstream_o2_type="NARROWBAND",
    has_catalyst=True, egr_equipped=True, confidence="HIGH",
)
_IN_THE_OLD_BOX = GasReading(hc=50, co=0.3, co2=15.0, o2=0.2, nox=1500)


def test_idle_sample_is_not_egr_stuck_closed():
    """NEW: classify no longer names EGR_STUCK_CLOSED from an idle sample."""
    assert classify(_IN_THE_OLD_BOX, _DNA, _IDLE, load_ontology())[0] is not ChemicalSignature.EGR_STUCK_CLOSED


def test_ranking_never_lists_egr_stuck_closed():
    """NEW: rank_candidates agrees with classify."""
    ranked = rank_candidates(_IN_THE_OLD_BOX, _DNA, _IDLE, load_ontology())
    assert ChemicalSignature.EGR_STUCK_CLOSED not in {c.signature for c in ranked}


def test_box_is_marked_requires_dtc():
    """NEW: the ontology entry carries requires_dtc."""
    assert load_ontology()["faults"]["EGR_STUCK_CLOSED"].get("requires_dtc") is True
