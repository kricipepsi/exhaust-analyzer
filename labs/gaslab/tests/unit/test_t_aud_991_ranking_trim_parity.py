"""T-AUD-991: classify() fuel-trim separation for RICH_MIXTURE vs O2_SENSOR_BIASED_LOW.

The rule has one home: rule_engine._separate_o2_bias_low_by_trim
(GASWIKI-05 §FAULT_O2_SENSOR_BIASED_LOW). T-AUD-983 is the high-bias twin.
"""

from __future__ import annotations

import pytest

from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading
from gaslab.ontology_loader import load_ontology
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
    """When both pair members resolve, classify() emits one of the pair."""
    reading = GasReading(hc=80, co=co, co2=co2, o2=0.1, nox=50)
    dna = _dna(sensor)
    signature, _ = classify(reading, dna, _STATE, ontology, fuel_trim=fuel_trim)

    resolved = _resolve_candidates(
        _matching_fault_candidates(reading, _STATE, ontology, dna), reading, dna, ontology, _STATE, None,
    )  # T-AUD-1043: the resolver reads only fuel_trim_high (None here, as in classify)
    if _PAIR <= set(resolved):
        assert signature.value in _PAIR
