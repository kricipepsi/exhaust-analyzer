"""T-AUD-831 (logic defect T-AUD-673 D11): classify() UNCLASSIFIED fallback when no fault box matches.

A reading no box decides was NORMAL_OPERATION; classify() rule 8 gives UNCLASSIFIED (T-AUD-374).
The Step 0 parity and top-3 family assertions were removed with the dead ranking module (T-AUD-1285).
"""

from __future__ import annotations

from copy import deepcopy

import pytest

from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.rule_engine import classify

_DNA = GasLabDnaView(
    engine_displacement_liters=2.0, cylinder_count=4, number_of_banks=1, euro_emission_category="EURO_4",
    fuel_delivery_type="PORT_INJECTION", induction_type="NATURALLY_ASPIRATED", upstream_o2_type="NARROWBAND",
    has_catalyst=True, egr_equipped=False, confidence="HIGH",
)


@pytest.mark.parametrize(
    ("reading", "state", "expected"),
    [
        (GasReading(hc=20, co=0.1, co2=14.8, o2=0.2, nox=30), EngineStateBucket.COLD_OPEN_LOOP_INVALID,
         ChemicalSignature.SAMPLE_INVALID),
        (GasReading(hc=500, co=2.0, co2=1.0, o2=18.0, nox=0), EngineStateBucket.CRANKING, ChemicalSignature.RICH_MISFIRE),
        (GasReading(hc=200, co=0.5, co2=4.0, o2=15.0, nox=0), EngineStateBucket.CRANKING, ChemicalSignature.LEAN_MISFIRE),
    ],
)
def test_step0_signature(reading: GasReading, state: EngineStateBucket, expected: ChemicalSignature) -> None:
    """PIN: classify() Step 0 gives SAMPLE_INVALID cold open loop and a misfire signature cranking (GAS_WIKI §4.14)."""
    assert classify(reading, _DNA, state, load_ontology())[0] == expected


def test_no_match_is_unclassified_with_no_family() -> None:
    """NEW: no box decides the reading -> classify() returns UNCLASSIFIED."""
    ontology = deepcopy(load_ontology())
    ontology["faults"] = {}
    reading = GasReading(hc=900, co=0.2, co2=14.0, o2=0.2, nox=900)
    assert classify(reading, _DNA, EngineStateBucket.STABILIZED_IDLE, ontology)[0] == ChemicalSignature.UNCLASSIFIED
