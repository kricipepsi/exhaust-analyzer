"""T-AUD-921 (logic defect T-AUD-673 D3): specificity is not dominated by the ppm-scale gases.

The raw width sum let the HC and NOx ppm spans decide, so LEAN_MIXTURE beat LEAN_MISFIRE on the D3 reading
(rule_engine._candidate_rank). The ranking now scales each gas by its median non-catch-all width.
"""

from __future__ import annotations

import pytest

from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.rule_engine import classify

_IDLE = EngineStateBucket.STABILIZED_IDLE
_DNA = GasLabDnaView(
    engine_displacement_liters=2.0, cylinder_count=4, number_of_banks=1, euro_emission_category="EURO_4",
    fuel_delivery_type="PORT_INJECTION", induction_type="NATURALLY_ASPIRATED", upstream_o2_type="NARROWBAND",
    has_catalyst=True, egr_equipped=False, confidence="HIGH",
)


@pytest.fixture(scope="module")
def ontology() -> dict:
    return load_ontology()


def test_d3_lean_misfire_beats_lean_mixture(ontology: dict) -> None:
    """Kills: raw-width sum (LEAN_MIXTURE 5334.05 < LEAN_MISFIRE 5431.55); scaled 86.05 < 88.39."""
    reading = GasReading(hc=250, co=0.05, co2=11.0, o2=5.0, nox=100)
    chem, _ = classify(reading, _DNA, _IDLE, ontology)
    assert chem == ChemicalSignature.LEAN_MISFIRE


def test_poa_reading_keeps_poa_signature(ontology: dict) -> None:
    """Catch-all against catch-all keeps the raw order (POA_SIGNATURE 24553.5 < INCOMPLETE_OXIDATION 24851.5)."""
    reading = GasReading(hc=600, co=3.0, co2=10.0, o2=1.0, nox=50)
    reading_high = GasReading(hc=650, co=2.5, co2=10.0, o2=1.2, nox=50)
    chem, _ = classify(reading, _DNA, _IDLE, ontology, reading_high=reading_high)
    assert chem == ChemicalSignature.POA_SIGNATURE


def test_timing_retarded_reading_keeps_timing_retarded(ontology: dict) -> None:
    """TIMING_RETARDED stays reachable: scaled 3.797 < FLAT_CAMSHAFT 3.897."""
    reading = GasReading(hc=50, co=0.2, co2=14.0, o2=0.2, nox=20)
    chem, _ = classify(reading, _DNA, _IDLE, ontology)
    assert chem == ChemicalSignature.TIMING_RETARDED
