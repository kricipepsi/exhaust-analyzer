"""T-AUD-1062: the EVAP_CANISTER_SATURATED box reaches valid rich idle readings.

The triangle gate needs CO + CO2 + O2 >= 14.0, so with CO <= 3.0 and O2 <= 0.5 a valid reading has CO2 >= 10.5;
the old CO2 max 13.0 cut most valid loaded-canister readings (wiki 06b:91: CO 0.1-2.0 %, HC 100-350 ppm).
The new max is the dry stoichiometric ceiling for petrol (about 15 %).
"""
from __future__ import annotations

import pytest

from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.rule_engine import classify

HIGH = GasReading(hc=80, co=0.3, co2=14.8, o2=0.3, nox=50)  # normalised 2500 RPM reading


def _dna(strategy: str) -> GasLabDnaView:
    return GasLabDnaView(
        engine_displacement_liters=2.0, cylinder_count=4, number_of_banks=1, euro_emission_category="Euro 3",
        fuel_delivery_type="PORT", induction_type="naturally_aspirated", upstream_o2_type="NARROWBAND",
        has_catalyst=True, egr_equipped=False, confidence="HIGH", air_metering_strategy=strategy,
    )


@pytest.mark.parametrize("strategy", ["MAF_ONLY", "MAP_ONLY_SPEED_DENSITY"])
@pytest.mark.parametrize(("hc", "co", "co2", "o2"), [(200, 1.0, 14.0, 0.2), (150, 0.6, 14.4, 0.3)])
def test_valid_mild_rich_reading_reaches_evap_box(strategy: str, hc: int, co: float, co2: float, o2: float) -> None:
    """Decisive: a valid mild-rich idle reading (CO2 above 13.0, normal 2500) was UNCLASSIFIED; now the EVAP box holds it."""
    reading = GasReading(hc=hc, co=co, co2=co2, o2=o2, nox=10)
    result = classify(
        reading, _dna(strategy), EngineStateBucket.STABILIZED_IDLE, load_ontology(), reading_high=HIGH
    )[0]
    assert result == ChemicalSignature.EVAP_CANISTER_SATURATED


def test_rich_mixture_still_outranks_the_catch_all() -> None:
    """Guard: a reading inside RICH_MIXTURE keeps RICH_MIXTURE (EVAP is a catch-all and ranks last)."""
    reading = GasReading(hc=250, co=1.5, co2=13.5, o2=0.2, nox=10)
    result = classify(
        reading, _dna("MAF_ONLY"), EngineStateBucket.STABILIZED_IDLE, load_ontology(), reading_high=HIGH, fuel_trim=-20.0
    )[0]
    assert result == ChemicalSignature.RICH_MIXTURE


def test_evap_co2_max_pin() -> None:
    """PIN: the EVAP box CO2 max is the dry stoichiometric ceiling."""
    assert load_ontology()["faults"]["EVAP_CANISTER_SATURATED"]["signature"]["co2"]["max"] == 15.0
