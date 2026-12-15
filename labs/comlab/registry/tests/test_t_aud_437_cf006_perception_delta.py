"""Targeted tests for T-AUD-437 (NEW/PIN): CF-006 lambda_perception_delta OBD evidence."""
from __future__ import annotations

import json
import pathlib

from registry.integration_shim import _Observation, _check_obd_evidence
from registry.schema_v2 import RuleSet

RULES_DIR = pathlib.Path(__file__).resolve().parent.parent / "rules"
CATALYST_FAILURE_FILE = RULES_DIR / "catalyst_failure.json"


def _load_cf006():
    data = json.loads(CATALYST_FAILURE_FILE.read_text())
    rs = RuleSet.model_validate(data)
    return next(rule for rule in rs.rules if rule.rule_id == "CF-006")


def test_cf006_has_no_obd_lambda_row():
    """NEW: no CF-006 obd_evidence row has pid == 'obd_lambda'."""
    cf006 = _load_cf006()
    assert all(ev.pid != "obd_lambda" for ev in cf006.obd_evidence)


def test_cf006_fires_on_positive_delta():
    """NEW: some CF-006 obd_evidence row fires on lambda_perception_delta == 0.10."""
    cf006 = _load_cf006()
    obs = _Observation(obd_pids={"lambda_perception_delta": 0.10})
    assert any(_check_obd_evidence(ev, obs) for ev in cf006.obd_evidence)


def test_cf006_fires_on_negative_delta():
    """NEW: some CF-006 obd_evidence row fires on lambda_perception_delta == -0.10."""
    cf006 = _load_cf006()
    obs = _Observation(obd_pids={"lambda_perception_delta": -0.10})
    assert any(_check_obd_evidence(ev, obs) for ev in cf006.obd_evidence)


def test_cf006_small_delta_does_not_fire():
    """PIN: no CF-006 obd_evidence row fires on lambda_perception_delta == 0.05."""
    cf006 = _load_cf006()
    obs = _Observation(obd_pids={"lambda_perception_delta": 0.05})
    assert not any(_check_obd_evidence(ev, obs) for ev in cf006.obd_evidence)
