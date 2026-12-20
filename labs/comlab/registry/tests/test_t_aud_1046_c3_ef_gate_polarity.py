"""T-AUD-1046: C3 Scenario-1 control-reference gates boost only their named EF rule."""

from __future__ import annotations

import pytest
from registry import integration_shim as shim
from registry.schema_v2 import Rule


def _ef_rules() -> dict[str, Rule]:
    return {r.rule_id: r for r in shim.RegistryV2Router().rules if r.rule_id in ("EF-001", "EF-002", "EF-003")}


def _obs(**pids: float) -> shim._Observation:
    return shim._Observation(
        chemistry_state=None,
        dtcs=[],
        obd_pids={k: pids.get(k) for k in shim._PID_DISPATCH},
    )


def test_c3_koeo_map_baro_delta_boosts_only_ef_002() -> None:
    """(a) KOEO MAP-baro delta gate names EF-002 (rich bias) only."""
    rules = _ef_rules()
    obs = _obs(koeo_map_baro_delta_kpa=6.0)

    assert shim._score_rule(rules["EF-002"], obs) == pytest.approx(0.9)
    assert shim._score_rule(rules["EF-001"], obs) is None
    assert shim._score_rule(rules["EF-003"], obs) is None


def test_c3_dlc_signal_ground_drop_boosts_only_ef_001() -> None:
    """(b) DLC signal-ground drop gate names EF-001 (lean bias) only."""
    rules = _ef_rules()
    obs = _obs(dlc_signal_ground_drop_v=0.25)

    assert shim._score_rule(rules["EF-001"], obs) == pytest.approx(0.9)
    assert shim._score_rule(rules["EF-002"], obs) is None
    assert shim._score_rule(rules["EF-003"], obs) is None


def test_c3_processor_gate_boosts_only_ef_003() -> None:
    """(c) Processor gate names EF-003 only."""
    rules = _ef_rules()
    obs = _obs(bidirectional_fuel_response_ok_bool=0.0, module_voltage_loaded_v=10.5)

    assert shim._score_rule(rules["EF-003"], obs) == pytest.approx(0.85)
    assert shim._score_rule(rules["EF-001"], obs) is None
    assert shim._score_rule(rules["EF-002"], obs) is None


def test_c3_route_case_koeo_map_baro_delta_returns_ef_002() -> None:
    """(d) Routing a KOEO MAP-baro delta case selects EF-002, not EF-001."""
    result = shim.RegistryV2Router().route_case({"obd_live_data": {"koeo_map_baro_delta_kpa": 6.0}})
    assert result["fault_id"] == "EF-002"
