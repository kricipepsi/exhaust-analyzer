"""T-AUD-983: classify() applies the fuel-trim rule for O2_SENSOR_BIASED_HIGH.

The rule has one home: rule_engine._separate_o2_bias_high_by_trim (T-AUD-979,
GASWIKI-05 §FAULT_O2_SENSOR_BIASED_HIGH).
"""

from __future__ import annotations

import pytest

from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.rule_engine import classify

_LEAN = GasReading(hc=100, co=0.05, co2=13.5, o2=2.5, nox=100)
_LEAK = GasReading(hc=50, co=0.2, co2=11.7, o2=4.5, nox=40)
_STATE = EngineStateBucket.STABILIZED_IDLE
_HIGH = ChemicalSignature.O2_SENSOR_BIASED_HIGH


def _dna(o2_type: str) -> GasLabDnaView:
    return GasLabDnaView(
        engine_displacement_liters=2.0, cylinder_count=4, number_of_banks=1, euro_emission_category="EURO_4",
        fuel_delivery_type="PORT_INJECTION", induction_type="NATURALLY_ASPIRATED", upstream_o2_type=o2_type,
        has_catalyst=True, egr_equipped=False, confidence="HIGH",
    )


@pytest.mark.parametrize("o2_type", ["WIDEBAND", "NARROWBAND"])
def test_lean_no_trim_leads_with_lean_mixture(o2_type: str) -> None:
    """No trim -> classify() returns LEAN_MIXTURE."""
    ontology = load_ontology()
    dna = _dna(o2_type)
    signature, _ = classify(_LEAN, dna, _STATE, ontology, fuel_trim=None)
    assert signature == ChemicalSignature.LEAN_MIXTURE


@pytest.mark.parametrize("o2_type", ["WIDEBAND", "NARROWBAND"])
def test_lean_negative_trim_leads_with_sensor_bias(o2_type: str) -> None:
    """A -15 % trim -> classify() returns O2_SENSOR_BIASED_HIGH."""
    ontology = load_ontology()
    dna = _dna(o2_type)
    signature, _ = classify(_LEAN, dna, _STATE, ontology, fuel_trim=-15.0)
    assert signature == _HIGH


def test_leak_no_trim_drops_sensor_bias() -> None:
    """Leak reading, NARROWBAND, no trim -> classify() returns EXHAUST_AIR_LEAK."""
    ontology = load_ontology()
    dna = _dna("NARROWBAND")
    signature, _ = classify(_LEAK, dna, _STATE, ontology, fuel_trim=None)
    assert signature == ChemicalSignature.EXHAUST_AIR_LEAK
