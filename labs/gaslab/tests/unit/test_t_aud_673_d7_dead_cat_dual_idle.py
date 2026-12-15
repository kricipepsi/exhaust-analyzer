"""T-AUD-809 (T-AUD-673 D7): Rule 7.6 routes a catalyst dead at both speeds to CATALYST_OVERWHELMED.

The GASWIKI-07 §7.6 dead bands need CO2 < 13.5 %, but the catalyst boxes need CO2 >= 13.5 %,
so no catalyst candidate reaches the Rule 7.6 survivor loop for a dead catalyst. When the
reading is dead at both speeds and no catalyst state survived, CATALYST_OVERWHELMED is appended.
"""

from __future__ import annotations

from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.rule_engine import classify


def _d7_dna() -> GasLabDnaView:
    """Return the GasLabDnaView used by audit/logic_20261213/probes/T-AUD-673/D7.py."""
    return GasLabDnaView(
        engine_displacement_liters=2.0,
        cylinder_count=4,
        number_of_banks=1,
        euro_emission_category="EURO_4",
        fuel_delivery_type="PORT_INJECTION",
        induction_type="NATURALLY_ASPIRATED",
        upstream_o2_type="NARROWBAND",
        has_catalyst=True,
        egr_equipped=False,
        confidence="HIGH",
    )


def _dead_reading() -> GasReading:
    """Return the D7 dead-catalyst reading: CO2 < 13.5, HC > 100, CO > 0.5, O2 > 0.5, lambda in [0.98, 1.02]."""
    return GasReading(hc=150, co=0.7, co2=12.8, o2=0.8, nox=60)


def _classify(reading: GasReading, reading_high: GasReading) -> ChemicalSignature:
    chem, _ = classify(reading, _d7_dna(), EngineStateBucket.STABILIZED_IDLE, load_ontology(), reading_high=reading_high)
    return chem


def test_d7_dead_at_both_speeds_resolves_overwhelmed() -> None:
    """R2(a): the probe's dual reading, dead at idle and at 2500 RPM, resolves to CATALYST_OVERWHELMED."""
    assert _classify(_dead_reading(), _dead_reading()) == ChemicalSignature.CATALYST_OVERWHELMED


def test_d7_dead_at_idle_only_is_not_overwhelmed() -> None:
    """R2(b): dead at idle but working at 2500 RPM (CO2 14.5-16.0, O2 < 0.5, CO < 0.2, HC < 35) is not OVERWHELMED."""
    working_high = GasReading(hc=20, co=0.1, co2=15.2, o2=0.2, nox=60)

    assert _classify(_dead_reading(), working_high) != ChemicalSignature.CATALYST_OVERWHELMED
