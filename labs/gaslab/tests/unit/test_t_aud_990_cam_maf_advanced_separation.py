"""T-AUD-990: CAM_TIMING_RETARDED_MAF vs CAM_TIMING_ADVANCED where their idle boxes overlap.

Cowork ruling 2026-12-16: the idle boxes overlap after T-AUD-970 (lambda 1.05-1.08, CO2 13-14, O2 2.0-2.5,
HC 300-600, CO 0.2-0.5, NOx 10-15). The separation is the idle->2500 RPM behaviour (wiki: GASWIKI-06B
§FAULT_CAM_TIMING_RETARDED_MAF discriminator, TEST_RPM_SEPARATION_MATRIX): a retarded cam on a MAF engine persists
lean at 2500 RPM, an advanced cam lets HC and CO fall while NOx rises. That logic already exists in
rule_engine.py (cam-timing rule) and resolution.py (timing family); these tests pin it on an overlap reading.
Idle only, the pair is decided by rank (CAM_TIMING_ADVANCED); rank belongs to T-AUD-987. Fuel trim is not used:
the wiki trim case is a V engine with one bank jumped, which one trim value cannot show.
"""

from __future__ import annotations

import pytest

from gaslab.brettschneider import lambda_chem
from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.ranking import rank_candidates
from gaslab.rule_engine import classify

_DNA = GasLabDnaView(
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
# Inside both idle boxes (lambda 1.0711).
_IDLE = GasReading(hc=400, co=0.3, co2=14.0, o2=2.0, nox=12)
_HIGH = {
    # Persists lean at 2500 (lambda 1.0555, NOx 250): only the RETARDED_MAF 2500 box.
    "maf": GasReading(hc=300, co=0.2, co2=14.0, o2=1.5, nox=250),
    # HC and CO fall, NOx rises (lambda 1.0339, NOx 700): only the ADVANCED 2500 box.
    "adv": GasReading(hc=150, co=0.15, co2=14.8, o2=0.9, nox=700),
    # Inside both 2500 boxes (lambda 1.0347, NOx 400); HC and CO fall and NOx rises, so ADVANCED.
    "both": GasReading(hc=200, co=0.2, co2=14.5, o2=1.0, nox=400),
}
_MAF = ChemicalSignature.CAM_TIMING_RETARDED_MAF
_ADV = ChemicalSignature.CAM_TIMING_ADVANCED
_EXPECTED = {None: _ADV, "maf": _MAF, "adv": _ADV, "both": _ADV}  # rank_candidates order
# T-AUD-1058: classify emits the direction-neutral state on the idle-only reading; the rank order is unchanged.
_EXPECTED_CLASSIFY = _EXPECTED | {None: ChemicalSignature.CAM_TIMING_DIRECTION_UNKNOWN}


@pytest.fixture(scope="module")
def ontology() -> dict:
    return load_ontology()


def _in_box(signature: dict, reading: GasReading) -> bool:
    values = {"hc": reading.hc, "co": reading.co, "co2": reading.co2, "o2": reading.o2, "nox": reading.nox,
              "lambda": lambda_chem(reading)}
    return all(signature[k]["min"] <= values[k] <= signature[k]["max"] for k in values)


def test_idle_reading_is_inside_both_boxes(ontology: dict) -> None:
    faults = ontology["faults"]
    assert _in_box(faults["CAM_TIMING_RETARDED_MAF"]["signature"], _IDLE)
    assert _in_box(faults["CAM_TIMING_ADVANCED"]["signature"], _IDLE)


@pytest.mark.parametrize("high", [None, "maf", "adv", "both"])
def test_high_idle_behaviour_separates_the_pair(ontology: dict, high: str | None) -> None:
    reading_high = _HIGH[high] if high else None
    chem, _ = classify(_IDLE, _DNA, EngineStateBucket.STABILIZED_IDLE, ontology, reading_high=reading_high)
    assert chem == _EXPECTED_CLASSIFY[high]
    ranked = rank_candidates(_IDLE, _DNA, EngineStateBucket.STABILIZED_IDLE, ontology, reading_high=reading_high)
    assert ranked[0].signature == _EXPECTED[high]
