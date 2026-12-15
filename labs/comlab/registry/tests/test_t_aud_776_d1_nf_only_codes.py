"""T-AUD-815 (T-AUD-776 D1, twin D2): NF-001 and NF-002 gate on `only_codes`, so an unlisted confirmed DTC blocks them.

On the base, NF-001 excluded only 19 listed codes: it scored 0.93 with P0507 or P0305 confirmed. NF-002 matched
`any_match [P0171]` only: it scored 0.96 with P0171+P0301+P0420 confirmed.
`only_codes` is satisfied when every confirmed DTC is in the row's list (an empty list means no confirmed DTC).
Tags: NEW (a), (c) and (e) fail on the base. Mutant: `only_codes` evaluated as `any_match` fails (b).
"""

from __future__ import annotations

import pytest

from registry.integration_shim import (
    RegistryV2Router,
    _has_own_strong_evidence,
    _Observation,
    _score_rule,
    _strict_support,
)
from registry.schema_v2 import ChemistryState, DTCEvidence, EvidenceTier, FaultFamily, OBDEvidence, Rule

# Clean tailpipe gas, lambda 1.0: passes every NF-001 and NF-002 GATING OBD row.
_CLEAN = {"hc": 18.0, "co": 0.1, "co2": 15.0, "o2": 0.25, "nox": 20.0, "obd_lambda": 1.0}


@pytest.fixture(scope="module")
def rules():
    router = RegistryV2Router()
    loaded = router.rules() if callable(router.rules) else router.rules
    return {r.rule_id: r for r in loaded}


def _obs(pids: dict, dtcs=(), chemistry_state=None) -> _Observation:
    return _Observation(chemistry_state=chemistry_state, dtcs=list(dtcs), dtc_routing_tags=[], obd_pids=dict(pids))


def test_a_nf001_blocked_by_unlisted_confirmed_dtc(rules) -> None:
    """NEW (a): P0507 confirmed (not in the old 19-code list) does not score NF-001."""
    assert _score_rule(rules["NF-001"], _obs(_CLEAN, ["P0507"])) is None


def test_b_nf001_fires_without_dtc_on_clean_gas(rules) -> None:
    """(b): no confirmed DTC and clean gas score NF-001."""
    assert _score_rule(rules["NF-001"], _obs(_CLEAN)) is not None


def test_c_nf002_blocked_by_second_confirmed_dtc(rules) -> None:
    """NEW (c): P0171 with P0301 is not a lone lean-history code, so NF-002 does not score."""
    assert _score_rule(rules["NF-002"], _obs(_CLEAN, ["P0171", "P0301"])) is None


def test_d_nf002_fires_on_lone_p0171_with_clean_gas(rules) -> None:
    """(d): P0171 alone with clean gas scores NF-002."""
    assert _score_rule(rules["NF-002"], _obs(_CLEAN, ["P0171"])) is not None


def _only_codes_rule(*obd: OBDEvidence) -> Rule:
    return Rule(
        rule_id="TEST-ONLY-CODES",
        fault_family=FaultFamily.NO_FAULT,
        description="only_codes exclusion row with optional OBD rows",
        obd_evidence=list(obd),
        dtc_evidence=[DTCEvidence(dtc_codes=[], strategy="only_codes", tier=EvidenceTier.SUGGESTIVE)],
        competition_group="no_fault",
        passes_cases=["TEST"],
    )


def test_e_only_codes_is_not_positive_evidence() -> None:
    """NEW (e): a satisfied `only_codes` row is an exclusion, like `none_present`, never evidence for the fault."""
    rule = _only_codes_rule()
    obs = _obs({})
    assert not _has_own_strong_evidence(rule, obs)
    # Firing predicate (b): the satisfied only_codes row alone does not make the rule fire.
    assert _score_rule(rule, obs) is None
    # Strict support on healthy chemistry: one OBD row plus the only_codes row is one supporting row, not two.
    hc = OBDEvidence(pid="hc", operator="le", value=50.0, tier=EvidenceTier.SUGGESTIVE)
    assert not _strict_support(_only_codes_rule(hc), _obs(_CLEAN, chemistry_state=ChemistryState.NORMAL_OPERATION))


def test_empty_dtc_codes_allowed_only_for_only_codes() -> None:
    """R1: an empty `dtc_codes` list is valid for `only_codes` and still rejected for every other strategy."""
    assert DTCEvidence(dtc_codes=[], strategy="only_codes").dtc_codes == []
    for strategy in ("any_match", "all_match", "none_present"):
        with pytest.raises(ValueError):
            DTCEvidence(dtc_codes=[], strategy=strategy)
