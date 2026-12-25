"""T-AUD-1144: GASLab's no-catalyst healthy exception needs OBDLab's proof of closed loop; an O2 sensor alone is none.

Tags: NEW fails on the base (the sensor alone gives NORMAL_OPERATION); PIN passes on the base and after.
"""

from __future__ import annotations

from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.process import GasLabContext, process
from gaslab.ranking import rank_candidates
from gaslab.rule_engine import classify

_IDLE = EngineStateBucket.STABILIZED_IDLE
_NORMAL = ChemicalSignature.NORMAL_OPERATION
_HEALTHY = GasReading(hc=100, co=0.7, co2=14.0, o2=0.5, nox=60)
_DNA = GasLabDnaView(
    engine_displacement_liters=1.6, cylinder_count=4, number_of_banks=1, euro_emission_category="Euro 1",
    fuel_delivery_type="PORT_INJECTION", induction_type="NATURALLY_ASPIRATED", upstream_o2_type="NARROWBAND",
    has_catalyst=False, egr_equipped=False, confidence="HIGH",
)


def test_classify_without_proof_is_not_normal():
    """NEW: no closed-loop proof, no healthy verdict."""
    assert classify(_HEALTHY, _DNA, _IDLE, load_ontology())[0] is not _NORMAL


def test_ranking_without_proof_is_not_normal():
    """NEW: rank_candidates agrees with classify."""
    assert rank_candidates(_HEALTHY, _DNA, _IDLE, load_ontology())[0].signature is not _NORMAL


def test_process_context_default_is_no_proof():
    """NEW: GasLabContext defaults to no proof."""
    assert process(_HEALTHY, GasLabContext(dna=_DNA, engine_state=_IDLE)).chemical_state is not _NORMAL


def test_process_with_proof_is_normal():
    """PIN (fails on the base only by the unknown keyword): proven closed loop keeps NORMAL_OPERATION."""
    context = GasLabContext(dna=_DNA, engine_state=_IDLE, closed_loop_proven=True)
    assert process(_HEALTHY, context).chemical_state is _NORMAL
