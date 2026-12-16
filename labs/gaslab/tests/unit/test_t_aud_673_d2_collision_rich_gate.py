"""T-AUD-804 (T-AUD-673 D2): collision rule split — air leak vs rich misfire vs fall-through.

wiki:
- GASWIKI-04 §4.9: inside CO > tier_max and O2 > 2.0 %, CO + CO2 < ~15 % with HC normal -> EXHAUST_AIR_LEAK.
- GASWIKI-05 FAULT_RICH_MISFIRE: CO > 0.5 % (T-AUD-974, GAS_WIKI §7.6), O2 > 2.0 %, lambda < 1.0 -> RICH_MISFIRE.
- GASWIKI-05 FAULT_EXHAUST_AIR_LEAK: HC normal (<= 100 ppm).
"""

from __future__ import annotations

import pytest

from gaslab.brettschneider import lambda_chem
from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading, SampleValidity
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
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


@pytest.fixture(scope="module")
def ontology() -> dict:
    return load_ontology()


def test_r4a_lean_era1_002_is_not_rich_misfire(ontology: dict) -> None:
    """R4(a): era1_002 lean misfire (lambda 1.112, CO 0.7 %) is not RICH_MISFIRE."""
    reading = GasReading(hc=950, co=0.7, co2=11.0, o2=3.2, nox=35)
    assert lambda_chem(reading) >= 1.0  # wiki: GASWIKI-05 FAULT_RICH_MISFIRE — lambda < 1.0 required
    chem, _ = classify(reading, DNA, EngineStateBucket.STABILIZED_IDLE, ontology)
    assert chem != ChemicalSignature.RICH_MISFIRE


def test_r4b_low_hc_air_leak_emits_exhaust_air_leak_valid(ontology: dict) -> None:
    """R4(b): HC normal (50 <= 100) with CO + CO2 = 11.4 < 15.0 emits (EXHAUST_AIR_LEAK, VALID)."""
    reading = GasReading(hc=50, co=0.4, co2=11.0, o2=4.5, nox=40)
    assert reading.co + reading.co2 < 15.0  # wiki: GASWIKI-04 §4.9 — CO + CO2 < ~15 %
    assert classify(reading, DNA, EngineStateBucket.STABILIZED_IDLE, ontology) == (
        ChemicalSignature.EXHAUST_AIR_LEAK,
        SampleValidity.VALID,
    )


def test_r4c_genuine_rich_misfire_emits_rich_misfire_valid(ontology: dict) -> None:
    """R4(c): high HC (1500), lambda 0.952 < 1.0, CO 3.0 > 1.0 emits (RICH_MISFIRE, VALID)."""
    reading = GasReading(hc=1500, co=3.0, co2=11.0, o2=2.2, nox=30)
    assert lambda_chem(reading) < 1.0  # wiki: GASWIKI-05 FAULT_RICH_MISFIRE — lambda < 1.0
    assert classify(reading, DNA, EngineStateBucket.STABILIZED_IDLE, ontology) == (
        ChemicalSignature.RICH_MISFIRE,
        SampleValidity.VALID,
    )


def test_r4d_lean_high_co_high_hc_falls_through(ontology: dict) -> None:
    """R4(d): HC > 100 and lambda 1.142 >= 1.0 falls through (neither RICH_MISFIRE nor EXHAUST_AIR_LEAK)."""
    reading = GasReading(hc=300, co=2.0, co2=10.0, o2=4.0, nox=80)
    assert lambda_chem(reading) >= 1.0  # wiki: GASWIKI-05 FAULT_RICH_MISFIRE — lambda < 1.0 required
    chem, _ = classify(reading, DNA, EngineStateBucket.STABILIZED_IDLE, ontology)
    assert chem not in (ChemicalSignature.RICH_MISFIRE, ChemicalSignature.EXHAUST_AIR_LEAK)


def test_c1e_low_hc_at_co_plus_co2_exact_15_0_is_not_exhaust_air_leak(ontology: dict) -> None:
    """C1(e): HC <= 100, entry gate, CO + CO2 == 15.0 exactly, lambda >= 1.0 -> not EXHAUST_AIR_LEAK.

    Kills dropping or loosening `co + co2 < 15.0` (GASWIKI-04 §4.9).
    nox=150 and co2=14.5 keep Step 3 EXHAUST_AIR_LEAK from matching on fall-through.
    """
    reading = GasReading(hc=50, co=0.5, co2=14.5, o2=2.2, nox=150)
    assert reading.co + reading.co2 == 15.0  # wiki: GASWIKI-04 §4.9 — strict < 15.0 boundary
    assert lambda_chem(reading) >= 1.0
    chem, _ = classify(reading, DNA, EngineStateBucket.STABILIZED_IDLE, ontology)
    assert chem != ChemicalSignature.EXHAUST_AIR_LEAK


def test_c1f_high_hc_rich_at_co_exact_0_5_is_not_rich_misfire(ontology: dict) -> None:
    """C1(f): HC > 100, entry gate, CO == 0.5 exactly, lambda < 1.0 -> not RICH_MISFIRE.

    Kills dropping or loosening `co > 0.5` (GAS_WIKI §7.6 FAULT_RICH_MISFIRE; T-AUD-974 moved it from 1.0).
    hc=2500 keeps lambda < 1.0 at CO 0.5, so both lambda gates of the rich arm are open.
    nox=150 keeps Step 3 RICH_MISFIRE (nox <= 100) from matching on fall-through.
    """
    reading = GasReading(hc=2500, co=0.5, co2=12.0, o2=2.1, nox=150)
    assert reading.co == 0.5  # wiki: GAS_WIKI §7.6 FAULT_RICH_MISFIRE — strict > 0.5 boundary
    assert lambda_chem(reading) < 1.0
    chem, _ = classify(reading, DNA, EngineStateBucket.STABILIZED_IDLE, ontology)
    assert chem != ChemicalSignature.RICH_MISFIRE


def test_c1g_both_arms_true_prefers_exhaust_air_leak_before_rich_misfire(ontology: dict) -> None:
    """C1(g): HC <= 100, CO + CO2 < 15.0, lambda < 1.0, CO > 1.0 -> (EXHAUST_AIR_LEAK, VALID).

    Kills swapping R2(a) EXHAUST_AIR_LEAK and R2(b) RICH_MISFIRE order.
    co=4.0, nox=150, lambda < 1.0 keep Step 3 EXHAUST_AIR_LEAK from matching by itself.
    """
    reading = GasReading(hc=80, co=4.0, co2=9.8, o2=2.1, nox=150)
    assert reading.co + reading.co2 < 15.0  # wiki: GASWIKI-04 §4.9 — CO + CO2 < 15.0
    assert lambda_chem(reading) < 1.0  # wiki: GASWIKI-05 FAULT_RICH_MISFIRE — lambda < 1.0
    assert reading.co > 1.0  # wiki: GASWIKI-05 FAULT_RICH_MISFIRE — CO > 1.0 %
    assert classify(reading, DNA, EngineStateBucket.STABILIZED_IDLE, ontology) == (
        ChemicalSignature.EXHAUST_AIR_LEAK,
        SampleValidity.VALID,
    )
