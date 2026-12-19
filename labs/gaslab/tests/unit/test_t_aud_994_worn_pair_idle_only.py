"""Tests for T-AUD-994 — idle-only WORN_ENGINE vs WORN_VALVE_SEALS overlap."""

from __future__ import annotations

import pytest

from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.ranking import rank_candidates
from gaslab.rule_engine import classify


@pytest.fixture(scope="module")
def ontology() -> dict:
    return load_ontology()


def _dna(**overrides: object) -> GasLabDnaView:
    """Build a minimal valid ``GasLabDnaView`` matching ``test_rule_engine._dna``."""
    defaults: dict[str, object] = dict(
        engine_displacement_liters=2.0,
        cylinder_count=4,
        number_of_banks=1,
        euro_emission_category="Euro 4",
        fuel_delivery_type="PORT",
        induction_type="NA",
        upstream_o2_type="WIDEBAND",
        has_catalyst=True,
        egr_equipped=False,
        confidence="HIGH",
    )
    defaults.update(overrides)
    return GasLabDnaView(**defaults)  # type: ignore[arg-type]


@pytest.mark.parametrize(
    "reading",
    [
        GasReading(hc=180, co=0.3, co2=14.0, o2=0.1, nox=50),
        GasReading(hc=240, co=0.35, co2=14.2, o2=0.2, nox=60),
        GasReading(hc=120, co=0.2, co2=13.5, o2=0.3, nox=20),
    ],
    ids=["hc_180_co_0.3", "hc_240_co_0.35", "hc_120_co_0.2"],
)
def test_a_idle_only_overlap_keeps_worn_engine(ontology: dict, reading: GasReading) -> None:
    """R3(a): idle-only overlap of WORN_ENGINE and WORN_VALVE_SEALS keeps WORN_ENGINE."""
    dna = _dna()
    chem, _ = classify(reading, dna, EngineStateBucket.STABILIZED_IDLE, ontology)
    ranked = rank_candidates(reading, dna, EngineStateBucket.STABILIZED_IDLE, ontology)
    ranked_sigs = [c.signature for c in ranked]

    assert chem == ChemicalSignature.WORN_ENGINE
    assert ranked_sigs[0] == ChemicalSignature.WORN_ENGINE
    assert ChemicalSignature.WORN_VALVE_SEALS not in ranked_sigs


def test_b_worn_valve_seals_with_2500_rpm_reading_still_holds(ontology: dict) -> None:
    """R3(b): valve-seal route with 2500 RPM reading (test_worn_valve_seals_trim_in_stable_band vector) still holds."""
    dna = _dna()
    reading_idle = GasReading(hc=500, co=0.9, co2=13.0, o2=0.2, nox=50)
    reading_high = GasReading(hc=30, co=0.15, co2=15.2, o2=0.1, nox=50)

    chem, _ = classify(reading_idle, dna, EngineStateBucket.STABILIZED_IDLE, ontology, reading_high=reading_high)
    assert chem == ChemicalSignature.WORN_VALVE_SEALS
