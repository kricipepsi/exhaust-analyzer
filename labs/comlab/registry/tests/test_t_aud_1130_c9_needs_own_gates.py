"""T-AUD-1130: a confirmed-health state (C9) never certifies NF-001 on gas that fails NF-001's own gates.

Under C9 the boost started from base_weight when the rule did not fire, so 122 C or HC 1000 read healthy at 1.00.
Tags: NEW fails on the base; PIN passes on the base and after.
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

_CLEAN = {"hc": 18.0, "co": 0.1, "co2": 15.0, "o2": 0.25, "nox": 20.0, "obd_lambda": 1.0}
_C9 = {
    "readiness_supported_complete_bool": 1.0, "stored_dtc_count": 0.0, "pending_dtc_count": 0.0,
    "permanent_dtc_count": 0.0, "mode06_min_margin_pct": 20.0, "warmup_cycles_since_clear": 10.0,
    "miles_since_clear": 500.0, "stft_idle_pct": 1.0, "ltft_idle_pct": 2.0, "stft_2500_pct": 1.0,
    "ltft_2500_pct": 2.0,
}
_FAILED_GATES = [
    {"ect_c": 122.0},
    {"ect_c": 125.0},
    {"hc": 145.0, "co": 0.42, "o2": 1.2},
    {"hc": 1000.0},
    {"co": 2.5},
    {"o2": 3.0},
    {"nox": 1200.0},
    {"co2": 12.0},
    {"obd_lambda": 1.10},
]
_IDS = ["ect_122", "ect_125", "hc145_co042_o212", "hc_1000", "co_2_5", "o2_3", "nox_1200", "co2_12", "lambda_110"]


@pytest.fixture(scope="module")
def nf001():
    router = RegistryV2Router()
    loaded = router.rules() if callable(router.rules) else router.rules
    return {r.rule_id: r for r in loaded}["NF-001"]


def _obs(pids: dict) -> _Observation:
    return _Observation(chemistry_state=None, dtcs=[], dtc_routing_tags=[], obd_pids={**_CLEAN, **_C9, **pids})


@pytest.mark.parametrize("pids", _FAILED_GATES, ids=_IDS)
def test_c9_does_not_lift_failed_gate(nf001, pids) -> None:
    """NEW: C9 is confirmed, but NF-001's own gate fails, so NF-001 does not fire."""
    obs = _obs(pids)
    assert _health_confirmation_state(obs) is HealthConfirmationState.SYSTEM_HEALTH_CONFIRMED
    assert _score_rule(nf001, obs) is None


def test_c9_still_boosts_clean_gas(nf001) -> None:
    """PIN: clean gas under C9 keeps the boost (0.93 + 0.10, clamped at 1.0)."""
    obs = _obs({})
    assert _health_confirmation_state(obs) is HealthConfirmationState.SYSTEM_HEALTH_CONFIRMED
    assert _score_rule(nf001, obs) == pytest.approx(1.0)


def test_c9_ect_just_below_gate_boosts(nf001) -> None:
    """PIN: ECT 114 passes the lt-120 gate and stays below the T-AUD-1132 overheat sign (115 C), so C9 still boosts."""
    assert _score_rule(nf001, _obs({"ect_c": 114.0})) == pytest.approx(1.0)
