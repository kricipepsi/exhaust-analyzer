"""T-AUD-1112: high NOx on lean gas is no evidence of a dead catalyst (CF-001).

A three-way catalyst cannot reduce NOx in lean gas; NOx 1200 ppm at lambda 1.036 scored CF-001 0.95.
Tags: NEW fails on the base, PIN passes on both.
"""

from __future__ import annotations

import pytest

from registry.integration_shim import RegistryV2Router, _Observation, _score_rule


@pytest.fixture(scope="module")
def rule():
    return next(r for r in RegistryV2Router().rules if r.rule_id == "CF-001")


def _score(rule, lam, dtcs=(), state=None):
    pids = {"nox": 1200.0, "co2": 12.8} | ({} if lam is None else {"lambda_chem": lam})
    return _score_rule(rule, _Observation(chemistry_state=state, dtcs=list(dtcs), dtc_routing_tags=[], obd_pids=pids))


def test_nox_on_lean_gas_is_no_catalyst_evidence(rule) -> None:
    """NEW: above lambda 1.02 CF-001 does not fire on NOx."""
    assert _score(rule, 1.021) is None


@pytest.mark.parametrize("lam", [1.02, 1.0, None])
def test_nox_still_counts_without_lean_gas(rule, lam) -> None:
    """PIN: at or below 1.02, or with no lambda, NOx past the catalyst still speaks (T-AUD-1091)."""
    assert _score(rule, lam) is not None


def test_own_evidence_still_fires_on_lean_gas(rule) -> None:
    """PIN: P0420 or the CATALYST_OVERWHELMED gas state still names the catalyst on lean gas."""
    assert _score(rule, 1.05, dtcs=["P0420"]) is not None
    assert _score(rule, 1.05, state="CATALYST_OVERWHELMED") is not None
