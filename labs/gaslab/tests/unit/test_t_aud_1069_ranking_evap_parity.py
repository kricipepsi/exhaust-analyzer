"""T-AUD-1069: classify() EVAP separators (T-AUD-1060 metering, T-AUD-1068 trim fade); the ranking twin went in T-AUD-1285.

Before the fix the ranked list led with EGR_STUCK_OPEN or RICH_MIXTURE where classify() gives EVAP_CANISTER_SATURATED.
The rules have one home each: rule_engine._separate_egr_evap_by_maf_trim and _separate_evap_by_trim_fade.
Tags: NEW fails on the base.
"""
from __future__ import annotations

import pytest

from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.rule_engine import classify

_STATE = EngineStateBucket.STABILIZED_IDLE
_HIGH_1060 = GasReading(hc=80, co=0.3, co2=14.8, o2=0.3, nox=50)
_IDLE_1060 = GasReading(hc=120, co=1.0, co2=12.8, o2=0.3, nox=10)
_IDLE_1068 = GasReading(hc=250, co=1.5, co2=13.5, o2=0.2, nox=10)


def _dna(strategy: str, egr: bool) -> GasLabDnaView:
    return GasLabDnaView(
        engine_displacement_liters=2.0, cylinder_count=4, number_of_banks=1, euro_emission_category="Euro 3",
        fuel_delivery_type="PORT", induction_type="naturally_aspirated", upstream_o2_type="NARROWBAND",
        has_catalyst=True, egr_equipped=egr, confidence="HIGH", air_metering_strategy=strategy,
    )


_CASES = [
    # T-AUD-1060 decisive and guard: MAF + idle trim <= -12 -> EVAP; MAP keeps EGR
    (_IDLE_1060, "MAF_ONLY", True, -20.0, None, ChemicalSignature.EVAP_CANISTER_SATURATED),
    (_IDLE_1060, "MAF_ONLY", True, -12.0, None, ChemicalSignature.EVAP_CANISTER_SATURATED),
    (_IDLE_1060, "MAF_ONLY", True, -11.9, None, ChemicalSignature.EGR_STUCK_OPEN),
    (_IDLE_1060, "MAP_ONLY_SPEED_DENSITY", True, -20.0, None, ChemicalSignature.EGR_STUCK_OPEN),
    # T-AUD-1068 decisive and guard: fading trim -> EVAP; flat or missing keeps RICH_MIXTURE; MAP + EGR keeps EGR
    (_IDLE_1068, "MAF_ONLY", False, -20.0, -5.0, ChemicalSignature.EVAP_CANISTER_SATURATED),
    (_IDLE_1068, "MAP_ONLY_SPEED_DENSITY", False, -12.0, -6.0, ChemicalSignature.EVAP_CANISTER_SATURATED),
    (_IDLE_1068, "MAF_ONLY", False, -20.0, -18.0, ChemicalSignature.RICH_MIXTURE),
    (_IDLE_1068, "MAF_ONLY", False, None, None, ChemicalSignature.RICH_MIXTURE),
    (_IDLE_1068, "MAP_ONLY_SPEED_DENSITY", True, -20.0, -5.0, ChemicalSignature.EGR_STUCK_OPEN),
]


@pytest.fixture(scope="module")
def ontology() -> dict:
    return load_ontology()


@pytest.mark.parametrize(("idle", "strategy", "egr", "trim", "trim_high", "expected"), _CASES)
def test_classify_evap_separators(
    ontology: dict, idle: GasReading, strategy: str, egr: bool, trim: float | None, trim_high: float | None,
    expected: ChemicalSignature,
) -> None:
    """PIN: classify() gives the signature each case comment names (T-AUD-1060, T-AUD-1068)."""
    dna = _dna(strategy, egr)
    kwargs = {"reading_high": _HIGH_1060, "fuel_trim": trim, "fuel_trim_high": trim_high}
    assert classify(idle, dna, _STATE, ontology, **kwargs)[0] == expected
