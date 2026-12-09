"""T-AUD-345 (RULINGS FIX CK0283): the C2 idle trim calls rich at a total of -15 % or lower, not -10 %.

Sources put the problem onset between -10 % on one trim and -20 % total (S029/S030), and the shim sums both trims,
so a -10 % total sits inside both normal bands and called healthy cars rich.
Tags: NEW fails on the base (the -12 % total case was TRUE_RICH).
"""

from __future__ import annotations

import pytest

from registry.integration_shim import RegistryV2Router, _Observation, _score_rule


@pytest.fixture(scope="module")
def rules():
    router = RegistryV2Router()
    loaded = router.rules() if callable(router.rules) else router.rules
    return {r.rule_id: r for r in loaded}


def _obs(stft: float, ltft: float) -> _Observation:
    return _Observation(chemistry_state=None, dtcs=[], dtc_routing_tags=[],
                        obd_pids={"stft_idle_pct": stft, "ltft_idle_pct": ltft})


def test_t_aud_345_c2_rich_edge(rules) -> None:
    """NEW: total -12 % is no longer TRUE_RICH (RM-001 abstains); total -16 % is TRUE_RICH (RM-001 scores)."""
    rule = rules["RM-001"]
    assert _score_rule(rule, _obs(-6.0, -6.0)) is None
    assert _score_rule(rule, _obs(-8.0, -8.0)) is not None
