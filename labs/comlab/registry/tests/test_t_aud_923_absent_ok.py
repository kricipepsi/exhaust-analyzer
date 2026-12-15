"""T-AUD-923 (T-AUD-776 D3): an `absent_ok` OBD row is an exclusion that a missing PID satisfies.

NF-001 gates on `ect_c lt 120.0` with `absent_ok`, so a coolant temperature at the CRITICAL_OVERHEAT bound
(OBD_VOCABULARY §23.1, >= 120 degC) blocks the no-fault verdict, and a missing ECT does not.
Tags: NEW (a) fails on the base. Mutants: revert the absent check fails (b)'s absent case; remove the NF-001 row fails (a).
"""

from __future__ import annotations

import pytest

from registry.integration_shim import RegistryV2Router, _Observation, _prune_attribution, _score_rule
from registry.schema_v2 import EvidenceTier, FaultFamily, OBDEvidence, Rule

# Clean tailpipe gas, lambda 1.0 (the `_CLEAN` of test_t_aud_776_d1_nf_only_codes.py).
_CLEAN = {"hc": 18.0, "co": 0.1, "co2": 15.0, "o2": 0.25, "nox": 20.0, "obd_lambda": 1.0}


@pytest.fixture(scope="module")
def nf001():
    router = RegistryV2Router()
    loaded = router.rules() if callable(router.rules) else router.rules
    return {r.rule_id: r for r in loaded}["NF-001"]


def _obs(pids: dict) -> _Observation:
    return _Observation(chemistry_state=None, dtcs=[], dtc_routing_tags=[], obd_pids=dict(pids))


def test_a_nf001_blocked_at_critical_overheat(nf001) -> None:
    """NEW (a): ECT 120 degC on clean gas does not score NF-001."""
    assert _score_rule(nf001, _obs({**_CLEAN, "ect_c": 120.0})) is None


@pytest.mark.parametrize("ect", [None, 90.0], ids=["ect_absent", "ect_90"])
def test_b_nf001_fires_with_ect_absent_or_normal(nf001, ect) -> None:
    """(b): a missing ECT or a normal ECT still scores NF-001."""
    pids = _CLEAN if ect is None else {**_CLEAN, "ect_c": ect}
    assert _score_rule(nf001, _obs(pids)) is not None


def test_c_absent_ok_is_gating_only() -> None:
    """NEW (c): an `absent_ok` row that is not GATING is rejected."""
    with pytest.raises(ValueError):
        OBDEvidence(pid="ect_c", operator="lt", value=120.0, tier=EvidenceTier.SUGGESTIVE, absent_ok=True)
    assert OBDEvidence(pid="ect_c", operator="lt", value=120.0, tier=EvidenceTier.GATING, absent_ok=True).absent_ok


def test_d_absent_ok_rows_are_not_evidence() -> None:
    """NEW (d): a rule whose only satisfied rows are `absent_ok` rows does not fire, absent or present."""
    rule = Rule(
        rule_id="TEST-ABSENT-OK",
        fault_family=FaultFamily.NO_FAULT,
        description="absent_ok exclusion rows only",
        obd_evidence=[
            OBDEvidence(pid="ect_c", operator="lt", value=120.0, tier=EvidenceTier.GATING, absent_ok=True),
            OBDEvidence(pid="rpm", operator="lt", value=400.0, tier=EvidenceTier.GATING, absent_ok=True),
        ],
        competition_group="no_fault",
        passes_cases=["TEST"],
    )
    for pids in ({}, {"ect_c": 90.0}, {"ect_c": 90.0, "rpm": 300.0}):
        obs = _obs(pids)
        assert _score_rule(rule, obs) is None
        assert _prune_attribution(rule, obs) == ("missing_evidence", "no_evidence_satisfied")
