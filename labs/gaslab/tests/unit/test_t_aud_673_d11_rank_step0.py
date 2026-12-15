"""T-AUD-831 (logic defect T-AUD-673 D11): rank_candidates() applies classify() Step 0 and the UNCLASSIFIED fallback.

Before the fix a cold open-loop sample ranked NORMAL_OPERATION (classify_top3 "no_fault") and a flooded cranking
sample ranked as invalid input, while classify() gives SAMPLE_INVALID and RICH_MISFIRE (GAS_WIKI §4.14,
GAS_VOCABULARY §7). A reading no box decides was NORMAL_OPERATION; classify() rule 8 gives UNCLASSIFIED (T-AUD-374).
Tags: NEW fails on the base.
"""

from __future__ import annotations

from copy import deepcopy

import pytest

from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.ranking import classify_top3, rank_candidates
from gaslab.rule_engine import classify

_DNA = GasLabDnaView(
    engine_displacement_liters=2.0, cylinder_count=4, number_of_banks=1, euro_emission_category="EURO_4",
    fuel_delivery_type="PORT_INJECTION", induction_type="NATURALLY_ASPIRATED", upstream_o2_type="NARROWBAND",
    has_catalyst=True, egr_equipped=False, confidence="HIGH",
)


@pytest.mark.parametrize(
    ("reading", "state", "family"),
    [
        (GasReading(hc=20, co=0.1, co2=14.8, o2=0.2, nox=30), EngineStateBucket.COLD_OPEN_LOOP_INVALID, "invalid_input"),
        (GasReading(hc=500, co=2.0, co2=1.0, o2=18.0, nox=0), EngineStateBucket.CRANKING, "misfire"),
        (GasReading(hc=200, co=0.5, co2=4.0, o2=15.0, nox=0), EngineStateBucket.CRANKING, "misfire"),
    ],
)
def test_step0_matches_classify(reading: GasReading, state: EngineStateBucket, family: str) -> None:
    """NEW: the top ranked signature is classify()'s Step 0 signature, and top-3 leads with its family."""
    ontology = load_ontology()
    signature, _ = classify(reading, _DNA, state, ontology)
    assert rank_candidates(reading, _DNA, state, ontology)[0].signature == signature
    assert classify_top3(reading, _DNA, state, ontology)[0][0] == family


def test_no_match_is_unclassified_with_no_family() -> None:
    """NEW: no box decides the reading -> UNCLASSIFIED, and top-3 invents no "no_fault" family."""
    ontology = deepcopy(load_ontology())
    ontology["faults"] = {}
    reading = GasReading(hc=900, co=0.2, co2=14.0, o2=0.2, nox=900)
    ranked = rank_candidates(reading, _DNA, EngineStateBucket.STABILIZED_IDLE, ontology)
    assert [c.signature for c in ranked] == [ChemicalSignature.UNCLASSIFIED]
    assert classify_top3(reading, _DNA, EngineStateBucket.STABILIZED_IDLE, ontology) == []
