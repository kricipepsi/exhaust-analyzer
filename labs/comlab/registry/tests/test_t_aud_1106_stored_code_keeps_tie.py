"""T-AUD-1106: on an exact score tie the gas state does not lift a rule over one that has its own stored code.

P0201 (injector circuit) and CATALYST_NOT_LIGHTING_OFF gas gave EF-003 and CF-004 0.80 each, and CF-004 won.
Tags: NEW fails on the base, PIN passes on both.
"""

from __future__ import annotations

import pytest

from registry.integration_shim import RegistryV2Router, _Observation, _rank_with_evidence_tiebreak


@pytest.fixture(scope="module")
def rules():
    return {r.rule_id: r for r in RegistryV2Router().rules}


def _winner(rules, dtcs, ef_score=0.8, cf_score=0.8, tags=()):
    obs = _Observation(
        chemistry_state="CATALYST_NOT_LIGHTING_OFF", dtcs=dtcs, dtc_routing_tags=list(tags), obd_pids={}
    )
    ranked = _rank_with_evidence_tiebreak([(rules["CF-004"], cf_score), (rules["EF-003"], ef_score)], obs)
    assert len(ranked) == 2
    return ranked[0][0].rule_id


def test_stored_code_keeps_the_tie(rules) -> None:
    """NEW: EF-003 has its P0201; CF-004 has only the gas state."""
    assert _winner(rules, ["P0201"]) == "EF-003"


def test_gas_state_breaks_other_ties(rules) -> None:
    """PIN: without a code of the top rule, or when both have one, the gas state still breaks the tie."""
    assert _winner(rules, []) == "CF-004"
    assert _winner(rules, ["P0300"]) == "CF-004"
    assert _winner(rules, ["P0201", "P0420"]) == "CF-004"


def test_two_signals_still_promote(rules) -> None:
    """PIN: gas state and a routing tag together still lift CF-004 within the 0.05 band."""
    assert _winner(rules, ["P0201"], cf_score=0.76, tags=["CATALYST_HISTORY"]) == "CF-004"


def test_higher_score_still_wins(rules) -> None:
    """PIN: the stored code decides ties only."""
    assert _winner(rules, ["P0201"], cf_score=0.81) == "CF-004"
