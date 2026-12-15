"""T-AUD-830 (logic defect T-AUD-673 D10): classify() passes its upgraded validity into _definitive_match().

A collision-band air leak (CO 0.4 %) keeps the EXTERNAL_O2_SUSPECT warning that a bound one (CO 0.2 %) already gets.
"""

from __future__ import annotations

from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading, SampleValidity
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.rule_engine import classify

_DNA = GasLabDnaView(
    engine_displacement_liters=2.0, cylinder_count=4, number_of_banks=1, euro_emission_category="EURO_4",
    fuel_delivery_type="PORT_INJECTION", induction_type="NATURALLY_ASPIRATED", upstream_o2_type="NARROWBAND",
    has_catalyst=True, egr_equipped=False, confidence="HIGH",
)


def test_collision_leak_keeps_external_o2_warning() -> None:
    """Kills: _definitive_match recomputing sample_validity (VALID)."""
    chem, validity = classify(GasReading(hc=50, co=0.4, co2=11.5, o2=4.5, nox=40), _DNA,
                              EngineStateBucket.STABILIZED_IDLE, load_ontology(), fuel_trim=10.0)
    assert chem == ChemicalSignature.EXHAUST_AIR_LEAK
    assert validity == SampleValidity.EXTERNAL_O2_SUSPECT


def test_bound_leak_unchanged() -> None:
    chem, validity = classify(GasReading(hc=50, co=0.2, co2=11.7, o2=4.5, nox=40), _DNA,
                              EngineStateBucket.STABILIZED_IDLE, load_ontology(), fuel_trim=10.0)
    assert (chem, validity) == (ChemicalSignature.EXHAUST_AIR_LEAK, SampleValidity.EXTERNAL_O2_SUSPECT)
