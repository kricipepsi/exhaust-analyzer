"""T-AUD-1030: decided-region overlap tests for CATALYST_OVERWHELMED vs GDI_INTAKE_VALVE_CARBON.

Verifies the sub-regions already decided by ``resolution.apply_differentiators``
for the outcome-(C) pair kept in ``gate_exposed_t_aud_934`` in
``test_validators.py``:
- ``("CATALYST_OVERWHELMED", "GDI_INTAKE_VALVE_CARBON")``: idle-only, closed-loop
  band, non-clearing 2500 RPM, and clearing 2500 RPM (outside the partial-drop
  rank-decided corner) via ``_deposit_misfire_cleared`` (T-AUD-988,
  ``GASWIKI-06A §FAULT_GDI_INTAKE_VALVE_CARBON``) and the catalyst dual-idle
  block (``high_is_overwhelmed`` / ``has_dead_both``, ``GAS_WIKI §7.6``).
"""

from __future__ import annotations

import pytest

from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading, SampleValidity
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.ranking import rank_candidates
from gaslab.resolution import apply_differentiators
from gaslab.rule_engine import _matching_fault_candidates, _signature_matches, _signature_values, classify
from gaslab.validity_gates import sample_validity

_IDLE = EngineStateBucket.STABILIZED_IDLE

# Overlap reading in deposit-misfire band (lambda ≈ 1.1000 > 1.03, o2 = 3.0 > 1.5); triangle sum 15.7 (VALID)
_OVERLAP_MISFIRE = GasReading(hc=500, co=1.2, co2=11.5, o2=3.0, nox=600)
# Overlap reading in closed-loop band (lambda ≈ 1.0120 <= 1.03, o2 = 1.2 <= 1.5); triangle sum 14.2 (VALID)
_OVERLAP_CLOSED_LOOP = GasReading(hc=300, co=1.2, co2=11.8, o2=1.2, nox=600)
# Clearing 2500 RPM reading (lambda ≈ 1.0061, HC and O2 below idle, clean catalyst); triangle sum 15.3 (VALID)
_CLEARING_HIGH = GasReading(hc=60, co=0.2, co2=14.8, o2=0.3, nox=100)
# Persisting overwhelmed 2500 RPM reading (does not clear, stays inside CATALYST_OVERWHELMED); triangle sum 15.8 (VALID)
_PERSISTING_OVERWHELMED_HIGH = GasReading(hc=600, co=1.3, co2=11.4, o2=3.1, nox=700)


@pytest.fixture(scope="module")
def ontology() -> dict:
    return load_ontology()


def _gdi_cat_dna() -> GasLabDnaView:
    """Vehicle DNA that satisfies both CATALYST_OVERWHELMED and GDI_INTAKE_VALVE_CARBON dna_gates."""
    return GasLabDnaView(
        engine_displacement_liters=2.0,
        cylinder_count=4,
        number_of_banks=1,
        euro_emission_category="Euro 4",
        fuel_delivery_type="GDI",
        induction_type="NA",
        upstream_o2_type="WIDEBAND",
        has_catalyst=True,
        egr_equipped=False,
        confidence="HIGH",
    )


def _assert_inside_both_boxes(reading: GasReading, ontology: dict) -> None:
    values = _signature_values(reading)
    faults = ontology["faults"]
    assert sample_validity(reading) == SampleValidity.VALID
    assert _signature_matches(faults["CATALYST_OVERWHELMED"]["signature"], values)
    assert _signature_matches(faults["GDI_INTAKE_VALVE_CARBON"]["signature"], values)


def test_overlap_idle_only_decided_by_deposit_misfire_gate(ontology: dict) -> None:
    """Without a 2500 RPM reading, _deposit_misfire_cleared drops GDI_INTAKE_VALVE_CARBON; CATALYST_OVERWHELMED wins."""
    _assert_inside_both_boxes(_OVERLAP_MISFIRE, ontology)
    dna = _gdi_cat_dna()

    matched = _matching_fault_candidates(_OVERLAP_MISFIRE, _IDLE, ontology, dna)
    survivors = apply_differentiators(matched, _OVERLAP_MISFIRE, dna, ontology, _IDLE, reading_high=None)
    assert "CATALYST_OVERWHELMED" in survivors
    assert "GDI_INTAKE_VALVE_CARBON" not in survivors

    chem, validity = classify(_OVERLAP_MISFIRE, dna, _IDLE, ontology, reading_high=None)
    assert chem == ChemicalSignature.CATALYST_OVERWHELMED
    assert validity == SampleValidity.VALID
    assert rank_candidates(_OVERLAP_MISFIRE, dna, _IDLE, ontology, reading_high=None)[0].signature == chem


@pytest.mark.parametrize(
    "reading_high",
    [None, _OVERLAP_CLOSED_LOOP],
    ids=["no_high", "overwhelmed_high"],
)
def test_overlap_closed_loop_band_decided_by_deposit_misfire_gate(
    ontology: dict, reading_high: GasReading | None
) -> None:
    """In the closed-loop band (lambda <= 1.03, o2 <= 1.5), GDI_INTAKE_VALVE_CARBON is dropped and CATALYST_OVERWHELMED wins."""
    _assert_inside_both_boxes(_OVERLAP_CLOSED_LOOP, ontology)
    dna = _gdi_cat_dna()

    chem, validity = classify(_OVERLAP_CLOSED_LOOP, dna, _IDLE, ontology, reading_high=reading_high)
    assert chem == ChemicalSignature.CATALYST_OVERWHELMED
    assert validity == SampleValidity.VALID
    assert rank_candidates(_OVERLAP_CLOSED_LOOP, dna, _IDLE, ontology, reading_high=reading_high)[0].signature == chem


def test_overlap_clearing_high_idle_decided_by_dual_idle_gates(ontology: dict) -> None:
    """With a clearing 2500 RPM reading, GDI_INTAKE_VALVE_CARBON survives and CATALYST_OVERWHELMED is dropped."""
    _assert_inside_both_boxes(_OVERLAP_MISFIRE, ontology)
    assert sample_validity(_CLEARING_HIGH) == SampleValidity.VALID
    dna = _gdi_cat_dna()

    matched = _matching_fault_candidates(_OVERLAP_MISFIRE, _IDLE, ontology, dna)
    survivors = apply_differentiators(matched, _OVERLAP_MISFIRE, dna, ontology, _IDLE, reading_high=_CLEARING_HIGH)
    assert "GDI_INTAKE_VALVE_CARBON" in survivors
    assert "CATALYST_OVERWHELMED" not in survivors

    chem, validity = classify(_OVERLAP_MISFIRE, dna, _IDLE, ontology, reading_high=_CLEARING_HIGH)
    assert chem == ChemicalSignature.GDI_INTAKE_VALVE_CARBON
    assert validity == SampleValidity.VALID
    assert rank_candidates(_OVERLAP_MISFIRE, dna, _IDLE, ontology, reading_high=_CLEARING_HIGH)[0].signature == chem


def test_overlap_persisting_overwhelmed_high_idle_gives_catalyst_overwhelmed(ontology: dict) -> None:
    """When 2500 RPM stays overwhelmed without clearing, GDI_INTAKE_VALVE_CARBON is dropped and CATALYST_OVERWHELMED wins."""
    _assert_inside_both_boxes(_OVERLAP_MISFIRE, ontology)
    assert sample_validity(_PERSISTING_OVERWHELMED_HIGH) == SampleValidity.VALID
    dna = _gdi_cat_dna()

    matched = _matching_fault_candidates(_OVERLAP_MISFIRE, _IDLE, ontology, dna)
    survivors = apply_differentiators(
        matched, _OVERLAP_MISFIRE, dna, ontology, _IDLE, reading_high=_PERSISTING_OVERWHELMED_HIGH
    )
    assert "CATALYST_OVERWHELMED" in survivors
    assert "GDI_INTAKE_VALVE_CARBON" not in survivors

    chem, validity = classify(_OVERLAP_MISFIRE, dna, _IDLE, ontology, reading_high=_PERSISTING_OVERWHELMED_HIGH)
    assert chem == ChemicalSignature.CATALYST_OVERWHELMED
    assert validity == SampleValidity.VALID
    assert (
        rank_candidates(_OVERLAP_MISFIRE, dna, _IDLE, ontology, reading_high=_PERSISTING_OVERWHELMED_HIGH)[0].signature
        == chem
    )
