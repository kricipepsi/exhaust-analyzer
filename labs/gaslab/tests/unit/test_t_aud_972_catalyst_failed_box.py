"""T-AUD-972: a warm-idle failed catalyst is CATALYST_NOT_LIGHTING_OFF on a car with a catalyst.

A failed catalyst leaves the engine-out gases nearly unconverted: CO 0.5-2.0 %, HC 75-400 ppm, O2 0.3-1.7 %,
CO2 12.5-14.7 %, lambda 0.98-1.02 (RULING_963 963-Q13). The box keeps its ``has_catalyst`` dna_gate.
"""

from __future__ import annotations

import pytest

from gaslab.brettschneider import lambda_chem
from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading, SampleValidity
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.rule_engine import classify

_BOX = "CATALYST_NOT_LIGHTING_OFF"


@pytest.fixture(scope="module")
def ontology() -> dict:
    return load_ontology()


def _dna(has_catalyst: bool) -> GasLabDnaView:
    """The minimal valid DNA of ``test_t_aud_575_leak_dilution_co._dna()``, with ``has_catalyst`` set."""
    return GasLabDnaView(
        engine_displacement_liters=2.0,
        cylinder_count=4,
        number_of_banks=1,
        euro_emission_category="Euro 4",
        fuel_delivery_type="PORT",
        induction_type="NA",
        upstream_o2_type="WIDEBAND",
        has_catalyst=has_catalyst,
        egr_equipped=False,
        confidence="HIGH",
    )


def _classify(
    ontology: dict, gases: dict[str, float], has_catalyst: bool = True,
) -> tuple[ChemicalSignature, SampleValidity]:
    reading = GasReading(**gases)  # type: ignore[arg-type]
    return classify(reading, _dna(has_catalyst), EngineStateBucket.STABILIZED_IDLE, ontology)


def test_signature_is_the_963_q13_band(ontology: dict) -> None:
    sig = ontology["faults"][_BOX]["signature"]
    bounds = {gas: (sig[gas]["min"], sig[gas]["max"]) for gas in ("hc", "co", "co2", "o2", "lambda")}
    assert bounds == {  # RULING_963 963-Q13
        "hc": (75, 400),
        "co": (0.5, 2.0),
        "co2": (12.5, 14.7),
        "o2": (0.3, 1.7),
        "lambda": (0.98, 1.02),
    }


# 963-Q13 band readings: lambda about 0.998, CO + CO2 + O2 inside the valid 14-16 %.
_RULING_READINGS = [
    dict(hc=200, co=1.2, co2=13.6, o2=0.9, nox=50),
    dict(hc=150, co=0.8, co2=14.0, o2=0.6, nox=50),
]


@pytest.mark.parametrize("gases", _RULING_READINGS)
def test_a_failed_catalyst_band_with_catalyst(ontology: dict, gases: dict[str, float]) -> None:
    assert _classify(ontology, gases, has_catalyst=True) == (ChemicalSignature(_BOX), SampleValidity.VALID)


@pytest.mark.parametrize("gases", _RULING_READINGS)
def test_b_failed_catalyst_band_without_catalyst(ontology: dict, gases: dict[str, float]) -> None:
    chem, _ = _classify(ontology, gases, has_catalyst=False)
    assert chem != ChemicalSignature(_BOX)


# One reading per bound edge: the gas sits on the loaded bound; the other gases keep lambda and the triangle sum
# inside their bands and stay outside the narrower competing boxes.
_EDGE_COMPANIONS: dict[tuple[str, str], dict[str, float]] = {
    ("hc", "min"): dict(co=0.6, co2=13.0, o2=0.4, nox=50),
    ("hc", "max"): dict(co=0.6, co2=13.6, o2=0.6, nox=50),
    ("co", "min"): dict(hc=100, co2=13.6, o2=0.6, nox=50),
    ("co", "max"): dict(hc=100, co2=13.0, o2=1.2, nox=50),
    ("co2", "min"): dict(hc=100, co=1.0, o2=0.6, nox=50),
    ("co2", "max"): dict(hc=100, co=0.6, o2=0.6, nox=50),
    ("o2", "min"): dict(hc=80, co=0.6, co2=14.5, nox=50),
    ("o2", "max"): dict(hc=150, co=2.0, co2=13.0, nox=50),
}


@pytest.mark.parametrize(("gas", "side"), list(_EDGE_COMPANIONS))
def test_gas_bound_edge_is_in_the_box(ontology: dict, gas: str, side: str) -> None:
    edge = ontology["faults"][_BOX]["signature"][gas][side]
    gases = {**_EDGE_COMPANIONS[(gas, side)], gas: edge}
    assert _classify(ontology, gases) == (ChemicalSignature(_BOX), SampleValidity.VALID)


# Lambda is computed (Brettschneider), so each reading sits within 0.005 inside the loaded lambda bound.
_LAMBDA_EDGE_READINGS = {
    "min": dict(hc=100, co=1.4, co2=13.6, o2=0.6, nox=50),
    "max": dict(hc=100, co=0.6, co2=13.0, o2=0.8, nox=50),
}


@pytest.mark.parametrize("side", list(_LAMBDA_EDGE_READINGS))
def test_lambda_bound_edge_is_in_the_box(ontology: dict, side: str) -> None:
    bounds = ontology["faults"][_BOX]["signature"]["lambda"]
    gases = _LAMBDA_EDGE_READINGS[side]
    lam = lambda_chem(GasReading(**gases))  # type: ignore[arg-type]
    if side == "min":
        assert bounds["min"] <= lam <= bounds["min"] + 0.005
    else:
        assert bounds["max"] - 0.005 <= lam <= bounds["max"]
    assert _classify(ontology, gases) == (ChemicalSignature(_BOX), SampleValidity.VALID)
