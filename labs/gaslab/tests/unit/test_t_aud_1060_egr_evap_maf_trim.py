"""T-AUD-1060: on a MAF-only engine, a strongly negative idle trim separates EVAP_CANISTER_SATURATED from EGR_STUCK_OPEN.

R1 adds ``maf_evap_trim_max: -12.0`` under ``EGR_STUCK_OPEN`` in ``gas_lab_ontology.yaml``.
R2 adds ``_separate_egr_evap_by_maf_trim`` in ``rule_engine.py``: when both ``EGR_STUCK_OPEN`` and
``EVAP_CANISTER_SATURATED`` survive, ``air_metering_strategy == "MAF_ONLY"``, and
``fuel_trim <= maf_evap_trim_max``, ``EGR_STUCK_OPEN`` is dropped so ``EVAP_CANISTER_SATURATED`` wins.
MAP, dual, unknown metering, and missing/mild trims keep ``EGR_STUCK_OPEN``.
"""

from __future__ import annotations

import pytest

from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.rule_engine import classify

_IDLE = GasReading(hc=120, co=1.0, co2=12.8, o2=0.3, nox=10)
_HIGH = GasReading(hc=80, co=0.3, co2=14.8, o2=0.3, nox=50)


@pytest.fixture(scope="module")
def ontology() -> dict:
    return load_ontology()


def _dna(air_metering_strategy: str) -> GasLabDnaView:
    return GasLabDnaView(
        engine_displacement_liters=2.0,
        cylinder_count=4,
        number_of_banks=1,
        euro_emission_category="Euro 3",
        fuel_delivery_type="PORT",
        induction_type="naturally_aspirated",
        upstream_o2_type="NARROWBAND",
        has_catalyst=True,
        egr_equipped=True,
        air_metering_strategy=air_metering_strategy,
        confidence="HIGH",
    )


@pytest.mark.parametrize("fuel_trim", [-20.0, -12.0])
def test_a_maf_only_strong_negative_trim_favours_evap(ontology: dict, fuel_trim: float) -> None:
    chem = classify(
        _IDLE,
        _dna("MAF_ONLY"),
        EngineStateBucket.STABILIZED_IDLE,
        ontology,
        reading_high=_HIGH,
        fuel_trim=fuel_trim,
    )[0]
    assert chem == ChemicalSignature.EVAP_CANISTER_SATURATED


@pytest.mark.parametrize("fuel_trim", [-11.9, None])
def test_b_maf_only_mild_or_missing_trim_keeps_egr(ontology: dict, fuel_trim: float | None) -> None:
    chem = classify(
        _IDLE,
        _dna("MAF_ONLY"),
        EngineStateBucket.STABILIZED_IDLE,
        ontology,
        reading_high=_HIGH,
        fuel_trim=fuel_trim,
    )[0]
    assert chem == ChemicalSignature.EGR_STUCK_OPEN


@pytest.mark.parametrize(
    "air_metering_strategy",
    ["MAP_ONLY_SPEED_DENSITY", "DUAL_MAF_MAP_CROSSCHECK", "UNKNOWN"],
)
def test_c_non_maf_only_strategy_keeps_egr(ontology: dict, air_metering_strategy: str) -> None:
    chem = classify(
        _IDLE,
        _dna(air_metering_strategy),
        EngineStateBucket.STABILIZED_IDLE,
        ontology,
        reading_high=_HIGH,
        fuel_trim=-20.0,
    )[0]
    assert chem == ChemicalSignature.EGR_STUCK_OPEN


def test_d_pin_maf_evap_trim_max(ontology: dict) -> None:
    assert ontology["faults"]["EGR_STUCK_OPEN"]["maf_evap_trim_max"] == -12.0
