"""T-AUD-590: on clean gas a single SUGGESTIVE row names no fault, and VL-001 needs its lean chemistry.

FLAT_CAMSHAFT gas is the healthy window ("no change / slight decrease"), so the T-COMA-6 strict-support test now
applies to it as to NORMAL_OPERATION. VL-001's LEAN_MIXTURE row is GATING: on clean gas it fired on trims alone.
Tags: NEW (a) and (c) fail on the base; M1 (R1 reverted) fails (a) and (b); M2 (R2 reverted) fails (c).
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


def test_vl001_needs_lean_chemistry(rules) -> None:
    """NEW (c): VL-001 on NORMAL_OPERATION gas with elevated trims fails its LEAN_MIXTURE gate."""
    obs = _obs(ChemistryState.NORMAL_OPERATION, {"longft1": 15.0, "shrtft1": 5.0})
    assert _score_rule(rules["VL-001"], obs) is None


def test_vl001_fires_on_lean_chemistry(rules) -> None:
    """PIN (d): with the lean gate satisfied VL-001 keeps its base score."""
    obs = _obs(ChemistryState.LEAN_MIXTURE, {"longft1": 15.0})
    assert _score_rule(rules["VL-001"], obs) == pytest.approx(0.85)


def test_cf002_flat_cam_two_rows_fires(rules) -> None:
    """PIN (e): CF-002 on FLAT_CAMSHAFT gas with two satisfied rows has enough support."""
    obs = _obs(ChemistryState.FLAT_CAMSHAFT, {"longft1": 14.0, "hc": 30.0})
    assert _score_rule(rules["CF-002"], obs) == pytest.approx(0.8)
