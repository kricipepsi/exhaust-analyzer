"""T-AUD-568: under decisive C6, MF-001/CF-001 need their own DEFINITIVE or positive DTC row.

A lazy O2 sensor (Mode 06 response margin <= 10 %) is decisive C6 evidence. MF-001 still won on its two SUGGESTIVE gas
rows (HC >= 200 ppm, O2 >= 1.5 %): 0.951 against SF-001/SF-002 at 0.95 on CASE-045 and CASE-048 (T-AUD-561 survey).
Ruling: inside the C6 block, MF-001 and CF-001 fire only with a satisfied DEFINITIVE row or any_match/all_match DTC row.
Tags: NEW (a) fails on the base.
"""

from __future__ import annotations

import pytest

from registry.integration_shim import RegistryV2Router, _Observation, _score_rule

# MF-001's two SUGGESTIVE gas rows, exactly at their thresholds (misfire.json: hc ge 200, o2 ge 1.5).
_WEAK_GAS = {"hc": 200.0, "o2": 1.5}
# C6 O2_LAZY_OR_BIASED: Mode 06 O2 response margin <= 10 % (CASE-048 measured 3.2).
_C6_LAZY = {**_WEAK_GAS, "mode06_o2_response_margin_pct": 3.2}


@pytest.fixture(scope="module")
def rules():
    router = RegistryV2Router()
    loaded = router.rules() if callable(router.rules) else router.rules
    return {r.rule_id: r for r in loaded}


def _obs(pids: dict, dtcs=()) -> _Observation:
    return _Observation(chemistry_state=None, dtcs=list(dtcs), dtc_routing_tags=[], obd_pids=dict(pids))


def test_c6_decisive_prunes_mf001_on_suggestive_gas_only(rules) -> None:
    """NEW (a): MF-001 scored 0.951 on two SUGGESTIVE gas rows under a decisive lazy O2 sensor."""
    assert _score_rule(rules["MF-001"], _obs(_C6_LAZY)) is None


def test_c6_decisive_keeps_mf001_with_misfire_dtc(rules) -> None:
    """(b): a P0300-P0312 DTC is MF-001's own confirmation, so it still fires under decisive C6."""
    assert _score_rule(rules["MF-001"], _obs(_C6_LAZY, ["P0300"])) is not None


def test_no_c6_keeps_mf001_on_suggestive_gas(rules) -> None:
    """(c): without the Mode 06 margin C6 is not decisive, and the guard does not apply."""
    assert _score_rule(rules["MF-001"], _obs(_WEAK_GAS)) is not None
