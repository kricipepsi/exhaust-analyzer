"""T-AUD-588: a rich-side gaslab lambda_chem (below 0.98, rich of the healthy window 0.98-1.02) blocks the lean override boost.

CASE-020, EXT-211 and EXT-212 read CO 1.8-2.0 % and lambda_chem near 0.93, yet a C4 PERSIST_LEAN signal pack boosted
LC-002 to 1.0 over MF-001. Ruling: the C5 lean block and the C4 PERSIST_LEAN branch boost LC/VL rules only when
lambda_chem is absent or at/above 0.98. T-AUD-1085: otherwise the rule does not fire at all (it kept its raw score).
Tags: NEW (a) and (b) fail on the base.
"""

from __future__ import annotations

import pytest

from registry.integration_shim import RegistryV2Router, _Observation, _score_rule

# C4 PERSIST_LEAN signal pack.
_C4 = {
    "stft_idle_pct": 5.5,
    "stft_2500_pct": 3.0,
    "co2_idle_pct": 14.2,
    "tailpipe_o2_elevation_pct": 0.1,
    "propane_trim_shift_pct": -25.7,
    "longft1": 12.0,
}
# C5 VACUUM_LEAK_TRIM_PATTERN signal pack.
_C5 = {"stft_idle_pct": 4.8, "ltft_idle_pct": 13.8, "stft_2500_pct": 1.0, "ltft_2500_pct": 1.0, "longft1": 12.0}
# CASE-020 measured lambda_chem 0.932; the rich-side edge is lambda < 0.98 (OBD triage rich branch; T-AUD-660).
_RICH = {"lambda_chem": 0.93}
_EDGE = {"lambda_chem": 0.98}


@pytest.fixture(scope="module")
def rules():
    router = RegistryV2Router()
    loaded = router.rules() if callable(router.rules) else router.rules
    return {r.rule_id: r for r in loaded}


def _obs(pids: dict, dtcs=()) -> _Observation:
    return _Observation(chemistry_state=None, dtcs=list(dtcs), dtc_routing_tags=[], obd_pids=dict(pids))


def test_c4_persist_lean_no_boost_on_rich_side(rules) -> None:
    """NEW (a): LC-002 was boosted to 1.0 under C4 PERSIST_LEAN with lambda_chem 0.93."""
    assert _score_rule(rules["LC-002"], _obs({**_C4, **_RICH})) is None


def test_c5_lean_no_boost_on_rich_side(rules) -> None:
    """NEW (b): VL-003 was boosted to 0.95 under C5 VACUUM_LEAK_TRIM_PATTERN with lambda_chem 0.93."""
    assert _score_rule(rules["VL-003"], _obs({**_C5, **_RICH})) is None


def test_c4_boost_kept_at_rich_edge(rules) -> None:
    """(c): lambda_chem exactly 0.98 is not rich, so the boost stays."""
    assert _score_rule(rules["LC-002"], _obs({**_C4, **_EDGE})) == pytest.approx(1.0)


def test_c4_boost_kept_without_lambda_chem(rules) -> None:
    """(d): a missing lambda_chem never blocks the boost."""
    assert _score_rule(rules["LC-002"], _obs(_C4)) == pytest.approx(1.0)


def test_rich_side_blocks_raw_score(rules) -> None:
    """(e): T-AUD-1085 replaced the raw score 0.9: a lean rule does not fire on rich gas."""
    assert _score_rule(rules["LC-001"], _obs({**_C4, **_RICH})) is None


def test_c5_boost_kept_at_stoichiometric(rules) -> None:
    """(f) PIN: lambda_chem 1.0 with passing OBD GATING map_kpa keeps the C5 boost (T-AUD-1055 re-pin)."""
    assert _score_rule(rules["VL-003"], _obs({**_C5, "lambda_chem": 1.0, "map_kpa": 85.0})) == pytest.approx(0.95)


def test_c5_boost_blocked_when_obd_gating_pid_missing(rules) -> None:
    """T-AUD-1055 NEW (b): C5 with no map_kpa does not boost VL-003 (OBD GATING map_kpa gt 80.0)."""
    assert _score_rule(rules["VL-003"], _obs({**_C5, "lambda_chem": 1.0})) is None


def test_c5_boost_blocked_when_obd_gating_pid_fails(rules) -> None:
    """T-AUD-1055 NEW (c): C5 with map_kpa 79.0 (<= 80.0) does not boost VL-003."""
    assert _score_rule(rules["VL-003"], _obs({**_C5, "map_kpa": 79.0})) is None


def test_c5_boost_kept_for_rule_without_obd_gating(rules) -> None:
    """T-AUD-1055 PIN (d): C5 alone keeps the boost for VL-001 (no OBD GATING rows)."""
    assert _score_rule(rules["VL-001"], _obs(_C5)) == pytest.approx(0.9)
