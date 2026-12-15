"""T-AUD-829 (logic defect T-AUD-673 D9): the two branch defects of the cam-timing rule.

(a) The outer O2 gate opened at > 2.0 %, so the ADVANCED arm's idle band 1.2-2.0 % (GASWIKI-06B) never ran.
(b) The ADVANCED 2500 RPM arm did not require NOx to rise from idle, unlike resolution.py.
"""

from __future__ import annotations

from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.rule_engine import classify

_DNA = GasLabDnaView(
    engine_displacement_liters=2.0, cylinder_count=4, number_of_banks=1, euro_emission_category="EURO_4",
    fuel_delivery_type="PORT_INJECTION", induction_type="NATURALLY_ASPIRATED", upstream_o2_type="NARROWBAND",
    has_catalyst=True, egr_equipped=False, confidence="HIGH",
)
_HIGH = GasReading(hc=200, co=0.3, co2=13.0, o2=1.2, nox=450)


def _classify(idle: GasReading, high: GasReading | None = _HIGH) -> ChemicalSignature:
    chem, _ = classify(idle, _DNA, EngineStateBucket.STABILIZED_IDLE, load_ontology(), reading_high=high)
    return chem


def test_advanced_idle_o2_below_two_percent_reaches_its_arm() -> None:
    """NEW. Kills: outer gate back at o2 > 2.0."""
    assert _classify(GasReading(hc=1100, co=0.2, co2=12.0, o2=1.8, nox=25)) == ChemicalSignature.CAM_TIMING_ADVANCED


def test_advanced_needs_nox_rise_to_2500() -> None:
    """NEW. Kills: removing reading_high.nox > reading.nox (idle NOx 800 falls to 450)."""
    assert _classify(GasReading(hc=400, co=0.5, co2=13.0, o2=2.1, nox=800)) != ChemicalSignature.CAM_TIMING_ADVANCED


def test_advanced_with_nox_rise_unchanged() -> None:
    """PIN: the same idle reading with idle NOx 25 (rises to 450) stays ADVANCED."""
    assert _classify(GasReading(hc=400, co=0.5, co2=13.0, o2=2.1, nox=25)) == ChemicalSignature.CAM_TIMING_ADVANCED
