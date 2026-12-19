"""Tests for T-AUD-996 — idle-only CAM_TIMING_RETARDED_MAP vs RICH_MIXTURE overlap."""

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
        GasReading(hc=450, co=4.5, co2=11.5, o2=0.3, nox=5),
        GasReading(hc=420, co=5.5, co2=11.0, o2=0.2, nox=5),
    ],
    ids=["co_4.5_hc_450", "co_5.5_hc_420"],
)
def test_a_idle_only_overlap_keeps_rich_mixture(ontology: dict, reading: GasReading) -> None:
    """R2(a): idle-only overlap of CAM_TIMING_RETARDED_MAP and RICH_MIXTURE keeps RICH_MIXTURE."""
    dna = _dna()
    chem, _ = classify(reading, dna, EngineStateBucket.STABILIZED_IDLE, ontology)
    ranked = rank_candidates(reading, dna, EngineStateBucket.STABILIZED_IDLE, ontology)
    ranked_sigs = [c.signature for c in ranked]

    assert chem == ChemicalSignature.RICH_MIXTURE
    assert ranked_sigs[0] == ChemicalSignature.RICH_MIXTURE
    assert ChemicalSignature.CAM_TIMING_RETARDED_MAP not in ranked_sigs


def test_b_cam_map_with_2500_rpm_reading_still_holds(ontology: dict) -> None:
    """R2(b): reading pair from test_rule_engine::test_cam_map_fallback_needs_partial_normalisation still holds."""
    dna = _dna()
    reading_idle = GasReading(hc=400, co=3.5, co2=10.5, o2=0.0, nox=5)
    reading_high = GasReading(hc=200, co=2.5, co2=12.0, o2=0.1, nox=150)

    chem, _ = classify(reading_idle, dna, EngineStateBucket.STABILIZED_IDLE, ontology, reading_high=reading_high)
    assert chem == ChemicalSignature.CAM_TIMING_RETARDED_MAP
