"""T-AUD-1129: a pending code, the MIL on, a code count above zero or a failed monitor withholds the clean verdict.

Clean gas with any of them scored NF-001 0.93 (green), or read healthy with no firing rule.
Tags: NEW fails on the base; PIN passes on the base and after.
"""

from __future__ import annotations

import pytest

from registry.integration_shim import RegistryV2Router, _Observation, _reads_healthy, _score_rule
from registry.schema_v2 import ChemistryState

_CLEAN = {"hc": 18.0, "co": 0.1, "co2": 15.0, "o2": 0.25, "nox": 20.0, "obd_lambda": 1.0}
_OPEN_SIGNS = [
    ({"pending_dtcs": ["P0301"]}, {}),
    ({"active_mil": True}, {}),
    ({}, {"stored_dtc_count": 3.0}),
    ({}, {"stored_dtc_count": 1.0}),
    ({}, {"pending_dtc_count": 1.0}),
    ({}, {"permanent_dtc_count": 1.0}),
    ({}, {"mode06_min_margin_pct": -12.0}),
    ({}, {"mode06_min_margin_pct": -0.1}),
]
_IDS = ["pending_code", "mil_on", "stored_count_3", "stored_count_1", "pending_count", "permanent_count",
        "margin_minus_12", "margin_just_below_0"]
_CLOSED_SIGNS = [
    ({"active_mil": False}, {}),
    ({}, {"stored_dtc_count": 0.0, "pending_dtc_count": 0.0, "permanent_dtc_count": 0.0}),
    ({}, {"mode06_min_margin_pct": 0.0}),
    ({}, {"mode06_min_margin_pct": 5.0}),
]
_CLOSED_IDS = ["mil_off", "counts_zero", "margin_0", "margin_5"]


@pytest.fixture(scope="module")
def nf001():
    router = RegistryV2Router()
    loaded = router.rules() if callable(router.rules) else router.rules
    return {r.rule_id: r for r in loaded}["NF-001"]


def _obs(fields: dict, pids: dict, chemistry=None) -> _Observation:
    return _Observation(chemistry_state=chemistry, dtcs=[], dtc_routing_tags=[], obd_pids={**_CLEAN, **pids}, **fields)


@pytest.mark.parametrize(("fields", "pids"), _OPEN_SIGNS, ids=_IDS)
def test_open_sign_withholds_nf001(nf001, fields, pids) -> None:
    """NEW: each open sign withholds NF-001 (it scored 0.93 on clean gas)."""
    assert _score_rule(nf001, _obs(fields, pids)) is None


@pytest.mark.parametrize(("fields", "pids"), _OPEN_SIGNS[2:], ids=_IDS[2:])
def test_open_count_or_monitor_is_not_healthy(fields, pids) -> None:
    """NEW: a code count above zero or a failed monitor is not a healthy reading when no rule fires."""
    assert not _reads_healthy(_obs(fields, pids, ChemistryState.NORMAL_OPERATION))


@pytest.mark.parametrize(("fields", "pids"), _CLOSED_SIGNS, ids=_CLOSED_IDS)
def test_closed_sign_keeps_nf001(nf001, fields, pids) -> None:
    """PIN: MIL off, zero counts or a passing monitor margin (0 and above) keep NF-001 at its base weight."""
    assert _score_rule(nf001, _obs(fields, pids)) == pytest.approx(0.93)
