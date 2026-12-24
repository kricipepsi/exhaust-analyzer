"""T-AUD-1095: MF-001 (ignition misfire) needs high HC and high O2 together, its own code, or gross HC.

HC >= 200 ppm alone scored MF-001 0.901, so rich gas and a car without a catalyst read "ignition misfire".
Tags: NEW fails on the base.
"""

from __future__ import annotations

import pytest

from registry.integration_shim import RegistryV2Router, _Observation, _score_rule


@pytest.fixture(scope="module")
def mf001():
    router = RegistryV2Router()
    loaded = router.rules() if callable(router.rules) else router.rules
    return {r.rule_id: r for r in loaded}["MF-001"]


def _score(rule, dtcs=(), pending=(), **pids):
    return _score_rule(
        rule,
        _Observation(
            chemistry_state=None, dtcs=list(dtcs), pending_dtcs=list(pending), dtc_routing_tags=[], obd_pids=pids
        ),
    )


@pytest.mark.parametrize(
    "gas",
    [{"hc": 210.0, "o2": 0.3}, {"hc": 999.0, "o2": 1.49}, {"hc": 199.0, "o2": 3.0}, {"hc": 500.0}, {"o2": 3.0}],
)
def test_one_high_gas_is_no_misfire(mf001, gas) -> None:
    """NEW: high HC alone or high O2 alone does not fire MF-001; an absent gas is not a high gas."""
    assert _score(mf001, **gas) is None


def test_both_gases_high_fire(mf001) -> None:
    """PIN: HC and O2 exactly at their rows."""
    assert _score(mf001, hc=200.0, o2=1.5) == pytest.approx(0.951)


@pytest.mark.parametrize("gas", [{"hc": 1000.0, "o2": 1.2}, {"hc": 1800.0}])
def test_gross_hc_fires_alone(mf001, gas) -> None:
    """PIN: HC at the gross-misfire floor fires with low or absent O2."""
    assert _score(mf001, **gas) == pytest.approx(0.901)


def test_misfire_code_fires_without_o2(mf001) -> None:
    """PIN: a stored or pending P0300 is the rule's own evidence."""
    assert _score(mf001, ["P0300"], hc=210.0, o2=0.3) == pytest.approx(0.951)
    assert _score(mf001, pending=["P0301"], hc=210.0, o2=0.3) == pytest.approx(0.901)
