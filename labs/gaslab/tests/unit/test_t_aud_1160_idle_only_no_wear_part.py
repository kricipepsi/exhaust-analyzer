"""Tests for T-AUD-1160 — idle-only samples name neither WORN_PISTON_RINGS nor WORN_VALVE_SEALS."""

from __future__ import annotations

import pytest

from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.rule_engine import classify


@pytest.fixture(scope="module")
def ontology() -> dict:
    return load_ontology()


def _dna(**overrides: object) -> GasLabDnaView:
    """Build a minimal valid ``GasLabDnaView`` matching ``test_t_aud_994_worn_pair_idle_only._dna``."""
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
        GasReading(hc=250, co=0.3, co2=14.5, o2=0.3, nox=50),
        GasReading(hc=250, co=0.2, co2=14.4, o2=0.5, nox=50),
    ],
    ids=["p1_rings_edge_co2_14.5", "p1_seals_edge_co2_14.4"],
)
def test_new_idle_only_drops_wear_parts_to_unclassified(ontology: dict, reading: GasReading) -> None:
    """P1 NEW: idle-only readings that matched rings or seals return UNCLASSIFIED."""
    chem, _ = classify(reading, _dna(), EngineStateBucket.STABILIZED_IDLE, ontology)
    assert chem == ChemicalSignature.UNCLASSIFIED
