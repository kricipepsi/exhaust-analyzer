"""T-AUD-1092: a total trim (STFT + LTFT) at or past +/-15 % contradicts a healthy verdict.

Clean gas with a live STFT of -15 % scored NF-001 0.93: the guard read the long-term trims only. A catalyst cleans the
tailpipe gas, so the trims are the only sign that the ECU compensates a fault.
Tags: NEW fails on the base.
"""

from __future__ import annotations

import pytest

from registry.integration_shim import RegistryV2Router, _Observation, _score_rule

_CLEAN = {"hc": 18.0, "co": 0.1, "co2": 15.0, "o2": 0.25, "nox": 20.0, "obd_lambda": 1.0}
_PAIRS = [("shrtft1", "longft1"), ("shrtft2", "longft2"), ("stft_idle_pct", "ltft_idle_pct")]


@pytest.fixture(scope="module")
def nf001():
    router = RegistryV2Router()
    loaded = router.rules() if callable(router.rules) else router.rules
    return {r.rule_id: r for r in loaded}["NF-001"]


def _score(rule, pids: dict):
    return _score_rule(rule, _Observation(chemistry_state=None, dtcs=[], dtc_routing_tags=[], obd_pids={**_CLEAN, **pids}))


@pytest.mark.parametrize(("stft", "ltft"), _PAIRS)
@pytest.mark.parametrize(("s", "lt"), [(-15.0, 0.0), (15.0, 0.0), (-8.0, -7.0), (8.0, 7.0)])
def test_total_trim_at_the_edge_blocks_healthy(nf001, stft, ltft, s, lt) -> None:
    """NEW: each trim pair blocks NF-001 at a total of 15 %, in both directions."""
    assert _score(nf001, {stft: s, ltft: lt}) is None


def test_idle_long_term_trim_blocks_healthy(nf001) -> None:
    """NEW: the workshop idle LTFT counts like the live LTFT, at 10 %, with no total."""
    assert _score(nf001, {"ltft_idle_pct": -10.0}) is None


@pytest.mark.parametrize(("stft", "ltft"), _PAIRS)
@pytest.mark.parametrize(("s", "lt"), [(-14.9, 0.0), (10.0, 0.0), (12.0, -9.0), (-20.0, 9.0)])
def test_trim_swing_keeps_healthy(nf001, stft, ltft, s, lt) -> None:
    """PIN: a short-term swing below the total edge, or one that the long-term trim offsets, stays healthy."""
    assert _score(nf001, {stft: s, ltft: lt}) == pytest.approx(0.93)


def test_absent_half_gives_no_total(nf001) -> None:
    """PIN: a short-term trim alone is no total."""
    assert _score(nf001, {"shrtft1": -20.0}) == pytest.approx(0.93)
