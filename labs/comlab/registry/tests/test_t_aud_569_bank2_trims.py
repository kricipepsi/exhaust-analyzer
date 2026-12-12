"""T-AUD-569: bank-2 fuel trims reach the registry and rule LC-001 reads them."""

from __future__ import annotations

import json
from pathlib import Path

from registry.integration_shim import (
    _GATED_LIVE_TRIMS,
    _PID_DISPATCH,
    _resolve_pid_from_payload,
)

_LEAN_CONDITION_FILE = Path(__file__).resolve().parent.parent / "rules" / "lean_condition.json"


def test_bank2_trims_dispatch_live_only_and_gated() -> None:
    assert _PID_DISPATCH["longft2"] == (("obd", "longft2"),)
    assert _PID_DISPATCH["shrtft2"] == (("obd", "shrtft2"),)
    assert "longft2" in _GATED_LIVE_TRIMS
    assert "shrtft2" in _GATED_LIVE_TRIMS


def test_lc001_has_one_row_per_bank2_trim() -> None:
    data = json.loads(_LEAN_CONDITION_FILE.read_text(encoding="utf-8"))
    rule = next(r for r in data["rules"] if r["rule_id"] == "LC-001")
    for pid in ("longft2", "shrtft2"):
        rows = [e for e in rule["obd_evidence"] if e["pid"] == pid]
        assert len(rows) == 1
        assert (rows[0]["operator"], rows[0]["value"]) == ("ge", 10.0)


def test_blocked_gate_drops_bank2_trim() -> None:
    blocked = {"obd_live_data": {"longft2": 26.0, "trim_analytics_gate": "ENGINE_COLD"}}
    valid = {"obd_live_data": {"longft2": 26.0, "trim_analytics_gate": "VALID"}}
    assert _resolve_pid_from_payload(blocked, "longft2") is None
    assert _resolve_pid_from_payload(valid, "longft2") == 26.0
