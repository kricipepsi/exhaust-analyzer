"""T-AUD-989: WORN_PISTON_RINGS on the RULING_963 Q12 idle->2500 RPM rise.

R1: the lone 2500 RPM ontology route keeps its high-tail band (HC >= 250, CO >= 0.8); a healthy high-idle reading
alone never routes to rings. R2: the ring arm of ``apply_differentiators`` also matches a VALID idle->2500 rise of HC
and CO at lambda 0.98-1.03 with trim <= -12 % (GASWIKI-06A FAULT_WORN_PISTON_RINGS 2500 RPM row); with no trim, idle
HC 150 stays with WORN_ENGINE. The old arm (case e) still routes. Base results: progress note T-AUD-989.
"""

from __future__ import annotations

import pytest

from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading, SampleValidity
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.ranking import rank_candidates
from gaslab.rule_engine import classify
from gaslab.validity_gates import sample_validity

_RINGS = ChemicalSignature.WORN_PISTON_RINGS
_IDLE = EngineStateBucket.STABILIZED_IDLE
_HIGH_IDLE = EngineStateBucket.REGULATORY_HIGH_IDLE

# idle I: lambda 1.0076, VALID
_I = GasReading(hc=120, co=0.06, co2=15.0, o2=0.3, nox=50)
# 2500 RPM inside the Q12 band, HC and CO rise vs I: lambda 0.9984
_Q12_HIGH = GasReading(hc=180, co=0.30, co2=14.5, o2=0.3, nox=100)
# idle and high of the WORN_ENGINE pair (f, f2): idle hc 150 is the WORN_ENGINE band floor
_WE_IDLE = GasReading(hc=150, co=0.2, co2=15.0, o2=0.3, nox=50)
_WE_HIGH = GasReading(hc=200, co=0.3, co2=14.5, o2=0.5, nox=100)
# (i) as _Q12_HIGH with CO2 10.0: an INVALID sample
_INVALID_HIGH = GasReading(hc=180, co=0.30, co2=10.0, o2=0.3, nox=100)

_PAIRS: dict[str, tuple[GasReading, GasReading, float | None]] = {
    "a": (_I, _Q12_HIGH, None),
    "b": (_I, _Q12_HIGH, -14.0),
    "c": (_I, _Q12_HIGH, 0.0),
    "d1": (_I, GasReading(hc=110, co=0.20, co2=15.0, o2=0.3, nox=100), None),  # HC falls, CO rises
    "d2": (_I, GasReading(hc=180, co=0.05, co2=15.0, o2=0.3, nox=100), None),  # HC rises, CO falls
    "e": (_I, GasReading(hc=380, co=0.85, co2=14.0, o2=0.3, nox=100), -14.0),  # lambda 0.9743, old arm
    "f": (_WE_IDLE, _WE_HIGH, None),
    "f2": (_WE_IDLE, _WE_HIGH, -14.0),
    "i": (_I, _INVALID_HIGH, None),
}

_LONE_HIGH: dict[str, GasReading] = {
    "g1": GasReading(hc=80, co=0.2, co2=15.0, o2=0.3, nox=100),
    "g2": GasReading(hc=180, co=0.30, co2=14.5, o2=0.3, nox=100),  # R1: the Q12 band alone is no ring evidence
    "g3": GasReading(hc=300, co=0.9, co2=14.0, o2=1.0, nox=50),
}


@pytest.fixture(scope="module")
def ontology() -> dict:
    return load_ontology()


def _dna() -> GasLabDnaView:
    return GasLabDnaView(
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


def _classify(ontology: dict, case: str) -> ChemicalSignature:
    idle, high, trim = _PAIRS[case]
    chem, _ = classify(idle, _dna(), _IDLE, ontology, reading_high=high, fuel_trim_high=trim)
    return chem


@pytest.mark.parametrize("case", ["a", "b", "e", "f2"])
def test_rise_routes_to_rings(ontology: dict, case: str) -> None:
    assert _classify(ontology, case) == _RINGS


@pytest.mark.parametrize("case", ["c", "d1", "d2"])
def test_no_trim_cut_or_no_double_rise_is_not_rings(ontology: dict, case: str) -> None:
    assert _classify(ontology, case) != _RINGS


def test_f_idle_hc_150_without_trim_stays_worn_engine(ontology: dict) -> None:
    assert _classify(ontology, "f") == ChemicalSignature.WORN_ENGINE


def test_i_invalid_high_reading_is_no_rise_evidence(ontology: dict) -> None:
    assert sample_validity(_INVALID_HIGH) == SampleValidity.INVALID
    assert _classify(ontology, "i") != _RINGS


@pytest.mark.parametrize(("case", "is_rings"), [("g1", False), ("g2", False), ("g3", True)])
def test_lone_high_idle_route_keeps_its_band(ontology: dict, case: str, is_rings: bool) -> None:
    chem, _ = classify(_LONE_HIGH[case], _dna(), _HIGH_IDLE, ontology)
    assert (chem == _RINGS) is is_rings


@pytest.mark.parametrize("case", ["a", "b", "e", "f", "f2"])
def test_h_rank_candidates_agrees_with_classify(ontology: dict, case: str) -> None:
    idle, high, trim = _PAIRS[case]
    ranked = rank_candidates(idle, _dna(), _IDLE, ontology, reading_high=high, fuel_trim_high=trim)
    assert ranked[0].signature == _classify(ontology, case)
