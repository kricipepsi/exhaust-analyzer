"""Regression tests for T-AUD-675 D4 (T-AUD-850).

``historical_fault_context`` is the context "at DTC storage moment"
(schemas/payload.py:62, wiki 00_INDEX.md:171). With no code in any list
there is no storage moment, so the field is ``UNKNOWN``.
"""

from __future__ import annotations

from dtclab.core.data_fusion_sanitizer import DataFusionSanitizer
from dtclab.schemas.vocabulary import HistoricalFaultContext


def _era3_014_freeze_frame() -> dict[str, object]:
    """era3_014 freeze frame (audit/logic_20261213/traces/era3_014.json, S1 raw_inputs.dtc)."""
    return {
        "calculated_load_pct": 15.0,
        "coolant_temp_c": 90.0,
        "engine_rpm": 850,
        "fuel_system_status": "CL",
        "ignition_advance_deg": 12.0,
        "intake_air_temp_c": 25.0,
        "long_term_ft1": 0.0,
        "maf_gps": 2.0,
        "manifold_pressure_kpa": 30.0,
        "short_term_ft1": 0.0,
        "throttle_pos_pct": 5.0,
        "vehicle_speed_kmh": 0,
    }


def test_no_code_in_any_list_gives_unknown() -> None:
    payload = DataFusionSanitizer().sanitize(
        raw_dtcs={},
        raw_freeze_frame=_era3_014_freeze_frame(),
        raw_mode06={},
        active_mil=True,
    )
    assert payload.historical_fault_context == HistoricalFaultContext.UNKNOWN


def test_empty_lists_give_unknown() -> None:
    payload = DataFusionSanitizer().sanitize(
        raw_dtcs={"$03": [], "$07": [], "$0A": []},
        raw_freeze_frame=_era3_014_freeze_frame(),
        raw_mode06={},
    )
    assert payload.historical_fault_context == HistoricalFaultContext.UNKNOWN


def test_stored_code_still_classifies_from_freeze_frame() -> None:
    payload = DataFusionSanitizer().sanitize(
        raw_dtcs={"$03": ["P0507"]},
        raw_freeze_frame=_era3_014_freeze_frame(),
        raw_mode06={},
        active_mil=True,
    )
    assert payload.historical_fault_context == HistoricalFaultContext.HISTORICAL_IDLE_FAULT


def test_pending_only_code_still_classifies_from_freeze_frame() -> None:
    payload = DataFusionSanitizer().sanitize(
        raw_dtcs={"$07": ["P0507"]},
        raw_freeze_frame=_era3_014_freeze_frame(),
        raw_mode06={},
    )
    assert payload.historical_fault_context == HistoricalFaultContext.HISTORICAL_IDLE_FAULT
