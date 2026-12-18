"""Unit tests for T-AUD-891: retire dead trim_analytics_suspect producer and unused _o2_mode binding."""
from __future__ import annotations

import ast
import inspect
import textwrap
from typing import Any

import pytest

from obdlab import OBDLivePayload, SensorSignalTranslator
from obdlab.core.exceptions import SemanticConsistencyError
from obdlab.core.semantic_consistency_checker import SemanticConsistencyChecker
from obdlab.schemas.vocabulary import FuelSystemStatus, TrimAnalyticsGate


def _warm_ol_fault_pids() -> dict[str, Any]:
    return {
        "engine_rpm": 800,
        "coolant_temp_c": 90.0,
        "shrtft1": 2.0,
        "longft1": 1.0,
        "pid_oxygen_sensor_volts": 0.45,
        "fuel_system_status": FuelSystemStatus.OL_FAULT,
    }


def test_warm_ol_fault_has_no_trim_analytics_suspect_key() -> None:
    """Decisive (Option B): warm OL_FAULT emits no trim_analytics_suspect key and _closed_loop_gate is retired."""
    result = SemanticConsistencyChecker().evaluate(_warm_ol_fault_pids(), None)

    assert "trim_analytics_suspect" not in result
    assert result["engine_warmed"] is True
    assert result["rpm_state_bucket_override"] is None
    assert result["gates_passed"] == [
        "Physics_Gate_1",
        "Physics_Gate_2",
        "Physics_Gate_4",
    ]
    assert not hasattr(SemanticConsistencyChecker, "_closed_loop_gate")


@pytest.mark.parametrize(
    ("case_name", "coolant_temp_c", "fuel_status"),
    [
        ("warm_ol_drive", 90.0, FuelSystemStatus.OL_DRIVE),
        ("warm_cl", 90.0, FuelSystemStatus.CL),
        ("warm_absent_fuel_status", 90.0, None),
        ("cold_ol", 40.0, FuelSystemStatus.OL),
    ],
    ids=["warm_ol_drive", "warm_cl", "warm_absent_fuel_status", "cold_ol"],
)
def test_boundary_inputs_never_emit_trim_analytics_suspect(
    case_name: str,
    coolant_temp_c: float,
    fuel_status: FuelSystemStatus | None,
) -> None:
    """Boundary fuel/temperature inputs never emit the retired trim_analytics_suspect key."""
    pids: dict[str, Any] = {
        "engine_rpm": 800,
        "coolant_temp_c": coolant_temp_c,
        "shrtft1": 2.0,
        "longft1": 1.0,
    }
    if fuel_status is not None:
        pids["fuel_system_status"] = fuel_status

    result = SemanticConsistencyChecker().evaluate(pids, None)

    assert "trim_analytics_suspect" not in result, case_name


def test_warm_ol_fault_translator_emits_open_loop_gate_without_suspect_field() -> None:
    """Warm OL_FAULT reaches OBDLivePayload via trim_analytics_gate=OPEN_LOOP with no suspect field."""
    payload = SensorSignalTranslator().translate(_warm_ol_fault_pids())

    assert isinstance(payload, OBDLivePayload)
    assert payload.trim_analytics_gate == TrimAnalyticsGate.OPEN_LOOP
    assert payload.fuel_system_status == FuelSystemStatus.OL_FAULT
    assert payload.engine_warmed is True
    assert "trim_analytics_suspect" not in OBDLivePayload.model_fields


def test_physics_gate_2_still_raises_on_warm_ol() -> None:
    """Guard (T-AUD-746): Physics_Gate_2 still raises SemanticConsistencyError on warm OL."""
    pids_warm_ol = {**_warm_ol_fault_pids(), "fuel_system_status": FuelSystemStatus.OL}

    with pytest.raises(SemanticConsistencyError, match="Physics_Gate_2"):
        SensorSignalTranslator().translate(pids_warm_ol)


def test_translate_has_no_unused_o2_mode_binding() -> None:
    """SensorSignalTranslator.translate uses _ instead of unused _o2_mode binding."""
    source = textwrap.dedent(inspect.getsource(SensorSignalTranslator.translate))
    tree = ast.parse(source)
    assigned_names = {
        node.id
        for node in ast.walk(tree)
        if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store)
    }

    assert "_o2_mode" not in assigned_names
