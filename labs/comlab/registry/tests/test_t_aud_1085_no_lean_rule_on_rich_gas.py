"""T-AUD-1085: a high trim is only the ECU's belief; rich measured gas rules out every lean-gas fault.

Rich gas (CO 4 %, lambda 0.88) with idle-only trims of +22 % gave LC-001 0.90: the trims alone fired it, and the C5
trim pattern suppressed the sensor and leak rules. Ruling: with lambda_chem < 0.98 no lean-gas rule fires and C5
decides nothing.
Tags: NEW fails on the base.
"""

from __future__ import annotations

import pytest

from registry.integration_shim import RegistryV2Router, _Observation, _score_rule
from registry.schema_v2 import ChemistryState

_RICH = {"lambda_chem": 0.979}
_EDGE = {"lambda_chem": 0.98}
# Every SUGGESTIVE or GATING OBD row of the lean-gas rules is met.
_PIDS = {"longft1": 22.0, "shrtft1": 12.0, "maf_per_litre": 0.2, "map_kpa": 85.0}
# C5 VACUUM_LEAK_TRIM_PATTERN: high idle trims, normal 2500 rpm trims.
_C5 = {"stft_idle_pct": 0.0, "ltft_idle_pct": 22.0, "stft_2500_pct": 0.0, "ltft_2500_pct": 0.0, "longft1": 22.0}


@pytest.fixture(scope="module")
def rules():
    router = RegistryV2Router()
    loaded = router.rules() if callable(router.rules) else router.rules
    return {r.rule_id: r for r in loaded}


def _obs(pids: dict, state=ChemistryState.LEAN_MIXTURE) -> _Observation:
    return _Observation(chemistry_state=state, dtcs=["P0171"], dtc_routing_tags=[], obd_pids=dict(pids))


@pytest.mark.parametrize("rule_id", ["LC-001", "LC-002", "LC-003", "VL-001", "VL-002", "VL-003", "MF-002"])
def test_lean_gas_rule_needs_gas_that_is_not_rich(rules, rule_id) -> None:
    """NEW: each rule fires at the edge 0.98 and is silent at 0.979."""
    assert _score_rule(rules[rule_id], _obs({**_PIDS, **_EDGE})) is not None
    assert _score_rule(rules[rule_id], _obs({**_PIDS, **_RICH})) is None


@pytest.mark.parametrize("rule_id", ["EL-001", "SF-008"])
def test_c5_does_not_suppress_false_lean_causes_on_rich_gas(rules, rule_id) -> None:
    """NEW: C5 suppressed the leak and sensor rules on rich gas. PIN: it still does at 0.98."""
    pids = {**_C5, "o2": 2.5, "o2_voltage_b1s1": 0.1, "lambda_perception_delta": 0.06}  # SF-008 needs the delta (T-AUD-1096)
    assert _score_rule(rules[rule_id], _obs({**pids, **_EDGE}, None)) is None
    assert _score_rule(rules[rule_id], _obs({**pids, **_RICH}, None)) is not None
