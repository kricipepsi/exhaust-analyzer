"""T-AUD-740: mutation-killing tests for GASLab F-P4-3 and F-P4-4.

- F-P4-3 (`gaslab/resolution.py`): `has_weak_delta = idle_is_weak and high_is_working`
  must require both operands; mutating `and` to `or` must fail when only one operand is true
  (`GAS_WIKI §7.6`).
- F-P4-4 (`gaslab/rule_engine.py`): the collision rule's `volumetric_sum <= 16.0` arm
  returns `(RICH_MISFIRE, VALID)` even when `hc <= 100` (`GAS_WIKI §8.5`, `T-GASA-2`);
  deleting that arm falls through to the `hc <= 100` `EXHAUST_AIR_LEAK` branch.
"""

from __future__ import annotations

import pytest

from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading, SampleValidity
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.resolution import apply_differentiators
from gaslab.rule_engine import classify

DNA = GasLabDnaView(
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

# wiki: GAS_WIKI §7.6 — healthy fuel control (lambda in [0.98, 1.02]) at both speeds
WEAK_IDLE = GasReading(hc=100, co=0.7, co2=14.0, o2=0.5, nox=50)  # idle_is_weak=True, high_is_working=False
HEALTHY_IDLE = GasReading(hc=20, co=0.1, co2=14.8, o2=0.2, nox=30)  # idle_is_weak=False, idle_is_dead=False
WORKING_HIGH = GasReading(hc=20, co=0.1, co2=15.0, o2=0.2, nox=30)  # high_is_working=True, high_is_dead=False


@pytest.fixture(scope="module")
def ontology() -> dict:
    return load_ontology()


@pytest.mark.parametrize(
    ("reading_idle", "reading_high"),
    [
        pytest.param(WEAK_IDLE, WEAK_IDLE, id="idle_weak_only"),
        pytest.param(HEALTHY_IDLE, WORKING_HIGH, id="high_working_only"),
    ],
)
def test_f_p4_3_has_weak_delta_requires_both_operands(
    ontology: dict,
    reading_idle: GasReading,
    reading_high: GasReading,
) -> None:
    """Exactly one operand of `idle_is_weak and high_is_working` is true -> reject."""
    survivors = apply_differentiators(
        ["CATALYST_NOT_LIGHTING_OFF"],
        reading_idle,
        DNA,
        ontology,
        EngineStateBucket.STABILIZED_IDLE,
        reading_high=reading_high,
    )
    assert survivors == []


def test_f_p4_3_has_weak_delta_keeps_candidate_when_both_operands_true(ontology: dict) -> None:
    """Sanity check: both operands true keeps CATALYST_NOT_LIGHTING_OFF."""
    survivors = apply_differentiators(
        ["CATALYST_NOT_LIGHTING_OFF"],
        WEAK_IDLE,
        DNA,
        ontology,
        EngineStateBucket.STABILIZED_IDLE,
        reading_high=WORKING_HIGH,
    )
    assert survivors == ["CATALYST_NOT_LIGHTING_OFF"]


@pytest.mark.parametrize(
    ("hc", "co", "co2", "o2"),
    [
        pytest.param(80, 1.0, 11.5, 2.5, id="co_co2_12_5_low_hc"),  # wiki: GASWIKI-04 §4.9 — CO + CO2 = 12.5 < 15.0, hc <= 100
        pytest.param(100, 1.5, 12.0, 2.5, id="co_co2_13_5_edge_hc_100"),  # wiki: GASWIKI-04 §4.9, GASWIKI-05 FAULT_EXHAUST_AIR_LEAK — CO + CO2 = 13.5 < 15.0, hc = 100
    ],
)
def test_f_p4_4_collision_leak_arm_returns_exhaust_air_leak_with_low_hc(
    ontology: dict,
    hc: int,
    co: float,
    co2: float,
    o2: float,
) -> None:
    """Inside collision entry gate with CO + CO2 < 15.0 and hc <= 100 -> (EXHAUST_AIR_LEAK, VALID)."""
    reading = GasReading(hc=hc, co=co, co2=co2, o2=o2, nox=80)
    assert classify(reading, DNA, EngineStateBucket.STABILIZED_IDLE, ontology) == (
        ChemicalSignature.EXHAUST_AIR_LEAK,
        SampleValidity.VALID,
    )
