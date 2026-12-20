"""T-AUD-934: reasoning-resolved EGR_STUCK_OPEN overlap pair tests.

Verifies the two outcome-(B) pairs moved from ``gate_exposed_t_aud_934`` to
``REASONING_RESOLVED`` in ``test_validators.py``:
- ``("COOLANT_LEAK_INTERNAL", "EGR_STUCK_OPEN")``: decided by
  ``rule_engine._definitive_match`` coolant intrusion rule (priority 87) when
  ``block_test_passed=True``, and ``rule_engine._matching_fault_candidates``
  skipping ``COOLANT_LEAK_INTERNAL`` when ``block_test_passed=False``.
- ``("EGR_STUCK_OPEN", "IGNITION_MISFIRE")``: decided by
  ``rule_engine._definitive_match`` masking rule (priority 85:
  ``hc > 1000``, ``o2 > 3.0``, ``nox < 50``, ``co <= 2.6``) across the overlap
  interior (``EGR_STUCK_OPEN`` ``co.max == 2.5 <= 2.6``).
"""

from __future__ import annotations

import pytest

from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading, SampleValidity
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.rule_engine import _signature_matches, _signature_values, classify
from gaslab.validity_gates import sample_validity

_IDLE = EngineStateBucket.STABILIZED_IDLE


@pytest.fixture(scope="module")
def ontology() -> dict:
    return load_ontology()


def _egr_dna() -> GasLabDnaView:
    return GasLabDnaView(
        engine_displacement_liters=2.0,
        cylinder_count=4,
        number_of_banks=1,
        euro_emission_category="Euro 4",
        fuel_delivery_type="NON_GDI",
        induction_type="NA",
        upstream_o2_type="NARROWBAND",
        has_catalyst=True,
        egr_equipped=True,
        confidence="HIGH",
    )


def test_coolant_leak_vs_egr_stuck_open_overlap_decided_by_block_test(ontology: dict) -> None:
    """Overlap reading resolves to COOLANT_LEAK_INTERNAL with block test, EGR_STUCK_OPEN without."""
    # Inside both COOLANT_LEAK_INTERNAL and EGR_STUCK_OPEN boxes; triangle sum 14.4 (VALID), λ ≈ 1.104
    reading = GasReading(hc=350, co=0.3, co2=11.8, o2=2.3, nox=25)
    values = _signature_values(reading)
    faults = ontology["faults"]

    assert sample_validity(reading) == SampleValidity.VALID
    assert _signature_matches(faults["COOLANT_LEAK_INTERNAL"]["signature"], values)
    assert _signature_matches(faults["EGR_STUCK_OPEN"]["signature"], values)

    dna = _egr_dna()
    chem_with_bt, validity_with_bt = classify(
        reading, dna, _IDLE, ontology, block_test_passed=True
    )
    assert chem_with_bt == ChemicalSignature.COOLANT_LEAK_INTERNAL
    assert validity_with_bt == SampleValidity.VALID

    chem_no_bt, validity_no_bt = classify(
        reading, dna, _IDLE, ontology, block_test_passed=False
    )
    assert chem_no_bt == ChemicalSignature.EGR_STUCK_OPEN
    assert validity_no_bt == SampleValidity.VALID


def test_egr_stuck_open_vs_ignition_misfire_overlap_decided_by_masking_rule(ontology: dict) -> None:
    """Overlap reading resolves to IGNITION_MISFIRE via masking rule (priority 85)."""
    # Inside both EGR_STUCK_OPEN (ungated CO <= 0.5) and IGNITION_MISFIRE; triangle sum 15.3 (VALID), λ ≈ 1.182
    reading = GasReading(hc=1500, co=0.3, co2=10.5, o2=4.5, nox=25)
    values = _signature_values(reading)
    faults = ontology["faults"]

    assert sample_validity(reading) == SampleValidity.VALID
    assert _signature_matches(faults["EGR_STUCK_OPEN"]["signature"], values)
    assert _signature_matches(faults["IGNITION_MISFIRE"]["signature"], values)

    dna = _egr_dna()
    chem, validity = classify(reading, dna, _IDLE, ontology)
    assert chem == ChemicalSignature.IGNITION_MISFIRE
    assert validity == SampleValidity.VALID


def test_egr_stuck_open_vs_ignition_misfire_high_co_with_normalising_2500_still_masking(
    ontology: dict,
) -> None:
    """Even in EGR's gated CO band (0.5 < CO <= 2.5) with normalising 2500 RPM, masking rule decides IGNITION_MISFIRE."""
    # Inside both EGR_STUCK_OPEN (CO <= 2.5) and IGNITION_MISFIRE (CO <= 2.6); triangle sum 15.0 (VALID)
    reading = GasReading(hc=1500, co=1.5, co2=9.5, o2=4.0, nox=25)
    reading_high = GasReading(hc=60, co=0.1, co2=15.0, o2=0.3, nox=60)
    values = _signature_values(reading)
    faults = ontology["faults"]

    assert sample_validity(reading) == SampleValidity.VALID
    assert sample_validity(reading_high) == SampleValidity.VALID
    assert _signature_matches(faults["EGR_STUCK_OPEN"]["signature"], values)
    assert _signature_matches(faults["IGNITION_MISFIRE"]["signature"], values)

    chem, validity = classify(reading, _egr_dna(), _IDLE, ontology, reading_high=reading_high)
    assert chem == ChemicalSignature.IGNITION_MISFIRE
    assert validity == SampleValidity.VALID


def test_egr_stuck_open_below_masking_thresholds_resolves_to_egr(ontology: dict) -> None:
    """Below masking thresholds (HC <= 1000, O2 <= 3.0), EGR_STUCK_OPEN resolves cleanly."""
    reading = GasReading(hc=600, co=0.3, co2=12.0, o2=2.0, nox=25)
    values = _signature_values(reading)
    faults = ontology["faults"]

    assert sample_validity(reading) == SampleValidity.VALID
    assert _signature_matches(faults["EGR_STUCK_OPEN"]["signature"], values)
    assert not _signature_matches(faults["IGNITION_MISFIRE"]["signature"], values)

    chem, validity = classify(reading, _egr_dna(), _IDLE, ontology)
    assert chem == ChemicalSignature.EGR_STUCK_OPEN
    assert validity == SampleValidity.VALID


def test_egr_stuck_open_vs_ignition_misfire_on_masking_face_falls_to_rank(ontology: dict) -> None:
    """Cowork review correction: on the face hc == 1000 the strict masking test does not fire; rank gives IGNITION_MISFIRE."""
    reading = GasReading(hc=1000, co=0.3, co2=10.5, o2=4.5, nox=25)
    values = _signature_values(reading)
    faults = ontology["faults"]

    assert sample_validity(reading) == SampleValidity.VALID
    assert _signature_matches(faults["EGR_STUCK_OPEN"]["signature"], values)
    assert _signature_matches(faults["IGNITION_MISFIRE"]["signature"], values)

    chem, _validity = classify(reading, _egr_dna(), _IDLE, ontology)
    assert chem == ChemicalSignature.IGNITION_MISFIRE
