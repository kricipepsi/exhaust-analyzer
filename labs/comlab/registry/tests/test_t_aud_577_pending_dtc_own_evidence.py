"""T-AUD-577: a pending (Mode $07) DTC is a rule's own positive DTC evidence in the C3/C6 guards, and nowhere else.

A real misfire with a lazy O2 sensor and only a pending P0300 lost MF-001 under decisive C6 (T-AUD-568), because
``_has_own_strong_evidence`` read confirmed codes only. Ruling: the guard also reads ``pending_dtcs``;
``_check_dtc_evidence``, GATING and the raw score keep reading ``dtcs`` only.
Tags: NEW (a), (d), (e) fail on the base.
"""

from __future__ import annotations

import pytest

from registry.integration_shim import RegistryV2Router, _build_observation, _Observation, _score_rule

# MF-001's two SUGGESTIVE gas rows, exactly at their thresholds (misfire.json: hc ge 200, o2 ge 1.5).
_WEAK_GAS = {"hc": 200.0, "o2": 1.5}
# C6 O2_LAZY_OR_BIASED: Mode 06 O2 response margin <= 10 % (CASE-048 measured 3.2).
_C6_LAZY = {**_WEAK_GAS, "mode06_o2_response_margin_pct": 3.2}


@pytest.fixture(scope="module")
def rules():
    router = RegistryV2Router()
    loaded = router.rules() if callable(router.rules) else router.rules
    return {r.rule_id: r for r in loaded}


def _obs(pids: dict, dtcs=(), pending=()) -> _Observation:
    return _Observation(
        chemistry_state=None, dtcs=list(dtcs), pending_dtcs=list(pending), dtc_routing_tags=[], obd_pids=dict(pids)
    )


def test_c6_decisive_keeps_mf001_with_pending_misfire_dtc(rules) -> None:
    """NEW (a): a pending P0300 is MF-001's own evidence, so it passes the C6 guard at its raw 0.951."""
    assert _score_rule(rules["MF-001"], _obs(_C6_LAZY, pending=["P0300"])) == pytest.approx(0.951)


def test_c6_decisive_prunes_mf001_with_unrelated_pending_dtc(rules) -> None:
    """PIN (b): a pending code outside MF-001's DTC rows is not its evidence."""
    assert _score_rule(rules["MF-001"], _obs(_C6_LAZY, pending=["P0420"])) is None


def test_pending_dtc_is_not_general_dtc_evidence(rules) -> None:
    """PIN (c): without C6, a pending P0300 leaves the raw score at 0.951, below the 1.0 of a confirmed P0300."""
    assert _score_rule(rules["MF-001"], _obs(_WEAK_GAS, pending=["P0300"])) == pytest.approx(0.951)
    assert _score_rule(rules["MF-001"], _obs(_WEAK_GAS, ["P0300"])) == pytest.approx(1.0)


def test_build_observation_keeps_pending_apart_from_confirmed() -> None:
    """NEW (d): the builder fills ``pending_dtcs`` from ``dtc_lab_output.pending_dtcs`` and leaves ``dtcs`` alone."""
    obs = _build_observation({"dtc_lab_output": {"confirmed_dtcs": [], "pending_dtcs": ["P0300"]}})
    assert obs.dtcs == []
    assert obs.pending_dtcs == ["P0300"]


def test_build_observation_without_dtc_output_has_no_pending() -> None:
    """NEW (e): ``pending_dtcs`` is ``[]`` when ``dtc_lab_output`` is missing."""
    assert _build_observation({}).pending_dtcs == []
