"""T-AUD-833 (logic defect T-AUD-673 D13): cam-timing and timing-override hits rank SPECIFIC, not DEFINITIVE.

GASWIKI-10 §10.5: the cam-timing override (RULE_WVT) resolves to SPECIFIC; GASWIKI-06B and -05 give CAM_TIMING_* and
TIMING_OVER_ADVANCED match_class SPECIFIC (ceiling 0.80 at HIGH DNA). Before the fix the hit took the DEFINITIVE
ceiling 0.90 (CAM_TIMING_RETARDED_MAF 0.8349 at HIGH).
Tags: NEW fails on the base; PIN passes there and after.
"""

from __future__ import annotations

import pytest

from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.ranking import MatchType, classify_top3, rank_candidates

_DNA = GasLabDnaView(
    engine_displacement_liters=2.0, cylinder_count=4, number_of_banks=1, euro_emission_category="EURO_4",
    fuel_delivery_type="PORT_INJECTION", induction_type="NATURALLY_ASPIRATED", upstream_o2_type="NARROWBAND",
    has_catalyst=True, egr_equipped=False, confidence="HIGH",
)
_CAM_MAF = GasReading(hc=1200, co=0.2, co2=11.5, o2=3.0, nox=10)


def test_cam_timing_hit_is_specific() -> None:
    """NEW: the RULE_WVT hit is SPECIFIC and its top-3 confidence keeps the SPECIFIC HIGH ceiling 0.80."""
    ontology = load_ontology()
    ranked = rank_candidates(_CAM_MAF, _DNA, EngineStateBucket.STABILIZED_IDLE, ontology)
    assert ranked[0].signature == ChemicalSignature.CAM_TIMING_RETARDED_MAF
    assert ranked[0].match_type == MatchType.SPECIFIC
    assert classify_top3(_CAM_MAF, _DNA, EngineStateBucket.STABILIZED_IDLE, ontology)[0][1] <= 0.80


@pytest.mark.parametrize(
    ("reading", "state", "signature"),
    [
        (GasReading(hc=200, co=0.8, co2=13.0, o2=0.9, nox=100), EngineStateBucket.STABILIZED_IDLE,
         ChemicalSignature.CATALYST_OVERWHELMED),  # atlas 05 match_class SPECIFIC
        (GasReading(hc=300, co=0.9, co2=13.0, o2=0.3, nox=100), EngineStateBucket.REGULATORY_HIGH_IDLE,
         ChemicalSignature.WORN_PISTON_RINGS),  # atlas 06A "SPECIFIC (via RPM differential)"
    ],
)
def test_rpm_routed_specific_hit_is_specific(
    reading: GasReading, state: EngineStateBucket, signature: ChemicalSignature
) -> None:
    """NEW (review correction): an RPM-routed hit whose atlas class is SPECIFIC ranks SPECIFIC."""
    ranked = rank_candidates(reading, _DNA, state, load_ontology(), reading_high=reading)
    assert (ranked[0].signature, ranked[0].match_type) == (signature, MatchType.SPECIFIC)


def test_other_definitive_hit_stays_definitive() -> None:
    """PIN: a definitive hit outside the timing set (a flooded cranking sample) keeps DEFINITIVE."""
    reading = GasReading(hc=500, co=2.0, co2=1.0, o2=18.0, nox=0)
    ranked = rank_candidates(reading, _DNA, EngineStateBucket.CRANKING, load_ontology())
    assert ranked[0].match_type == MatchType.DEFINITIVE
