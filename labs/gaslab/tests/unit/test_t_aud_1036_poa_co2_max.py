"""T-AUD-1036: POA_SIGNATURE co2 max raised from 14.5 to 16.0 %.

Oil burning leaves combustion intact, so warm-idle CO2 stays in 14.0-16.0 %
(answer 29, 1036-Q01). With co2 max 16.0, idle CO2 14.8 % and 16.0 % reach
POA_SIGNATURE while 16.2 % stays excluded.
"""

from __future__ import annotations

from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.rule_engine import classify

_DNA = GasLabDnaView(
    engine_displacement_liters=2.0,
    cylinder_count=4,
    number_of_banks=1,
    euro_emission_category="Euro 4",
    fuel_delivery_type="PORT",
    induction_type="forced",
    upstream_o2_type="WIDEBAND",
    has_catalyst=True,
    egr_equipped=False,
    confidence="HIGH",
)

_HIGH = GasReading(hc=130, co=0.07, co2=14.5, o2=0.15, nox=50)


def _classify_idle(co2: float, o2: float) -> ChemicalSignature:
    reading = GasReading(hc=720, co=0.07, co2=co2, o2=o2, nox=50)
    return classify(
        reading,
        _DNA,
        EngineStateBucket.STABILIZED_IDLE,
        load_ontology(),
        reading_high=_HIGH,
    )[0]


def test_a_decisive_co2_14_8_routes_to_poa_signature() -> None:
    """R2(a): wiki 06a turbo-seal idle CO2 14.8 %, O2 0.65 % reaches POA_SIGNATURE."""
    assert _classify_idle(co2=14.8, o2=0.65) == ChemicalSignature.POA_SIGNATURE


def test_b_edge_co2_16_0_routes_to_poa_signature() -> None:
    """R2(b): upper band edge CO2 16.0 %, O2 0.70 % reaches POA_SIGNATURE."""
    assert _classify_idle(co2=16.0, o2=0.70) == ChemicalSignature.POA_SIGNATURE


def test_c_guard_co2_16_2_not_poa_signature() -> None:
    """R2(c): above band edge CO2 16.2 %, O2 0.70 % is not POA_SIGNATURE."""
    assert _classify_idle(co2=16.2, o2=0.70) != ChemicalSignature.POA_SIGNATURE
