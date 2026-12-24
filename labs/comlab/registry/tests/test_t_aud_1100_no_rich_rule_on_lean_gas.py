"""T-AUD-1100: a negative trim or P0172 is only the ECU's belief; lean measured gas rules out a rich-gas fault.

Lambda 1.24 with CO 0.04 %, LTFT -12 % and P0172 (false-rich ECU logic) scored RM-001 1.0 over EF-002 0.95.
Tags: NEW fails on the base.
"""

from __future__ import annotations

import pytest

from registry.integration_shim import RegistryV2Router, _Observation, _score_rule

_PIDS = {"longft1": -16.0, "shrtft1": -18.0}
_RICH_RULES = ["RM-001", "RM-002", "RM-004", "MF-003"]


@pytest.fixture(scope="module")
def rules():
    return {r.rule_id: r for r in RegistryV2Router().rules}


def _score(rule, lam):
    pids = _PIDS if lam is None else {**_PIDS, "lambda_chem": lam}
    return _score_rule(rule, _Observation(chemistry_state="POA_SIGNATURE", dtcs=["P0172", "P0087"], dtc_routing_tags=[], obd_pids=pids))


@pytest.mark.parametrize("rule_id", _RICH_RULES)
def test_rich_rules_stop_on_lean_gas(rules, rule_id) -> None:
    """NEW: above the healthy window (1.02) no rich-gas rule fires. PIN: at 1.02 or with no lambda it still does."""
    assert _score(rules[rule_id], 1.021) is None
    assert _score(rules[rule_id], 1.02) is not None
    assert _score(rules[rule_id], None) is not None


def test_false_rich_ecu_rule_stays(rules) -> None:
    """PIN: EF-002, the false-rich ECU rule, still fires on the same lean gas."""
    assert _score(rules["EF-002"], 1.24) is not None
