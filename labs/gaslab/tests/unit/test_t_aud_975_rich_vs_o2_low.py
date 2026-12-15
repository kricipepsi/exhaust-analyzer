"""T-AUD-975: a rich idle reading is RICH_MIXTURE; O2_SENSOR_BIASED_LOW needs a positive fuel trim.

R1 moves the O2_SENSOR_BIASED_LOW box to GASWIKI-05 FAULT_O2_SENSOR_BIASED_LOW (T-AUD-969: 963-Q16,
"λ 0.80–0.95: CO 1.8–7.6 %, CO₂ 10.3–14.1 %"). R2: a sensor biased low makes the ECU enrich, so the two
boxes hold the same rich exhaust and the fuel trim separates them: above +5 % the ECU enriches the engine
(the box edge λ 0.95 needs at least 5 % more fuel; mirror of the -5 % of T-AUD-979).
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


# Dry-mass-balance rich idle (petrol CH1.85), (co, co2) at nominal λ 0.82, 0.85, 0.90, 0.93.
# hc 80, not 150: the O2_SENSOR_BIASED_LOW hc max stays 100 (R1). Engine λ at hc 80: 0.820, 0.850 (0.8504),
# 0.901, 0.931.
_L082, _L085, _L090, _L093 = (6.81, 10.84), (5.62, 11.61), (3.69, 12.88), (2.55, 13.63)
_SENSORS = ("WIDEBAND", "NARROWBAND")
# λ 0.93 is left out of (a)/(b): its CO2 13.63 is above the RICH_MIXTURE co2 max 13.0 (T-AUD-971 scope).
_RICH_CASES = [(sensor, co, co2) for sensor in _SENSORS for co, co2 in (_L082, _L085, _L090)]
# (c): NARROWBAND for all four; WIDEBAND inside the calibrated box (co 5-8, λ 0.77-0.85) for λ 0.82 only.
_LOW_CASES = [("NARROWBAND", co, co2) for co, co2 in (_L082, _L085, _L090, _L093)] + [("WIDEBAND", *_L082)]
# (c): WIDEBAND outside the calibrated box: λ 0.8504 > 0.85, and CO 3.69 < 5.0.
_WIDEBAND_OUTSIDE = [("WIDEBAND", *_L085), ("WIDEBAND", *_L090)]


def _classify(ontology: dict, sensor: str, co: float, co2: float, fuel_trim: float | None) -> ChemicalSignature:
    reading = GasReading(hc=80, co=co, co2=co2, o2=0.1, nox=50)
    chem, _ = classify(reading, _dna(sensor), EngineStateBucket.STABILIZED_IDLE, ontology, fuel_trim=fuel_trim)
    return chem


@pytest.mark.parametrize(("sensor", "co", "co2"), _RICH_CASES)
def test_a_no_trim_is_rich_mixture(ontology: dict, sensor: str, co: float, co2: float) -> None:
    assert _classify(ontology, sensor, co, co2, None) == ChemicalSignature.RICH_MIXTURE


@pytest.mark.parametrize(("sensor", "co", "co2"), _RICH_CASES)
def test_b_negative_trim_is_rich_mixture(ontology: dict, sensor: str, co: float, co2: float) -> None:
    assert _classify(ontology, sensor, co, co2, -15.0) == ChemicalSignature.RICH_MIXTURE


@pytest.mark.parametrize(("sensor", "co", "co2"), _LOW_CASES)
def test_c_positive_trim_is_o2_sensor_biased_low(ontology: dict, sensor: str, co: float, co2: float) -> None:
    assert _classify(ontology, sensor, co, co2, 15.0) == ChemicalSignature.O2_SENSOR_BIASED_LOW


@pytest.mark.parametrize(("sensor", "co", "co2"), _WIDEBAND_OUTSIDE)
def test_c_wideband_outside_calibrated_box_stays_rich(ontology: dict, sensor: str, co: float, co2: float) -> None:
    assert _classify(ontology, sensor, co, co2, 15.0) == ChemicalSignature.RICH_MIXTURE


def test_c_trim_above_plus_5_is_o2_sensor_biased_low(ontology: dict) -> None:
    assert _classify(ontology, "NARROWBAND", *_L082, 5.01) == ChemicalSignature.O2_SENSOR_BIASED_LOW


def test_c_trim_plus_5_exactly_is_not_o2_sensor_biased_low(ontology: dict) -> None:
    assert _classify(ontology, "NARROWBAND", *_L082, 5.0) == ChemicalSignature.RICH_MIXTURE


# One case per R1 bound edge: (gas, "min"/"max", ruling value), with a point inside the rest of the box.
_LOW_INSIDE = {"hc": 50.0, "co": 4.0, "co2": 12.5, "o2": 0.1, "nox": 50.0, "lambda": 0.9}
_EDGES = [
    ("co", "min", 1.8),
    ("co", "max", 7.6),
    ("co2", "min", 10.3),
    ("co2", "max", 14.1),
    ("lambda", "min", 0.80),
    ("lambda", "max", 0.95),
]


@pytest.mark.parametrize(("gas", "side", "ruling"), _EDGES)
def test_r1_bound_edge(ontology: dict, gas: str, side: str, ruling: float) -> None:
    signature = ontology["faults"]["O2_SENSOR_BIASED_LOW"]["signature"]
    edge = signature[gas][side]
    assert edge == ruling
    assert _signature_matches(signature, {**_LOW_INSIDE, gas: edge})
    beyond = edge + 0.01 if side == "max" else edge - 0.01
    assert not _signature_matches(signature, {**_LOW_INSIDE, gas: beyond})
