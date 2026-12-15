"""Regression tests for T-AUD-694 (F-C3-13 misfire tag + F-C3-17 DTC regex).

- F-C3-13: CYLINDER_FLUID_MISFIRE is emitted only with coolant evidence;
  closed-loop P0300-P0309 without coolant data get MISFIRE_HISTORY only.
- F-C3-17: DTC_REGEX uses whole-string matching so 'P0171\\n' is rejected
  while 'P0171' is accepted.
"""

from __future__ import annotations

import pytest
from pydantic import ValidationError

from dtclab.core.data_fusion_sanitizer import DataFusionSanitizer
from dtclab.core.dtc_ingestion_gate import DTCFormatError, validate_dtc_list
from dtclab.core.freeze_frame_extractor import (
    evaluate_coolant_dtc_context,
    extract_freeze_frame,
)
from dtclab.schemas.payload import DTCLabPayload
from dtclab.schemas.vocabulary import (
    DTCRoutingTag,
    FuelSystemStatus,
    HistoricalFaultContext,
)


def _closed_loop_ff() -> dict[str, object]:
    """Minimal valid 12-PID freeze frame in closed loop with no coolant fault."""
    return {
        "calculated_load_pct": 20.0,
        "engine_rpm": 800,
        "coolant_temp_c": 90.0,
        "short_term_ft1": 1.0,
        "long_term_ft1": 2.0,
        "manifold_pressure_kpa": 35.0,
        "vehicle_speed_kmh": 0,
        "ignition_advance_deg": 10.0,
        "intake_air_temp_c": 25.0,
        "maf_gps": 3.0,
        "throttle_pos_pct": 0.0,
        "fuel_system_status": "CL",
    }


def test_f_c3_13_evaluate_coolant_dtc_context_requires_coolant_evidence() -> None:
    """Closed-loop P030x without coolant evidence must not emit CYLINDER_FLUID_MISFIRE."""
    assert evaluate_coolant_dtc_context("P0300", FuelSystemStatus.CL) is None
    assert (
        evaluate_coolant_dtc_context(
            "P0300", FuelSystemStatus.CL, coolant_evidence=True
        )
        == DTCRoutingTag.CYLINDER_FLUID_MISFIRE.value
    )
    assert (
        evaluate_coolant_dtc_context(
            "P0300", FuelSystemStatus.OL, coolant_evidence=True
        )
        is None
    )
    assert (
        evaluate_coolant_dtc_context("P0128", FuelSystemStatus.OL_FAULT)
        == DTCRoutingTag.COOLANT_SYSTEM_MALFUNCTION.value
    )


def test_f_c3_13_sanitizer_closed_loop_misfire_without_coolant_gets_misfire_history_only() -> (
    None
):
    """P0300-P0309 in CL without coolant data emit MISFIRE_HISTORY only."""
    sanitizer = DataFusionSanitizer()
    for code in ("P0300", "P0301", "P0304", "P0309"):
        payload = sanitizer.sanitize({"$03": [code]}, _closed_loop_ff(), {})
        assert payload.routing_tags == [DTCRoutingTag.MISFIRE_HISTORY]


def test_f_c3_17_ingestion_gate_rejects_trailing_newline() -> None:
    """validate_dtc_list accepts 'P0171' and rejects 'P0171\\n'."""
    assert validate_dtc_list(["P0171"], "$03") == ["P0171"]
    with pytest.raises(DTCFormatError) as exc_info:
        validate_dtc_list(["P0171\n"], "$03")
    assert exc_info.value.code == "P0171\n"


def test_f_c3_17_payload_validator_rejects_trailing_newline() -> None:
    """DTCLabPayload accepts 'P0171' and rejects 'P0171\\n' in all DTC lists."""
    ff = extract_freeze_frame(_closed_loop_ff())
    base = {
        "active_mil": True,
        "mil_flashing": False,
        "confirmed_dtcs": ["P0171"],
        "pending_dtcs": [],
        "permanent_dtcs": [],
        "routing_tags": [DTCRoutingTag.LEAN_HISTORY],
        "mode_06_monitors": {},
        "historical_fault_context": HistoricalFaultContext.HISTORICAL_IDLE_FAULT,
        "freeze_frame": ff,
    }
    valid = DTCLabPayload.model_validate(base)
    assert valid.confirmed_dtcs == ["P0171"]

    for field in ("confirmed_dtcs", "pending_dtcs", "permanent_dtcs"):
        bad = dict(base, **{field: ["P0171\n"]})
        with pytest.raises(ValidationError, match="ERR-CONTRACT-001"):
            DTCLabPayload.model_validate(bad)


def test_f_c3_17_sanitizer_rejects_trailing_newline() -> None:
    """DataFusionSanitizer accepts 'P0171' and rejects 'P0171\\n'."""
    sanitizer = DataFusionSanitizer()
    ok = sanitizer.sanitize({"$03": ["P0171"]}, _closed_loop_ff(), {})
    assert ok.confirmed_dtcs == ["P0171"]
    with pytest.raises(DTCFormatError):
        sanitizer.sanitize({"$03": ["P0171\n"]}, _closed_loop_ff(), {})
