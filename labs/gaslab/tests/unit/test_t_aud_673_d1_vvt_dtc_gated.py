"""T-AUD-803 (T-AUD-673 D1): VVT_FAILURE is DTC-gated, so an unmatched idle reading is UNCLASSIFIED.

wiki:
- GASWIKI-06B FAULT_VVT_FAILURE: match_class CATCH_ALL; the discriminator is P0011-P0014 (DTCLab's job).
- GASWIKI-06B FAULT_EGR_DILUTION_MISFIRE: the existing requires_dtc gate (T-AUD-506).
- GAS_VOCABULARY §3: UNCLASSIFIED is valid gas that no fault box decides.
"""

from __future__ import annotations

import pytest

from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.rule_engine import classify

# The DNA of probe audit/logic_20261213/probes/T-AUD-673/D1.py.
DNA = GasLabDnaView(
    engine_displacement_liters=2.0,
    cylinder_count=4,
    number_of_banks=1,
    euro_emission_category="EURO_4",
    fuel_delivery_type="PORT_INJECTION",
    induction_type="NATURALLY_ASPIRATED",
    upstream_o2_type="WIDEBAND_LINEAR",
    has_catalyst=True,
    egr_equipped=False,
    confidence="PARTIAL",
)


@pytest.fixture(scope="module")
def ontology() -> dict:
    return load_ontology()


def test_r4a_near_normal_idle_is_unclassified(ontology: dict) -> None:
    """R4(a): a near-normal idle reading that no specific box matches is UNCLASSIFIED, not VVT_FAILURE."""
    reading = GasReading(hc=45, co=0.05, co2=14.2, o2=0.6, nox=40)
    chem, _ = classify(reading, DNA, EngineStateBucket.STABILIZED_IDLE, ontology)
    assert chem == ChemicalSignature.UNCLASSIFIED


def test_r4b_era3_014_idle_is_unclassified(ontology: dict) -> None:
    """R4(b): era3_014 (HC 180, CO 0.3) at idle is UNCLASSIFIED, not VVT_FAILURE."""
    reading = GasReading(hc=180, co=0.3, co2=13.5, o2=0.6, nox=45)
    chem, _ = classify(reading, DNA, EngineStateBucket.STABILIZED_IDLE, ontology)
    assert chem == ChemicalSignature.UNCLASSIFIED


def test_r4c_vvt_and_egr_dilution_are_dtc_gated(ontology: dict) -> None:
    """R4(c): VVT_FAILURE has requires_dtc true, and EGR_DILUTION_MISFIRE keeps it (T-AUD-506)."""
    faults = ontology["faults"]
    assert faults["VVT_FAILURE"].get("requires_dtc") is True
    assert faults["EGR_DILUTION_MISFIRE"].get("requires_dtc") is True
