"""T-AUD-587: a long-term fuel trim at or past +/-10 % disqualifies NF-001; CF-002 is out of the C2 catalyst list.

Catalyst masking (CF-002): the catalyst works and cleans the tailpipe gas, and the elevated LTFT reveals an upstream
fault. On the base, NF-001 scored 0.93 on clean gas with LTFT 14 %, and the C2 failed-catalyst index check pruned
CF-002 (CASE-015, EXT-232, EXT-233).
Tags: NEW (a) and (f) fail on the base.
"""

from __future__ import annotations

import pytest

from registry.integration_shim import RegistryV2Router, _Observation, _score_rule

# Clean tailpipe gas, lambda 1.0: NF-001 scores 0.93 on the base.
_CLEAN = {"hc": 18.0, "co": 0.1, "co2": 15.0, "o2": 0.25, "nox": 20.0, "obd_lambda": 1.0}
# C2 active (stft_idle_pct present) and NORMAL: idle trim 18 % (not rich), catalyst index 0.2 (<= 0.75 passes).
_C2 = {**_CLEAN, "longft1": 14.0, "stft_idle_pct": 4.0, "ltft_idle_pct": 14.0, "catalyst_index_ratio": 0.2}


@pytest.fixture(scope="module")
def rules():
    router = RegistryV2Router()
    loaded = router.rules() if callable(router.rules) else router.rules
    return {r.rule_id: r for r in loaded}


def _obs(pids: dict, dtcs=()) -> _Observation:
    return _Observation(chemistry_state=None, dtcs=list(dtcs), dtc_routing_tags=[], obd_pids=dict(pids))


def test_nf001_disqualified_by_positive_ltft(rules) -> None:
    """NEW (a): NF-001 scored 0.93 on clean gas with LTFT +14 %."""
    assert _score_rule(rules["NF-001"], _obs({**_CLEAN, "longft1": 14.0})) is None


def test_nf001_disqualified_by_negative_ltft(rules) -> None:
    """(b): a negative trim past -10 % disqualifies too."""
    assert _score_rule(rules["NF-001"], _obs({**_CLEAN, "longft1": -12.0})) is None


def test_nf001_disqualified_at_ltft_edge(rules) -> None:
    """(c): exactly 10 % is at the edge and disqualifies."""
    assert _score_rule(rules["NF-001"], _obs({**_CLEAN, "longft1": 10.0})) is None


def test_nf001_disqualified_by_bank2_ltft(rules) -> None:
    """(d): bank 2 LTFT counts as well as bank 1."""
    assert _score_rule(rules["NF-001"], _obs({**_CLEAN, "longft2": 14.0})) is None


def test_nf001_kept_without_trim_or_with_small_trim(rules) -> None:
    """(e): a missing trim never disqualifies, and a trim under 10 % does not."""
    assert _score_rule(rules["NF-001"], _obs(_CLEAN)) is not None
    assert _score_rule(rules["NF-001"], _obs({**_CLEAN, "longft1": 6.9})) is not None


def test_cf002_not_pruned_by_c2_catalyst_index(rules) -> None:
    """NEW (f): CF-002 (masking) needs a working catalyst, so the C2 failed-catalyst check must not prune it."""
    assert _score_rule(rules["CF-002"], _obs(_C2)) is not None


def test_cf001_still_pruned_by_c2_catalyst_index(rules) -> None:
    """(g) PIN: CF-001 (failed catalyst) is still pruned when the C2 index says the catalyst passes."""
    assert _score_rule(rules["CF-001"], _obs(_C2)) is None
