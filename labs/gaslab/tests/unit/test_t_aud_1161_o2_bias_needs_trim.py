"""T-AUD-1161: O2 sensor bias states require fuel-trim evidence; missing trim drops both.

GASLab G3: healthy exhaust diluted by about 10 % air (CO2 13.7, O2 2.3) with no fuel trim must not
emit O2_SENSOR_BIASED_HIGH. Mirror rule: O2_SENSOR_BIASED_LOW also requires positive trim evidence.
"""

from __future__ import annotations

import pytest

from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.rule_engine import classify


@pytest.fixture(scope="module")
def ontology() -> dict:
    return load_ontology()


def _narrowband_dna() -> GasLabDnaView:
    """NARROWBAND DNA matching the test_t_aud_979_lean_vs_o2_high fixture."""
    return GasLabDnaView(
        engine_displacement_liters=2.0,
        cylinder_count=4,
        number_of_banks=1,
        euro_emission_category="Euro 4",
        fuel_delivery_type="PORT",
        induction_type="NA",
        upstream_o2_type="NARROWBAND",
        has_catalyst=True,
        egr_equipped=False,
        confidence="HIGH",
    )


_P1_READING = GasReading(hc=30, co=0.05, co2=13.7, o2=2.3, nox=60)
_O2_LOW_PROBE = GasReading(hc=50, co=4.7, co2=12.2, o2=0.15, nox=50)


def test_p1_no_trim_is_not_o2_sensor_biased_high(ontology: dict) -> None:
    """NEW: G3 diluted healthy exhaust without trim must not win as O2_SENSOR_BIASED_HIGH."""
    chem, _ = classify(
        _P1_READING, _narrowband_dna(), EngineStateBucket.STABILIZED_IDLE, ontology, fuel_trim=None
    )
    assert chem != ChemicalSignature.O2_SENSOR_BIASED_HIGH


def test_pin_p1_negative_trim_is_o2_sensor_biased_high(ontology: dict) -> None:
    """PIN: P1 with fuel trim -10.0 % still emits O2_SENSOR_BIASED_HIGH."""
    chem, _ = classify(
        _P1_READING, _narrowband_dna(), EngineStateBucket.STABILIZED_IDLE, ontology, fuel_trim=-10.0
    )
    assert chem == ChemicalSignature.O2_SENSOR_BIASED_HIGH


def test_pin_o2_low_probe_positive_trim_is_o2_sensor_biased_low(ontology: dict) -> None:
    """PIN: o2_low_probe with fuel trim +15.0 % still emits O2_SENSOR_BIASED_LOW."""
    chem, _ = classify(
        _O2_LOW_PROBE, _narrowband_dna(), EngineStateBucket.STABILIZED_IDLE, ontology, fuel_trim=15.0
    )
    assert chem == ChemicalSignature.O2_SENSOR_BIASED_LOW


def test_pin_o2_low_probe_no_trim_is_not_o2_sensor_biased_low(ontology: dict) -> None:
    """PIN: o2_low_probe without fuel trim does not emit O2_SENSOR_BIASED_LOW."""
    chem, _ = classify(
        _O2_LOW_PROBE, _narrowband_dna(), EngineStateBucket.STABILIZED_IDLE, ontology, fuel_trim=None
    )
    assert chem != ChemicalSignature.O2_SENSOR_BIASED_LOW
