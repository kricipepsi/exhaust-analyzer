"""T-AUD-979: a lean idle reading is LEAN_MIXTURE; O2_SENSOR_BIASED_HIGH needs a negative fuel trim.

R1 moves LEAN_MIXTURE co2 max to 13.6 (dry mass balance at O2 2.5 %, lambda about 1.13) and the
O2_SENSOR_BIASED_HIGH box to GASWIKI-05 FAULT_O2_SENSOR_BIASED_HIGH (T-AUD-969: 963-Q15). R2: the two
boxes hold the same lean exhaust, so the fuel trim separates them: below -5 % the ECU leans the engine
(GASWIKI-05 FAULT_O2_SENSOR_BIASED_HIGH, -5 to -25 % trim). Plan correction 1: C1, C2.
"""

from __future__ import annotations

import pytest

from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.rule_engine import _signature_matches, classify


@pytest.fixture(scope="module")
def ontology() -> dict:
    return load_ontology()


def _dna(upstream_o2_type: str) -> GasLabDnaView:
    """The ``_dna()`` of ``test_t_aud_575_leak_dilution_co`` with the sensor type as a parameter."""
    return GasLabDnaView(
        engine_displacement_liters=2.0,
        cylinder_count=4,
        number_of_banks=1,
        euro_emission_category="Euro 4",
        fuel_delivery_type="PORT",
        induction_type="NA",
        upstream_o2_type=upstream_o2_type,
        has_catalyst=True,
        egr_equipped=False,
        confidence="HIGH",
    )


_SENSORS = ("WIDEBAND", "NARROWBAND")
_LEAN_READINGS = ((13.5, 2.5), (13.4, 2.6), (13.2, 2.9))  # (co2, o2): lean idle at lambda about 1.13-1.16
_CASES = [(sensor, co2, o2) for sensor in _SENSORS for co2, o2 in _LEAN_READINGS]


def _classify(ontology: dict, sensor: str, co2: float, o2: float, fuel_trim: float | None) -> ChemicalSignature:
    reading = GasReading(hc=100, co=0.05, co2=co2, o2=o2, nox=100)
    chem, _ = classify(reading, _dna(sensor), EngineStateBucket.STABILIZED_IDLE, ontology, fuel_trim=fuel_trim)
    return chem


@pytest.mark.parametrize(("sensor", "co2", "o2"), _CASES)
def test_a_no_trim_is_lean_mixture(ontology: dict, sensor: str, co2: float, o2: float) -> None:
    assert _classify(ontology, sensor, co2, o2, None) == ChemicalSignature.LEAN_MIXTURE


@pytest.mark.parametrize(("sensor", "co2", "o2"), _CASES)
def test_b_positive_trim_is_lean_mixture(ontology: dict, sensor: str, co2: float, o2: float) -> None:
    assert _classify(ontology, sensor, co2, o2, 15.0) == ChemicalSignature.LEAN_MIXTURE


@pytest.mark.parametrize(("sensor", "co2", "o2"), _CASES)
def test_c_negative_trim_is_o2_sensor_biased_high(ontology: dict, sensor: str, co2: float, o2: float) -> None:
    assert _classify(ontology, sensor, co2, o2, -15.0) == ChemicalSignature.O2_SENSOR_BIASED_HIGH


@pytest.mark.parametrize("sensor", _SENSORS)
def test_c1_no_trim_leak_stays_exhaust_air_leak(ontology: dict, sensor: str) -> None:
    """C1: without trim evidence the leak chemistry state wins over the widened O2 high box."""
    reading = GasReading(hc=50, co=0.2, co2=11.7, o2=4.5, nox=40)
    chem, _ = classify(reading, _dna(sensor), EngineStateBucket.STABILIZED_IDLE, ontology)
    assert chem == ChemicalSignature.EXHAUST_AIR_LEAK


# C2: lambda about 1.06 sits in the O2 high box only (NARROWBAND: the wideband box starts at lambda 1.12).
_C2_READING = dict(hc=50, co=0.05, co2=14.0, o2=1.3, nox=50)


def test_c2_trim_below_minus_5_is_o2_sensor_biased_high(ontology: dict) -> None:
    chem, _ = classify(GasReading(**_C2_READING), _dna("NARROWBAND"), EngineStateBucket.STABILIZED_IDLE,  # type: ignore[arg-type]
                       ontology, fuel_trim=-6.0)
    assert chem == ChemicalSignature.O2_SENSOR_BIASED_HIGH


def test_c2_trim_minus_5_exactly_is_not_o2_sensor_biased_high(ontology: dict) -> None:
    chem, _ = classify(GasReading(**_C2_READING), _dna("NARROWBAND"), EngineStateBucket.STABILIZED_IDLE,  # type: ignore[arg-type]
                       ontology, fuel_trim=-5.0)
    assert chem != ChemicalSignature.O2_SENSOR_BIASED_HIGH


# One case per R1 bound edge: (fault, gas, "min"/"max", ruling value, a point inside the rest of the box).
_LEAN_INSIDE = {"hc": 150.0, "co": 0.05, "co2": 12.0, "o2": 5.0, "nox": 100.0, "lambda": 1.3}
_HIGH_INSIDE = {"hc": 50.0, "co": 0.15, "co2": 13.0, "o2": 3.0, "nox": 100.0, "lambda": 1.2}
_EDGES = [
    ("LEAN_MIXTURE", "co2", "max", 13.6, _LEAN_INSIDE),
    ("O2_SENSOR_BIASED_HIGH", "co", "max", 0.3, _HIGH_INSIDE),
    ("O2_SENSOR_BIASED_HIGH", "co2", "min", 11.3, _HIGH_INSIDE),
    ("O2_SENSOR_BIASED_HIGH", "co2", "max", 14.6, _HIGH_INSIDE),
    ("O2_SENSOR_BIASED_HIGH", "o2", "min", 1.1, _HIGH_INSIDE),
    ("O2_SENSOR_BIASED_HIGH", "o2", "max", 5.5, _HIGH_INSIDE),
    ("O2_SENSOR_BIASED_HIGH", "lambda", "min", 1.05, _HIGH_INSIDE),
    ("O2_SENSOR_BIASED_HIGH", "lambda", "max", 1.33, _HIGH_INSIDE),
]


@pytest.mark.parametrize(("fault", "gas", "side", "ruling", "inside"), _EDGES)
def test_r1_bound_edge(ontology: dict, fault: str, gas: str, side: str, ruling: float, inside: dict) -> None:
    signature = ontology["faults"][fault]["signature"]
    edge = signature[gas][side]
    assert edge == ruling
    assert _signature_matches(signature, {**inside, gas: edge})
    beyond = edge + 0.01 if side == "max" else edge - 0.01
    assert not _signature_matches(signature, {**inside, gas: beyond})
