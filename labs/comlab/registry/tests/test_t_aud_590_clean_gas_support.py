"""T-AUD-590: on clean gas a single SUGGESTIVE row names no fault.

FLAT_CAMSHAFT gas is the healthy window ("no change / slight decrease"), so the T-COMA-6 strict-support test now
applies to it as to NORMAL_OPERATION. T-AUD-1318 deleted VL-001 and its
cases (c) and (d).
Tags: NEW (a) fails on the base; M1 (R1 reverted) fails (a) and (b).
"""

from __future__ import annotations

import pytest

from registry.integration_shim import RegistryV2Router, _Observation, _score_rule
from registry.schema_v2 import ChemistryState


@pytest.fixture(scope="module")
def rules():
    router = RegistryV2Router()
    loaded = router.rules() if callable(router.rules) else router.rules
    return {r.rule_id: r for r in loaded}


def _obs(state: ChemistryState, pids: dict) -> _Observation:
    return _Observation(chemistry_state=state, dtcs=[], dtc_routing_tags=[], obd_pids=dict(pids))


# A trim alone on flat-cam gas (EL-001 and LC-001 scored 0.901 and 0.9 on the base).
_FLAT_CAM_TRIM = {"longft1": 14.0}


def test_el001_flat_cam_trim_alone_does_not_fire(rules) -> None:
    """NEW (a): one SUGGESTIVE trim row on FLAT_CAMSHAFT gas is not enough support."""
    assert _score_rule(rules["EL-001"], _obs(ChemistryState.FLAT_CAMSHAFT, _FLAT_CAM_TRIM)) is None


def test_lc001_flat_cam_trim_alone_does_not_fire(rules) -> None:
    """(b): LC-001 on the (a) observation is not supported either."""
    assert _score_rule(rules["LC-001"], _obs(ChemistryState.FLAT_CAMSHAFT, _FLAT_CAM_TRIM)) is None


def test_cf002_flat_cam_two_rows_fires(rules) -> None:
    """PIN (e): CF-002 on FLAT_CAMSHAFT gas with two satisfied rows has enough support."""
    obs = _obs(ChemistryState.FLAT_CAMSHAFT, {"longft1": 14.0, "hc": 30.0})
    assert _score_rule(rules["CF-002"], obs) == pytest.approx(0.8)
