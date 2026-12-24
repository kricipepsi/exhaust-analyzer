"""T-AUD-1099: two trims that read 0 % are no evidence of an ECU fault (EF-003, trims frozen).

EF-003 fired at 0.75 on its two GATING trim rows alone; all 7 corpus cases that rested on them were wrong.
Tags: NEW fails on the base.
"""

from __future__ import annotations

import pytest

from registry.integration_shim import RegistryV2Router, _Observation, _prune_attribution, _score_rule

_ZERO = {"longft1": 0.0, "shrtft1": 0.0}


@pytest.fixture(scope="module")
def ef003():
    return {r.rule_id: r for r in RegistryV2Router().rules}["EF-003"]


def _obs(dtcs=(), pending=(), **pids) -> _Observation:
    return _Observation(
        chemistry_state=None, dtcs=list(dtcs), pending_dtcs=list(pending), dtc_routing_tags=[], obd_pids={**_ZERO, **pids}
    )


@pytest.mark.parametrize("pids", [{}, {"lambda_perception_delta": 0.05}])
def test_zero_trims_alone_fire_nothing(ef003, pids) -> None:
    """NEW: zero trims, also with a lambda gap at the edge, name no ECU fault."""
    assert _score_rule(ef003, _obs(**pids)) is None
    assert _prune_attribution(ef003, _obs(**pids)) == ("missing_evidence", "weak_support_only")


@pytest.mark.parametrize(
    ("kw", "score"),
    [
        ({"dtcs": ["P0606"]}, 0.80),
        ({"pending": ["P0606"]}, 0.75),
        ({"lambda_perception_delta": 0.06}, 0.85),
        ({"lambda_perception_delta": -0.06}, 0.85),
    ],
)
def test_zero_trims_with_evidence_fire(ef003, kw, score) -> None:
    """PIN: an ECU code or a lambda gap past 0.05 still fires EF-003."""
    assert _score_rule(ef003, _obs(**kw)) == pytest.approx(score)
    assert _prune_attribution(ef003, _obs(**kw)) is None
