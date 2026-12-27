"""T-AUD-1323 (GASLab simplification G2): the gas reading names no worn-engine part.

Five gases cannot separate rings, valve seals, a worn engine and turbo oil (T-AUD-1241, 1245, 1246, 1248), so none of them is a
GASLab state. The dead catalyst (Rule 7.6) and the ignition over-advance keep their precedence before bound matching.
"""

from __future__ import annotations

import pytest

from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading, SampleValidity
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.process import GasLabContext, process
from gaslab.rule_engine import classify

_WEAR = {"WORN_ENGINE", "WORN_VALVE_SEALS", "WORN_PISTON_RINGS", "POA_SIGNATURE"}


def _dna(induction_type: str = "NA") -> GasLabDnaView:
    return GasLabDnaView(
        engine_displacement_liters=2.0, cylinder_count=4, number_of_banks=1, euro_emission_category="Euro 4",
        fuel_delivery_type="PORT", induction_type=induction_type, upstream_o2_type="WIDEBAND", has_catalyst=True,
        egr_equipped=False, confidence="HIGH",
    )


def _classify(
    idle: GasReading, high: GasReading | None, induction_type: str = "NA"
) -> tuple[ChemicalSignature, SampleValidity]:
    return classify(
        idle, _dna(induction_type), EngineStateBucket.STABILIZED_IDLE, load_ontology(), reading_high=high
    )


def test_ontology_has_no_wear_box() -> None:
    """NEW: no fault box and no route edge names a worn-engine part."""
    faults = load_ontology()["faults"]
    assert not _WEAR & set(faults)
    routes = [e for f in faults.values() for e in f.get("differentiator_edges") or [] if "routes_to" in e]
    assert routes == []


@pytest.mark.parametrize(
    ("idle", "high", "induction_type"),
    [
        (GasReading(hc=300, co=0.1, co2=14.7, o2=0.3, nox=60), GasReading(hc=10, co=0.05, co2=15.3, o2=0.1, nox=20), "NA"),
        (GasReading(hc=120, co=0.1, co2=14.7, o2=0.3, nox=60), GasReading(hc=350, co=0.7, co2=14.3, o2=0.2, nox=60), "NA"),
        (GasReading(hc=120, co=0.1, co2=14.7, o2=0.3, nox=60), GasReading(hc=140, co=0.15, co2=14.7, o2=0.3, nox=60), "NA"),
        (GasReading(hc=550, co=0.05, co2=14.8, o2=0.1, nox=50), GasReading(hc=150, co=0.05, co2=15.0, o2=0.1, nox=50), "forced"),
        (GasReading(hc=200, co=0.2, co2=14.0, o2=0.2, nox=60), None, "NA"),
    ],
    ids=["1246_hc300_clean_2500", "1241_rings", "1241_q12_band", "1245_turbo_oil", "1248_idle_only"],
)
def test_wear_reading_names_no_part(idle: GasReading, high: GasReading | None, induction_type: str) -> None:
    """NEW: the WEAR probes matched a worn part; no other box holds them, so they are UNCLASSIFIED."""
    assert _classify(idle, high, induction_type) == (ChemicalSignature.UNCLASSIFIED, SampleValidity.VALID)


def test_dead_catalyst_at_both_speeds_stays_overwhelmed() -> None:
    """PIN dead_cat_250_1.2: Rule 7.6 decides before INCOMPLETE_COMBUSTION, which also holds the idle reading."""
    idle = GasReading(hc=250, co=1.2, co2=12.8, o2=0.8, nox=60)
    high = GasReading(hc=220, co=1.1, co2=12.9, o2=0.8, nox=70)
    assert _classify(idle, high) == (ChemicalSignature.CATALYST_OVERWHELMED, SampleValidity.VALID)


def test_nox_spike_at_2500_stays_over_advanced() -> None:
    """PIN: a clean idle with a NOx-only spike at 2500 RPM is ignition over-advance (GASWIKI-05)."""
    idle = GasReading(hc=200, co=0.2, co2=14.5, o2=0.3, nox=40)
    high = GasReading(hc=50, co=0.1, co2=15.0, o2=0.3, nox=1500)
    assert _classify(idle, high) == (ChemicalSignature.TIMING_OVER_ADVANCED, SampleValidity.VALID)


@pytest.mark.parametrize(("trim_high", "expected"), [(-5.0, "EVAP_CANISTER_SATURATED"), (-18.0, "RICH_MIXTURE")])
def test_process_still_forwards_the_2500_trim(trim_high: float, expected: str) -> None:
    """PIN: ``fuel_trim_high`` left the wear route but still reaches the EVAP trim-fade rule through ``process``."""
    context = GasLabContext(
        dna=_dna(), engine_state=EngineStateBucket.STABILIZED_IDLE,
        reading_high=GasReading(hc=80, co=0.3, co2=14.8, o2=0.3, nox=50), fuel_trim=-20.0, fuel_trim_high=trim_high,
    )
    assert process(GasReading(hc=250, co=1.5, co2=13.5, o2=0.2, nox=10), context).chemical_state == expected
