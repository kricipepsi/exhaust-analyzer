"""T-AUD-1042: the idle fuel trim, not box width, decides EXHAUST_AIR_LEAK_UPSTREAM against the two catalyst states.

Ruling (Cowork 2026-12-19, local evidence ``research/answers/26.answer.md`` 963-Q13/Q14):
- CATALYST_NOT_LIGHTING_OFF is a healthy engine with a cold or failed catalyst (lambda 0.98-1.02): its fuel trim
  stays near 0 %. An upstream exhaust leak drives strong positive trims (+10 % to +25 %). A trim >= +10 % with gas
  in both boxes is the leak.
- CATALYST_OVERWHELMED (CO2 < 12 %) "flags an upstream combustion or dilution fault, not a failed catalyst" (963-Q13);
  the upstream leak is such a fault and its source definition (CO up with O2 up, CO2 down, +10 % to +25 % trim) is
  met. A trim >= +10 % names the leak; without a trim the catalyst state stays.
Pins the current behaviour so a ranking change cannot move these readings by box width.
"""

from __future__ import annotations

import pytest

from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.ranking import rank_candidates
from gaslab.rule_engine import classify

_STATE = EngineStateBucket.STABILIZED_IDLE

_CASES = [
    (GasReading(hc=200, co=1.2, co2=13.6, o2=1.0, nox=50), ChemicalSignature.CATALYST_NOT_LIGHTING_OFF),
    (GasReading(hc=150, co=1.0, co2=14.0, o2=0.9, nox=40), ChemicalSignature.CATALYST_NOT_LIGHTING_OFF),
    (GasReading(hc=500, co=3.0, co2=11.0, o2=1.5, nox=800), ChemicalSignature.CATALYST_OVERWHELMED),
    (GasReading(hc=900, co=2.0, co2=11.5, o2=2.0, nox=600), ChemicalSignature.CATALYST_OVERWHELMED),
]


@pytest.fixture(scope="module")
def ontology() -> dict:
    return load_ontology()


def _dna() -> GasLabDnaView:
    return GasLabDnaView(
        engine_displacement_liters=2.0,
        cylinder_count=4,
        number_of_banks=1,
        euro_emission_category="Euro 4",
        fuel_delivery_type="PORT",
        induction_type="NA",
        upstream_o2_type="WIDEBAND",
        has_catalyst=True,
        egr_equipped=False,
        confidence="HIGH",
    )


@pytest.mark.parametrize(("reading", "catalyst_state"), _CASES)
@pytest.mark.parametrize("trim", [None, 0.0, 9.9])
def test_no_positive_trim_keeps_catalyst_state(
    ontology: dict, reading: GasReading, catalyst_state: ChemicalSignature, trim: float | None
) -> None:
    assert classify(reading, _dna(), _STATE, ontology, fuel_trim=trim)[0] == catalyst_state
    assert rank_candidates(reading, _dna(), _STATE, ontology, fuel_trim=trim)[0].signature == catalyst_state


@pytest.mark.parametrize(("reading", "catalyst_state"), _CASES)
@pytest.mark.parametrize("trim", [10.0, 15.0, 25.0])
def test_positive_trim_names_upstream_leak(
    ontology: dict, reading: GasReading, catalyst_state: ChemicalSignature, trim: float
) -> None:
    leak = ChemicalSignature.EXHAUST_AIR_LEAK_UPSTREAM
    assert classify(reading, _dna(), _STATE, ontology, fuel_trim=trim)[0] == leak
    assert rank_candidates(reading, _dna(), _STATE, ontology, fuel_trim=trim)[0].signature == leak
