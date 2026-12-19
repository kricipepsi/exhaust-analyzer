"""T-AUD-991: rank_candidates() applies the classify() fuel-trim rule for O2_SENSOR_BIASED_LOW.

Before the fix the ranked list led with O2_SENSOR_BIASED_LOW on a rich idle reading with no trim evidence, where
classify() gives RICH_MIXTURE (T-AUD-975). The rule has one home: rule_engine._separate_o2_bias_low_by_trim
(GASWIKI-05 §FAULT_O2_SENSOR_BIASED_LOW). T-AUD-983 is the high-bias twin.
Tags: NEW fails on the base.
"""

from __future__ import annotations

import pytest

from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading
from gaslab.ontology_loader import load_ontology
from gaslab.ranking import rank_candidates
from gaslab.rule_engine import _matching_fault_candidates, _resolve_candidates, classify

from .test_t_aud_975_rich_vs_o2_low import _L082, _L085, _L090, _L093, _dna

_STATE = EngineStateBucket.STABILIZED_IDLE
_PAIR = {ChemicalSignature.RICH_MIXTURE.value, ChemicalSignature.O2_SENSOR_BIASED_LOW.value}
_CASES = [
    (sensor, co, co2, fuel_trim)
    for sensor in ("NARROWBAND", "WIDEBAND")
    for co, co2 in (_L082, _L085, _L090, _L093)
    for fuel_trim in (None, -15.0, 15.0)
]


@pytest.fixture(scope="module")
def ontology() -> dict:
    return load_ontology()


@pytest.mark.parametrize(("sensor", "co", "co2", "fuel_trim"), _CASES)
def test_ranked_first_matches_classify(
    ontology: dict, sensor: str, co: float, co2: float, fuel_trim: float | None
) -> None:
    """NEW: ranked first is classify()'s signature, and the one classify() dropped by the trim is not ranked."""
    reading = GasReading(hc=80, co=co, co2=co2, o2=0.1, nox=50)
    dna = _dna(sensor)
    signature, _ = classify(reading, dna, _STATE, ontology, fuel_trim=fuel_trim)
    ranked = [c.signature.value for c in rank_candidates(reading, dna, _STATE, ontology, fuel_trim=fuel_trim)]
    assert ranked[0] == signature.value

    resolved = _resolve_candidates(
        _matching_fault_candidates(reading, _STATE, ontology, dna), reading, dna, ontology, _STATE, None,
    )  # T-AUD-1043: the resolver reads only fuel_trim_high (None here, as in classify)
    if _PAIR <= set(resolved):
        assert signature.value in _PAIR
        (dropped,) = _PAIR - {signature.value}
        assert dropped not in ranked
