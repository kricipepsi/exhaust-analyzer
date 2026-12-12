"""T-AUD-583: under a C3 reference fault, MF-001/CF-001 need their own DEFINITIVE or positive DTC row.

A DLC signal-ground drop above 0.20 V is a C3 CONTROL_REFERENCE_FAULT. MF-001 still won on its two SUGGESTIVE gas rows
(HC >= 200 ppm, O2 >= 1.5 %): 0.951 on the base (T-AUD-572 variant G). Ruling: inside the C3 block, MF-001 and CF-001
fire only when T-AUD-568's ``_has_own_strong_evidence`` holds.
Tags: NEW (a) fails on the base.
"""

from __future__ import annotations

import pytest

from registry.integration_shim import RegistryV2Router, _Observation, _score_rule

# MF-001's two SUGGESTIVE gas rows, exactly at their thresholds (misfire.json: hc ge 200, o2 ge 1.5).
_WEAK_GAS = {"hc": 200.0, "o2": 1.5}
# C3 CONTROL_REFERENCE_FAULT: a 0.25 V DLC signal-ground drop (C3 gate: > 0.20 V).
_C3_REF = {**_WEAK_GAS, "dlc_signal_ground_drop_v": 0.25}


@pytest.fixture(scope="module")
def rules():
    router = RegistryV2Router()
    loaded = router.rules() if callable(router.rules) else router.rules
    return {r.rule_id: r for r in loaded}


def _obs(pids: dict, dtcs=()) -> _Observation:
    return _Observation(chemistry_state=None, dtcs=list(dtcs), dtc_routing_tags=[], obd_pids=dict(pids))


def test_c3_reference_fault_prunes_mf001_on_suggestive_gas_only(rules) -> None:
    """NEW (a): MF-001 scored 0.951 on two SUGGESTIVE gas rows under a C3 reference fault."""
    assert _score_rule(rules["MF-001"], _obs(_C3_REF)) is None


def test_c3_reference_fault_keeps_mf001_with_misfire_dtc(rules) -> None:
    """(b): a P0300-P0312 DTC is MF-001's own confirmation, so it still fires under a C3 reference fault."""
    assert _score_rule(rules["MF-001"], _obs(_C3_REF, ["P0300"])) is not None


def test_no_c3_keeps_mf001_on_suggestive_gas(rules) -> None:
    """(c): without the ground drop C3 is quiet, and the guard does not apply."""
    assert _score_rule(rules["MF-001"], _obs(_WEAK_GAS)) is not None
