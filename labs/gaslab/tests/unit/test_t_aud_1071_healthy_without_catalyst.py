"""T-AUD-1071: a healthy closed-loop car without a catalyst classifies NORMAL_OPERATION at warm idle."""

from __future__ import annotations

import pytest

from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.ranking import rank_candidates
from gaslab.rule_engine import classify

_IDLE = EngineStateBucket.STABILIZED_IDLE
_NORMAL = ChemicalSignature.NORMAL_OPERATION
_HEALTHY = GasReading(hc=100, co=0.7, co2=14.0, o2=0.5, nox=60)  # centre of the Walker engine-out band
_HEALTHY_2500 = GasReading(hc=60, co=0.5, co2=14.6, o2=0.5, nox=300)


def _dna(**changes) -> GasLabDnaView:
    fields = dict(
        engine_displacement_liters=1.6, cylinder_count=4, number_of_banks=1, euro_emission_category="Euro 1",
        fuel_delivery_type="PORT_INJECTION", induction_type="NATURALLY_ASPIRATED", upstream_o2_type="NARROWBAND",
        has_catalyst=False, egr_equipped=False, confidence="HIGH",
    )
    return GasLabDnaView(**{**fields, **changes})


def _state(reading: GasReading = _HEALTHY, dna: GasLabDnaView | None = None, **context) -> ChemicalSignature:
    return classify(reading, dna or _dna(), _IDLE, load_ontology(), **{"closed_loop_proven": True, **context})[0]


@pytest.mark.parametrize("reading", [
    _HEALTHY,
    GasReading(hc=120, co=0.6, co2=14.7, o2=0.7, nox=60),  # textbook, before catalyst
    GasReading(hc=75, co=0.5, co2=14.4, o2=0.3, nox=0),
    GasReading(hc=125, co=0.9, co2=13.5, o2=0.7, nox=100),
])
def test_healthy_engine_out_idle_is_normal(reading):
    assert _state(reading) is _NORMAL


def test_healthy_two_speed_with_small_trims_is_normal():
    assert _state(reading_high=_HEALTHY_2500, fuel_trim=9.9, fuel_trim_high=-9.9) is _NORMAL


def test_ranking_agrees_with_classify():
    ontology = load_ontology()
    assert rank_candidates(_HEALTHY, _dna(), _IDLE, ontology, closed_loop_proven=True)[0].signature is _NORMAL
    assert rank_candidates(_HEALTHY, _dna(), _IDLE, ontology, fuel_trim=-20.0, closed_loop_proven=True)[0].signature is not _NORMAL


@pytest.mark.parametrize("dna", [_dna(has_catalyst=True), _dna(upstream_o2_type="NONE")])
def test_catalyst_and_open_loop_cars_keep_their_verdict(dna):
    assert _state(dna=dna) is not _NORMAL


@pytest.mark.parametrize("context", [
    {"fuel_trim": 10.0}, {"fuel_trim": -10.0}, {"fuel_trim": 0.0, "fuel_trim_high": 10.0},
])
def test_compensating_trim_is_not_normal(context):
    assert _state(**context) is not _NORMAL


@pytest.mark.parametrize("high", [
    GasReading(hc=126, co=0.5, co2=14.6, o2=0.5, nox=300),
    GasReading(hc=60, co=1.0, co2=14.4, o2=0.8, nox=300),
    GasReading(hc=60, co=0.2, co2=14.0, o2=2.0, nox=300),  # lean
    GasReading(hc=60, co=0.9, co2=14.4, o2=0.0, nox=300),  # rich
    GasReading(hc=60, co=0.5, co2=8.0, o2=0.5, nox=300),  # diluted, INVALID
])
def test_faulty_2500_reading_is_not_normal(high):
    assert _state(reading_high=high) is not _NORMAL


@pytest.mark.parametrize("reading", [
    GasReading(hc=100, co=2.5, co2=13.5, o2=0.3, nox=60),  # rich
    GasReading(hc=100, co=0.5, co2=13.5, o2=2.0, nox=60),  # lean
    GasReading(hc=600, co=0.7, co2=13.5, o2=0.7, nox=40),  # misfire
    GasReading(hc=126, co=0.7, co2=14.0, o2=0.5, nox=60),
    GasReading(hc=100, co=0.7, co2=14.0, o2=0.5, nox=101),
])
def test_reading_outside_the_box_is_not_normal(reading):
    assert _state(reading) is not _NORMAL
