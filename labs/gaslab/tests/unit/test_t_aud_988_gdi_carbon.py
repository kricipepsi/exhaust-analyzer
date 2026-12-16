"""T-AUD-988: GDI_INTAKE_VALVE_CARBON on its T-AUD-968 bounds; the deposit-misfire band needs 2500 RPM evidence.

R1 moves the box to GASWIKI-06A FAULT_GDI_INTAKE_VALVE_CARBON (RULING_963 Q11): o2 max 4.5, lambda 0.98-1.25.
R2 (correction 2): the closed-loop band (lambda <= 1.03, o2 <= 1.5) drops the candidate, with or without a high-idle
reading (MW-009). The deposit-misfire band keeps it only when a VALID high-idle reading "clears" (lambda inside the
NORMAL_OPERATION band, HC and O2 below the idle values). Plan: progress note T-AUD-988; correction 1 (S1 hc 310, N1 an
INVALID high-idle reading is no evidence); correction 2 (closed-loop band excluded).
"""

from __future__ import annotations

import pytest

from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.ranking import rank_candidates
from gaslab.rule_engine import _signature_matches, classify

_GDI_CARBON = ChemicalSignature.GDI_INTAKE_VALVE_CARBON
_IDLE = EngineStateBucket.STABILIZED_IDLE

# (a) closed-loop band: lambda 1.0274 (the pinned o2 1.0 gives 1.0323 > 1.03; plan: o2 -> 0.9)
_CLOSED_LOOP = GasReading(hc=200, co=0.3, co2=14.0, o2=0.9, nox=300)
# (b) deposit misfire: lambda 1.1337 (plan S1: hc 300 -> 310, above the LEAN_MIXTURE hc max 300)
_MISFIRE = GasReading(hc=310, co=0.3, co2=13.0, o2=3.0, nox=300)
# clearing 2500 RPM reading: lambda 1.0071, HC and O2 below the idle values
_CLEARING_HIGH = GasReading(hc=60, co=0.2, co2=14.8, o2=0.3, nox=400)
# (g) an all-zero high-idle reading is INVALID, not clearing evidence (correction 1 N1)
_ZERO_HIGH = GasReading(hc=0, co=0.0, co2=0.0, o2=0.0, nox=0)


@pytest.fixture(scope="module")
def ontology() -> dict:
    return load_ontology()


def _dna(fuel_delivery_type: str) -> GasLabDnaView:
    """The ``_dna()`` of ``test_t_aud_979_lean_vs_o2_high`` with the fuel delivery type as a parameter."""
    return GasLabDnaView(
        engine_displacement_liters=2.0,
        cylinder_count=4,
        number_of_banks=1,
        euro_emission_category="Euro 4",
        fuel_delivery_type=fuel_delivery_type,
        induction_type="NA",
        upstream_o2_type="WIDEBAND",
        has_catalyst=True,
        egr_equipped=False,
        confidence="HIGH",
    )


def _classify(ontology: dict, fuel: str, reading: GasReading, reading_high: GasReading | None) -> ChemicalSignature:
    chem, _ = classify(reading, _dna(fuel), _IDLE, ontology, reading_high=reading_high)
    return chem


@pytest.mark.parametrize("reading_high", [None, _CLEARING_HIGH], ids=["no_high", "clearing_high"])
def test_a_closed_loop_band_is_not_gdi_carbon(ontology: dict, reading_high: GasReading | None) -> None:
    """Correction 2: idle gas in the closed-loop band is not specific, even with a clearing high idle."""
    assert _classify(ontology, "GDI", _CLOSED_LOOP, reading_high) != _GDI_CARBON


@pytest.mark.parametrize(("fuel", "is_gdi_carbon"), [("GDI", True), ("PORT_INJECTION", False)])
def test_b_misfire_band_with_clearing_high_idle(ontology: dict, fuel: str, is_gdi_carbon: bool) -> None:
    assert (_classify(ontology, fuel, _MISFIRE, _CLEARING_HIGH) == _GDI_CARBON) is is_gdi_carbon


def test_c_misfire_band_without_high_idle_is_not_gdi_carbon(ontology: dict) -> None:
    assert _classify(ontology, "GDI", _MISFIRE, None) != _GDI_CARBON


def test_d_misfire_band_with_non_clearing_high_idle_is_not_gdi_carbon(ontology: dict) -> None:
    assert _classify(ontology, "GDI", _MISFIRE, _MISFIRE) != _GDI_CARBON


def test_d2_high_idle_hc_not_below_idle_is_not_gdi_carbon(ontology: dict) -> None:
    """T-AUD-988 result review: lambda clears but HC rises idle -> high, so the HC part of the clearing test decides."""
    rising_hc_high = GasReading(hc=400, co=0.2, co2=14.8, o2=0.3, nox=400)
    assert _classify(ontology, "GDI", _MISFIRE, rising_hc_high) != _GDI_CARBON


def test_g_invalid_high_idle_is_not_clearing_evidence(ontology: dict) -> None:
    assert _classify(ontology, "GDI", _MISFIRE, _ZERO_HIGH) != _GDI_CARBON


_INSIDE = {"hc": 200.0, "co": 0.3, "co2": 13.0, "o2": 1.0, "nox": 300.0, "lambda": 1.0}


@pytest.mark.parametrize(
    ("gas", "side", "expected", "step"),
    [("o2", "max", 4.5, 0.01), ("lambda", "min", 0.98, -0.01), ("lambda", "max", 1.25, 0.01)],
)
def test_e_r1_bound_edges(ontology: dict, gas: str, side: str, expected: float, step: float) -> None:
    """Each changed R1 edge, read from the loaded ontology: inside at the edge, outside just past it."""
    signature = ontology["faults"]["GDI_INTAKE_VALVE_CARBON"]["signature"]
    edge = signature[gas][side]
    assert edge == expected
    assert _signature_matches(signature, {**_INSIDE, gas: edge})
    assert not _signature_matches(signature, {**_INSIDE, gas: edge + step})


_PARITY_CASES = [
    ("a", _CLOSED_LOOP, None),
    ("b", _MISFIRE, _CLEARING_HIGH),
    ("c", _MISFIRE, None),
    ("d", _MISFIRE, _MISFIRE),
]


@pytest.mark.parametrize("fuel", ["GDI", "PORT_INJECTION"])
@pytest.mark.parametrize(("case", "reading", "reading_high"), _PARITY_CASES, ids=[c[0] for c in _PARITY_CASES])
def test_f_rank_candidates_agrees_with_classify(
    ontology: dict, fuel: str, case: str, reading: GasReading, reading_high: GasReading | None
) -> None:
    ranked = rank_candidates(reading, _dna(fuel), _IDLE, ontology, reading_high=reading_high)
    assert ranked[0].signature == _classify(ontology, fuel, reading, reading_high), case
