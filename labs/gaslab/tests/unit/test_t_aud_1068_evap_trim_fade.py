"""T-AUD-1068: a strongly negative idle trim that fades at 2500 RPM decides EVAP_CANISTER_SATURATED.

Source: answer 26:114 (963-Q17, RULING_963): a loaded canister trims about -25 % at warm idle and toward 0 % at
~2500 RPM; a steady fuelling fault trims flat. The EVAP box CO2 max 15.0 (T-AUD-1062) lets valid rich readings reach the box.
"""
from __future__ import annotations

import pytest

from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.rule_engine import classify

IDLE_RICH = GasReading(hc=250, co=1.5, co2=13.5, o2=0.2, nox=10)
HIGH = GasReading(hc=80, co=0.3, co2=14.8, o2=0.3, nox=50)


def _dna(strategy: str = "MAF_ONLY", egr: bool = False) -> GasLabDnaView:
    return GasLabDnaView(
        engine_displacement_liters=2.0, cylinder_count=4, number_of_banks=1, euro_emission_category="Euro 3",
        fuel_delivery_type="PORT", induction_type="naturally_aspirated", upstream_o2_type="NARROWBAND",
        has_catalyst=True, egr_equipped=egr, confidence="HIGH", air_metering_strategy=strategy,
    )


def _run(reading: GasReading, trim: float | None, trim_high: float | None, dna: GasLabDnaView | None = None) -> str:
    return classify(
        reading, dna or _dna(), EngineStateBucket.STABILIZED_IDLE, load_ontology(),
        reading_high=HIGH, fuel_trim=trim, fuel_trim_high=trim_high,
    )[0].value


@pytest.mark.parametrize("strategy", ["MAF_ONLY", "MAP_ONLY_SPEED_DENSITY"])
@pytest.mark.parametrize(("trim", "trim_high"), [(-20.0, -5.0), (-12.0, -6.0), (-20.0, -10.0)])
def test_fading_negative_trim_decides_evap(strategy: str, trim: float, trim_high: float) -> None:
    """(a) decisive: idle trim <= -12 and 2500 trim >= half of it -> EVAP, not RICH_MIXTURE."""
    assert _run(IDLE_RICH, trim, trim_high, _dna(strategy)) == ChemicalSignature.EVAP_CANISTER_SATURATED.value


@pytest.mark.parametrize(("trim", "trim_high"), [(-20.0, -10.1), (-20.0, -18.0), (-11.9, -2.0), (None, None), (-20.0, None), (None, -5.0)])
def test_flat_weak_or_missing_trim_keeps_rich_mixture(trim: float | None, trim_high: float | None) -> None:
    """(b) guard: a flat, weak or missing trim keeps today's RICH_MIXTURE."""
    assert _run(IDLE_RICH, trim, trim_high) == ChemicalSignature.RICH_MIXTURE.value


def test_egr_stays_for_the_metering_separator() -> None:
    """(c) guard: on a MAP engine with EGR the fade rule keeps EGR_STUCK_OPEN (T-AUD-1060 decides, rank wins)."""
    dna = _dna("MAP_ONLY_SPEED_DENSITY", egr=True)
    assert _run(IDLE_RICH, -20.0, -5.0, dna) == ChemicalSignature.EGR_STUCK_OPEN.value


def test_ontology_pins() -> None:
    """(d) PIN: the two ontology values this row sets."""
    entry = load_ontology()["faults"]["EVAP_CANISTER_SATURATED"]
    assert entry["evap_idle_trim_max"] == -12.0
    assert entry["evap_trim_fade_ratio"] == 0.5
