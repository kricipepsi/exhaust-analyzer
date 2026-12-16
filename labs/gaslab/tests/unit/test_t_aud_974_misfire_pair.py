"""T-AUD-974: IGNITION_MISFIRE / RICH_MISFIRE widened to the T-AUD-968 wiki bounds; one winner in the overlap.

wiki:
- GAS_WIKI §7.4 (05_fault_atlas_part_a.md:55, 963-Q09): ignition misfire CO 0-2.6 %, CO2 below the 14.5-15.5 % baseline.
- GAS_WIKI §7.6 (05_fault_atlas_part_a.md:65, 963-Q10): rich misfire HC > 1000 ppm, CO > 0.5 %, an NDIR analyser can
  read lambda 0.89-1.19.
Rulings (task T-AUD-974): R2 the rich arm opens to lambda < 1.19 only with HC > 1000; R3 masking keeps
IGNITION_MISFIRE only up to the IGNITION_MISFIRE co max; correction 1 S2: bound matching drops RICH_MISFIRE at
lambda >= 1.0 with HC <= 1000.
"""

from __future__ import annotations

import pytest

from gaslab.brettschneider import lambda_chem
from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading, SampleValidity
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.ranking import rank_candidates
from gaslab.rule_engine import _signature_matches, classify

_IDLE = EngineStateBucket.STABILIZED_IDLE

DNA = GasLabDnaView(  # the DNA of test_t_aud_673_d2_collision_rich_gate.py
    engine_displacement_liters=1.6,
    cylinder_count=4,
    number_of_banks=1,
    euro_emission_category="EURO_4",
    fuel_delivery_type="PORT_INJECTION",
    induction_type="NATURALLY_ASPIRATED",
    upstream_o2_type="NARROWBAND",
    has_catalyst=True,
    egr_equipped=False,
)
DNA_WIDEBAND = DNA.model_copy(update={"upstream_o2_type": "WIDEBAND"})
_SENSORS = pytest.mark.parametrize("dna", [DNA, DNA_WIDEBAND], ids=["narrowband", "wideband"])


@pytest.fixture(scope="module")
def ontology() -> dict:
    return load_ontology()


@_SENSORS
def test_a_one_cylinder_ignition_misfire_is_ignition_misfire(ontology: dict, dna: GasLabDnaView) -> None:
    """(a) One cylinder of 4, closed loop chasing (CO 1.5 % <= 2.6 %): masking keeps IGNITION_MISFIRE (R3)."""
    reading = GasReading(hc=1500, co=1.5, co2=12.0, o2=4.5, nox=30)
    chem, _ = classify(reading, dna, _IDLE, ontology)
    assert chem == ChemicalSignature.IGNITION_MISFIRE


@_SENSORS
def test_b_global_rich_misfire_above_ignition_co_max_is_rich_misfire(ontology: dict, dna: GasLabDnaView) -> None:
    """(b) Global rich misfire (CO 4.0 % > 2.6 %, lambda 0.939): masking yields to the collision rule (R3)."""
    reading = GasReading(hc=2500, co=4.0, co2=9.0, o2=3.5, nox=30)
    assert reading.co > ontology["faults"]["IGNITION_MISFIRE"]["signature"]["co"]["max"]
    chem, _ = classify(reading, dna, _IDLE, ontology)
    assert chem == ChemicalSignature.RICH_MISFIRE


@_SENSORS
def test_c_ndir_under_read_rich_misfire_is_rich_misfire(ontology: dict, dna: GasLabDnaView) -> None:
    """(c) NDIR under-read (lambda 1.008 < 1.19, HC 1500 > 1000), masking off (O2 < 3, NOx > 50) -> RICH_MISFIRE (R2)."""
    reading = GasReading(hc=1500, co=1.2, co2=12.5, o2=2.2, nox=60)
    assert 1.0 <= lambda_chem(reading) < 1.19  # wiki: GAS_WIKI §7.6 — NDIR λ 0.89–1.19
    chem, _ = classify(reading, dna, _IDLE, ontology)
    assert chem == ChemicalSignature.RICH_MISFIRE


@_SENSORS
def test_d_modest_hc_at_lambda_above_one_is_not_rich_misfire(ontology: dict, dna: GasLabDnaView) -> None:
    """(d) As (c) with HC 600 (lambda 1.047): a lean reading, not a hidden rich one (R2 HC gate)."""
    reading = GasReading(hc=600, co=1.2, co2=12.5, o2=2.2, nox=60)
    assert 1.0 <= lambda_chem(reading) < 1.19
    chem, _ = classify(reading, dna, _IDLE, ontology)
    assert chem != ChemicalSignature.RICH_MISFIRE


@pytest.mark.parametrize(
    ("fault", "gas", "side", "edge"),
    [
        ("IGNITION_MISFIRE", "co", "max", 2.6),  # wiki: GAS_WIKI §7.4 — CO 0–2.6 %
        ("IGNITION_MISFIRE", "co2", "max", 14.0),  # wiki: GAS_WIKI §7.4 — below the 14.5–15.5 % baseline
        ("RICH_MISFIRE", "co", "min", 0.5),  # wiki: GAS_WIKI §7.6 — CO > 0.5 %
        ("RICH_MISFIRE", "lambda", "max", 1.19),  # wiki: GAS_WIKI §7.6 — NDIR λ 0.89–1.19
    ],
)
def test_e_r1_bound_edges(ontology: dict, fault: str, gas: str, side: str, edge: float) -> None:
    """(e) Each R1 bound sits at its wiki value: the box holds the edge and not a value 0.01 past it."""
    signature = ontology["faults"][fault]["signature"]
    assert signature[gas][side] == edge
    inside = {key: (bounds["min"] + bounds["max"]) / 2 for key, bounds in signature.items()}
    inside[gas] = edge
    assert _signature_matches(signature, inside)
    outside = dict(inside)
    outside[gas] = edge + 0.01 if side == "max" else edge - 0.01
    assert not _signature_matches(signature, outside)


@_SENSORS
def test_f_low_hc_high_co_at_lambda_above_one_is_not_rich_misfire(ontology: dict, dna: GasLabDnaView) -> None:
    """(f) HC 300 <= 1000, CO 6.0 % (above the INCOMPLETE_COMBUSTION box), lambda 1.005: bound matching drops
    RICH_MISFIRE in classify() and in rank_candidates() alike (correction 1 S2)."""
    reading = GasReading(hc=300, co=6.0, co2=6.0, o2=4.5, nox=30)
    assert 1.0 <= lambda_chem(reading) < 1.19
    chem, validity = classify(reading, dna, _IDLE, ontology)
    assert validity == SampleValidity.VALID
    assert chem != ChemicalSignature.RICH_MISFIRE
    ranked = rank_candidates(reading, dna, _IDLE, ontology)
    assert ChemicalSignature.RICH_MISFIRE not in [candidate.signature for candidate in ranked]
