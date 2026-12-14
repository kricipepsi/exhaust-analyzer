"""T-AUD-793 (logic defect T-AUD-672 D2): absent C2 columns stay absent, never ``0.0``.

Before the fix a present ``stft_idle_pct`` read an absent ``catalyst_index_ratio`` as 0.0 (catalyst passes) and
suppressed CF-001, and an index without ``stft_idle_pct`` was never read. Thresholds are unchanged.
"""

from __future__ import annotations

import pytest

from registry.integration_shim import RegistryV2Router, _Observation, _override_boost, _score_rule


@pytest.fixture(scope="module")
def rules():
    router = RegistryV2Router()
    loaded = router.rules() if callable(router.rules) else router.rules
    return {r.rule_id: r for r in loaded}


def _obs(pids: dict[str, float], dtcs: list[str] | None = None) -> _Observation:
    return _Observation(chemistry_state=None, dtcs=dtcs or [], dtc_routing_tags=[], obd_pids=pids)


def test_stft_only_does_not_suppress_cf001(rules) -> None:
    """NEW (the probe case): stft_idle_pct alone scores CF-001 as if C2 were absent. Kills: ``or 0.0`` restored."""
    cf = rules["CF-001"]
    without_c2 = _score_rule(cf, _obs({}, ["P0420"]))
    assert without_c2 is not None
    assert _score_rule(cf, _obs({"stft_idle_pct": 0.0}, ["P0420"])) == without_c2


def test_index_without_trims_is_read(rules) -> None:
    """NEW: the catalyst index works without stft_idle_pct. Kills: the block gated on stft_idle_pct only."""
    cf = rules["CF-001"]
    failing = _obs({"catalyst_index_ratio": 0.9})
    assert _score_rule(cf, failing) == _override_boost(cf, failing)  # > 0.75 fails: boosted
    assert _score_rule(cf, _obs({"catalyst_index_ratio": 0.5}, ["P0420"])) is None  # <= 0.75 passes: suppressed


def test_index_only_leaves_rich_rules_alone(rules) -> None:
    """NEW: with no idle trims, RM-001 is not judged by C2."""
    rm = rules["RM-001"]
    for index in (0.5, 0.9):  # passing and failing catalyst
        assert _score_rule(rm, _obs({"catalyst_index_ratio": index})) == _score_rule(rm, _obs({}))


def test_rich_trims_still_win_over_catalyst(rules) -> None:
    """PIN: both trims at -16 % total are TRUE_RICH: RM-001 scores and CF-001 is suppressed, index or not."""
    trims = {"stft_idle_pct": -8.0, "ltft_idle_pct": -8.0}
    assert _score_rule(rules["RM-001"], _obs(trims)) is not None
    assert _score_rule(rules["CF-001"], _obs(trims, ["P0420"])) is None
    assert _score_rule(rules["CF-001"], _obs({**trims, "catalyst_index_ratio": 0.9})) is None
