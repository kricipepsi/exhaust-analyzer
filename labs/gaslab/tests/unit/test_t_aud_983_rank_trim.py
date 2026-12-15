"""T-AUD-983: rank_candidates() and classify_top3() apply the classify() fuel-trim rule for O2_SENSOR_BIASED_HIGH.

Before the fix the ranked list led with O2_SENSOR_BIASED_HIGH ("sensor_fault") on a lean idle reading where
classify() gives LEAN_MIXTURE, and ranking took no fuel trim. The rule has one home:
rule_engine._separate_o2_bias_high_by_trim (T-AUD-979, GASWIKI-05 §FAULT_O2_SENSOR_BIASED_HIGH).
Tags: NEW fails on the base.
"""

from __future__ import annotations

import pytest

from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.ranking import classify_top3, rank_candidates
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
    """NEW: no trim -> ranked first is classify()'s LEAN_MIXTURE, no sensor fault, top-3 leads lean_condition."""
    ontology = load_ontology()
    dna = _dna(o2_type)
    signature, _ = classify(_LEAN, dna, _STATE, ontology, fuel_trim=None)
    assert signature == ChemicalSignature.LEAN_MIXTURE
    ranked = [c.signature for c in rank_candidates(_LEAN, dna, _STATE, ontology)]
    assert ranked[0] == signature
    assert _HIGH not in ranked
    families = [family for family, _ in classify_top3(_LEAN, dna, _STATE, ontology)]
    assert families[0] == "lean_condition"
    assert "sensor_fault" not in families


@pytest.mark.parametrize("o2_type", ["WIDEBAND", "NARROWBAND"])
def test_lean_negative_trim_leads_with_sensor_bias(o2_type: str) -> None:
    """NEW: a -15 % trim -> ranked first is classify()'s O2_SENSOR_BIASED_HIGH."""
    ontology = load_ontology()
    dna = _dna(o2_type)
    signature, _ = classify(_LEAN, dna, _STATE, ontology, fuel_trim=-15.0)
    assert signature == _HIGH
    assert rank_candidates(_LEAN, dna, _STATE, ontology, fuel_trim=-15.0)[0].signature == signature


def test_leak_no_trim_drops_sensor_bias() -> None:
    """NEW: leak reading, NARROWBAND, no trim -> EXHAUST_AIR_LEAK first and no O2_SENSOR_BIASED_HIGH."""
    ontology = load_ontology()
    dna = _dna("NARROWBAND")
    signature, _ = classify(_LEAK, dna, _STATE, ontology, fuel_trim=None)
    assert signature == ChemicalSignature.EXHAUST_AIR_LEAK
    ranked = [c.signature for c in rank_candidates(_LEAK, dna, _STATE, ontology)]
    assert _HIGH not in ranked
    assert ranked[0] == signature
