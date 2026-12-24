"""T-AUD-1091: low CO2 alone is no evidence of a dead catalyst.

CF-001 scored 0.901 on its CO2 <= 14 % row alone, so plain rich gas read as a catalyst failure. Rich, lean and misfire
gas all lower CO2. Ruling: CF-001 needs a DEFINITIVE row, a P0420/P0430 code, its NOx row or a failing C2 index.
Tags: NEW fails on the base.
"""

from __future__ import annotations

import pytest

from registry.integration_shim import RegistryV2Router, _Observation, _score_rule
from registry.schema_v2 import ChemistryState


@pytest.fixture(scope="module")
def cf001():
    router = RegistryV2Router()
    loaded = router.rules() if callable(router.rules) else router.rules
    return {r.rule_id: r for r in loaded}["CF-001"]


def _obs(pids: dict, dtcs=(), pending=(), state=None) -> _Observation:
    return _Observation(
        chemistry_state=state, dtcs=list(dtcs), pending_dtcs=list(pending), dtc_routing_tags=[], obd_pids=dict(pids)
    )


@pytest.mark.parametrize("pids", [{"co2": 14.0}, {"co2": 10.0, "nox": 249.0}])
def test_low_co2_alone_does_not_fire(cf001, pids) -> None:
    """NEW: both readings scored 0.901 on the base."""
    assert _score_rule(cf001, _obs(pids)) is None


def test_nox_row_fires(cf001) -> None:
    """PIN: NOx at the row threshold is failed reduction, with or without low CO2."""
    assert _score_rule(cf001, _obs({"co2": 15.5, "nox": 250.0})) == pytest.approx(0.901)
    assert _score_rule(cf001, _obs({"co2": 14.0, "nox": 250.0})) == pytest.approx(0.951)


@pytest.mark.parametrize(
    ("extra", "score"),
    [
        ({"dtcs": ["P0420"]}, 0.951),
        ({"pending": ["P0430"]}, 0.901),
        ({"state": ChemistryState.CATALYST_OVERWHELMED}, 1.0),
    ],
)
def test_own_evidence_keeps_the_co2_reading(cf001, extra, score) -> None:
    """PIN: a catalyst code or the DEFINITIVE chemistry row still fires the rule on low-CO2 gas, at the base score."""
    assert _score_rule(cf001, _obs({"co2": 13.0}, **extra)) == pytest.approx(score)


def test_failing_catalyst_index_still_boosts(cf001) -> None:
    """PIN: a failing C2 index is catalyst evidence of its own."""
    assert _score_rule(cf001, _obs({"co2": 13.0, "catalyst_index_ratio": 0.9})) == pytest.approx(0.951)  # T-AUD-1096: base weight + boost
