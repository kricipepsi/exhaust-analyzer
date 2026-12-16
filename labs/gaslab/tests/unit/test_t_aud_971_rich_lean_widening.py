"""T-AUD-971: RICH_MIXTURE and LEAN_MIXTURE move to their T-AUD-968 wiki bounds.

R1: RICH_MIXTURE hc max 300 -> 500 (GASWIKI-05 FAULT_RICH_MIXTURE [T-AUD-968: 963-Q08], "350–500 ppm at CO 3–5 %
(no misfire)"), co2 max 13.0 -> 14.6 (dry mass balance at the box's own λ max 0.97); LEAN_MIXTURE co max 0.1 -> 0.5
(GASWIKI-05 FAULT_LEAN_MIXTURE [T-AUD-968: 963-Q06], "CO ≤ 0.5 %", closed-loop compensated leaks).
R2: in the hc 300-500 overlap with the fuel-pressure faults RICH_MIXTURE wins (the tailpipe cannot name the part).
R4: an undiluted lean reading above the EXHAUST_AIR_LEAK co2 max is LEAN_MIXTURE, not the collision-rule leak;
correction 1: only in the LEAN_MIXTURE operating state, so a leak reading at another idle state stays a leak.
"""

from __future__ import annotations

import pytest

from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.rule_engine import _matching_fault_candidates, _signature_matches, classify


@pytest.fixture(scope="module")
def ontology() -> dict:
    return load_ontology()


def _dna(upstream_o2_type: str, fuel_delivery_type: str = "PORT") -> GasLabDnaView:
    """The ``_dna()`` of ``test_t_aud_975_rich_vs_o2_low`` with the fuel delivery as a parameter too."""
    return GasLabDnaView(
        engine_displacement_liters=2.0,
        cylinder_count=4,
        number_of_banks=1,
        euro_emission_category="Euro 4",
        fuel_delivery_type=fuel_delivery_type,
        induction_type="NA",
        upstream_o2_type=upstream_o2_type,
        has_catalyst=True,
        egr_equipped=False,
        confidence="HIGH",
    )


_SENSORS = ("WIDEBAND", "NARROWBAND")
_FUELS = ("NON_GDI", "GDI")
_IDLE = EngineStateBucket.STABILIZED_IDLE

# (a) Dry-mass-balance rich idle (petrol CH1.85), (co, co2) at nominal λ 0.93, 0.95, 0.96: CO2 above the old 13.0.
_RICH_A = [(sensor, co, co2) for sensor in _SENSORS for co, co2 in ((2.55, 13.63), (1.81, 14.13), (1.44, 14.37))]
# (b) no-misfire rich HC 450 at CO 4.45 (λ 0.869, outside the fuel-pressure boxes' λ max 0.85).
_RICH_B = GasReading(hc=450, co=4.45, co2=12.37, o2=0.1, nox=20)
# (b2) R2: the same HC inside the VACUUM_REGULATOR_DIAPHRAGM_RUPTURE / GDI_HPFP_INTERNAL_SEAL_LEAK box (λ 0.835).
_RICH_B2 = GasReading(hc=450, co=5.0, co2=10.0, o2=0.1, nox=20)
_FUEL_CASES = [(sensor, fuel) for sensor in _SENSORS for fuel in _FUELS]
# (c) undiluted lean idle (CO + CO2 above the 12.0 dilution edge, CO2 above the leak box's 13.0), CO 0.3 and 0.45.
_LEAN_C = [
    (sensor, co, co2, o2)
    for sensor in _SENSORS
    for co in (0.3, 0.45)
    for co2, o2 in ((13.4, 2.6), (13.2, 2.9))
]
# (e) correction 1: the (c) co 0.45 / co2 13.2 reading outside the LEAN_MIXTURE operating state.
_LEAK_E = GasReading(hc=100, co=0.45, co2=13.2, o2=2.9, nox=50)
_OTHER_IDLE = (EngineStateBucket.REGULATORY_HIGH_IDLE, EngineStateBucket.STRESS_IDLE)
# (f) correction 2: CO + CO2 + O2 above sum_valid_max 17.5 (17.91, 17.95) is air-diluted, so the leak keeps it.
_LEAK_F = [
    (sensor, reading)
    for sensor in _SENSORS
    for reading in (
        GasReading(hc=60, co=0.31, co2=13.1, o2=4.5, nox=50),
        GasReading(hc=100, co=0.45, co2=13.2, o2=4.3, nox=50),
    )
]


@pytest.mark.parametrize(("sensor", "co", "co2"), _RICH_A)
def test_a_rich_co2_above_13_is_rich_mixture(ontology: dict, sensor: str, co: float, co2: float) -> None:
    reading = GasReading(hc=150, co=co, co2=co2, o2=0.1, nox=50)
    chem, _ = classify(reading, _dna(sensor), _IDLE, ontology)
    assert chem == ChemicalSignature.RICH_MIXTURE


@pytest.mark.parametrize(("sensor", "fuel"), _FUEL_CASES)
def test_b_rich_hc_450_is_rich_mixture(ontology: dict, sensor: str, fuel: str) -> None:
    chem, _ = classify(_RICH_B, _dna(sensor, fuel), _IDLE, ontology)
    assert chem == ChemicalSignature.RICH_MIXTURE


@pytest.mark.parametrize(("sensor", "fuel"), _FUEL_CASES)
def test_b2_rich_wins_fuel_pressure_overlap(ontology: dict, sensor: str, fuel: str) -> None:
    dna = _dna(sensor, fuel)
    candidates = _matching_fault_candidates(_RICH_B2, _IDLE, ontology, dna)
    assert ChemicalSignature.VACUUM_REGULATOR_DIAPHRAGM_RUPTURE.value in candidates
    assert ChemicalSignature.GDI_HPFP_INTERNAL_SEAL_LEAK.value in candidates
    chem, _ = classify(_RICH_B2, dna, _IDLE, ontology)
    assert chem == ChemicalSignature.RICH_MIXTURE


@pytest.mark.parametrize(("sensor", "co", "co2", "o2"), _LEAN_C)
def test_c_undiluted_lean_is_lean_mixture(ontology: dict, sensor: str, co: float, co2: float, o2: float) -> None:
    reading = GasReading(hc=100, co=co, co2=co2, o2=o2, nox=50)
    chem, _ = classify(reading, _dna(sensor), _IDLE, ontology)
    assert chem == ChemicalSignature.LEAN_MIXTURE


@pytest.mark.parametrize("sensor", _SENSORS)
@pytest.mark.parametrize("engine_state", _OTHER_IDLE)
def test_e_other_idle_state_stays_exhaust_air_leak(
    ontology: dict, sensor: str, engine_state: EngineStateBucket,
) -> None:
    chem, _ = classify(_LEAK_E, _dna(sensor), engine_state, ontology)
    assert chem == ChemicalSignature.EXHAUST_AIR_LEAK


@pytest.mark.parametrize(("sensor", "reading"), _LEAK_F)
def test_f_triangle_sum_above_valid_max_stays_exhaust_air_leak(
    ontology: dict, sensor: str, reading: GasReading,
) -> None:
    chem, _ = classify(reading, _dna(sensor), _IDLE, ontology)
    assert chem == ChemicalSignature.EXHAUST_AIR_LEAK


# (d) One case per R1 bound edge: (fault, gas, ruling max), with a point inside the rest of the box.
_INSIDE = {
    "RICH_MIXTURE": {"hc": 150.0, "co": 2.0, "co2": 12.0, "o2": 0.1, "nox": 50.0, "lambda": 0.9},
    "LEAN_MIXTURE": {"hc": 100.0, "co": 0.3, "co2": 12.0, "o2": 4.0, "nox": 50.0, "lambda": 1.2},
}
_EDGES = [
    ("RICH_MIXTURE", "hc", 500),
    ("RICH_MIXTURE", "co2", 14.6),
    ("LEAN_MIXTURE", "co", 0.5),
]


@pytest.mark.parametrize(("fault", "gas", "ruling"), _EDGES)
def test_d_r1_bound_edge(ontology: dict, fault: str, gas: str, ruling: float) -> None:
    signature = ontology["faults"][fault]["signature"]
    edge = signature[gas]["max"]
    assert edge == ruling
    assert _signature_matches(signature, {**_INSIDE[fault], gas: edge})
    assert not _signature_matches(signature, {**_INSIDE[fault], gas: edge + 0.01})
