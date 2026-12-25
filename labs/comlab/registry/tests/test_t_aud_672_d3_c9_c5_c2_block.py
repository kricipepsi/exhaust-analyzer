"""T-AUD-794 (logic defect T-AUD-672 D3): under C9 SYSTEM_HEALTH_CONFIRMED, decisive C5 and a failing C2 index block NF.

Before the fix the C9 guard read only C3, C6 and C4, so NF-001 won with C5 FUEL_DELIVERY_SHORTFALL active.
"""

from __future__ import annotations

import pytest

from registry.integration_shim import (
    HealthConfirmationState,
    RegistryV2Router,
    _health_confirmation_state,
    _Observation,
    _score_rule,
)

from .test_t_aud_672_d5_c5_wot_only import _WOT_SHORTFALL
from .test_t_aud_792_c9_dtc_block import _HEALTHY

_CLEAN = {"hc": 18.0, "co": 0.1, "co2": 15.0, "o2": 0.25, "nox": 20.0, "obd_lambda": 1.0}  # T-AUD-1130: C9 confirms NF-001 only on gas that passes its gates


@pytest.fixture(scope="module")
def nf001():
    router = RegistryV2Router()
    loaded = router.rules() if callable(router.rules) else router.rules
    return next(r for r in loaded if r.rule_id == "NF-001")


def _obs(extra: dict[str, float]) -> _Observation:
    obs = _Observation(chemistry_state=None, dtcs=[], dtc_routing_tags=[], obd_pids={**_CLEAN, **_HEALTHY, **extra})
    assert _health_confirmation_state(obs) == HealthConfirmationState.SYSTEM_HEALTH_CONFIRMED
    return obs


def test_healthy_c9_scores_nf001(nf001) -> None:
    """PIN (mutant: block NF on every C9 observation): a healthy car still scores NF-001."""
    assert _score_rule(nf001, _obs({})) is not None


def test_decisive_c5_blocks_nf001(nf001) -> None:
    """NEW: kills ``c5_decisive`` dropped from the C9 guard."""
    assert _score_rule(nf001, _obs(_WOT_SHORTFALL)) is None


def test_failing_catalyst_index_blocks_nf001(nf001) -> None:
    """NEW: kills the C2 catalyst-fail term dropped; a passing index does not block."""
    assert _score_rule(nf001, _obs({"catalyst_index_ratio": 0.9})) is None
    assert _score_rule(nf001, _obs({"catalyst_index_ratio": 0.5})) is not None
