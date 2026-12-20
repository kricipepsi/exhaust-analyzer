"""T-AUD-1056: turbo-seal route accepts stoichiometric combustion lambda.

Post-combustion HC from oil cracking in a turbine housing enters the carbon
denominator of ``lambda_chem``, pulling analyser lambda below 1.00 while
combustion itself stays stoichiometric (RULING_22_23 023-Q02). Accepting
``lambda_combustion`` (Brettschneider with HC left out) beside ``lambda_chem``
routes zero-O2 turbine-seal readings to ``POA_SIGNATURE`` while keeping the
existing ``lambda_chem`` path and forced-induction / CO guards intact.
"""

from __future__ import annotations

import dataclasses

import pytest

from gaslab import brettschneider, rule_engine
from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology

_DNA = GasLabDnaView(
    engine_displacement_liters=2.0,
    cylinder_count=4,
    number_of_banks=1,
    euro_emission_category="Euro 4",
    fuel_delivery_type="PORT",
    induction_type="forced",
    upstream_o2_type="WIDEBAND",
    has_catalyst=True,
    egr_equipped=False,
    confidence="HIGH",
)

_HIGH = GasReading(hc=130, co=0.0, co2=14.9, o2=0.1, nox=50)


def _classify_idle(
    *,
    hc: int = 720,
    co: float = 0.07,
    co2: float = 14.8,
    o2: float = 0.0,
    nox: int = 50,
    dna: GasLabDnaView = _DNA,
) -> ChemicalSignature:
    reading = GasReading(hc=hc, co=co, co2=co2, o2=o2, nox=nox)
    return rule_engine.classify(
        reading,
        dna,
        EngineStateBucket.STABILIZED_IDLE,
        load_ontology(),
        reading_high=_HIGH,
    )[0]


def test_a_pin_lambda_chem_and_lambda_combustion() -> None:
    """R3(a): HC 720, O2 0 gives lambda_chem ~0.970 and lambda_combustion ~0.998."""
    reading = GasReading(hc=720, co=0.07, co2=14.8, o2=0.0, nox=50)
    assert brettschneider.lambda_chem(reading) == pytest.approx(0.970, abs=0.001)
    assert brettschneider.lambda_combustion(reading) == pytest.approx(0.998, abs=0.001)
    assert brettschneider.lambda_combustion(reading) == brettschneider.lambda_chem(
        dataclasses.replace(reading, hc=0)
    )


@pytest.mark.parametrize("hc", [600, 720, 900])
def test_b_decisive_zero_o2_turbo_seal_routes_to_poa_signature(hc: int) -> None:
    """R3(b): HC 600, 720, 900 with O2 0 routes forced-induction leak to POA_SIGNATURE."""
    assert _classify_idle(hc=hc, o2=0.0) == ChemicalSignature.POA_SIGNATURE


def test_c_pin_existing_o2_0_65_path_stays_poa_signature() -> None:
    """R3(c): HC 720, O2 0.65 keeps routing to POA_SIGNATURE via lambda_chem."""
    assert _classify_idle(hc=720, o2=0.65) == ChemicalSignature.POA_SIGNATURE


def test_d_guard_naturally_aspirated_not_poa_signature() -> None:
    """R3(d): naturally aspirated engine with HC 720, O2 0 is not POA_SIGNATURE."""
    na_dna = _DNA.model_copy(update={"induction_type": "naturally_aspirated"})
    assert _classify_idle(hc=720, o2=0.0, dna=na_dna) != ChemicalSignature.POA_SIGNATURE


def test_e_guard_elevated_co_0_20_not_poa_signature() -> None:
    """R3(e): CO 0.20 % (> 0.10 % turbo-seal guard) with HC 720, O2 0 is not POA_SIGNATURE."""
    assert _classify_idle(hc=720, co=0.20, o2=0.0) != ChemicalSignature.POA_SIGNATURE
