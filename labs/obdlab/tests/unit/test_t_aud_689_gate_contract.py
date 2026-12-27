"""Regression tests for T-AUD-689 (F-C3-4, F-C3-7, F-C3-18) — OBDLab gate contract."""

from __future__ import annotations

from obdlab.core.analytics_preconditions import (
    ECT_WARM_THRESHOLD,
    O2_FAULT_DTCS,
    AnalyticsPreconditions,
)
from obdlab.schemas.vocabulary import (
    TrimAnalyticsGate,
)


def _base_pids(**overrides: object) -> dict[str, object]:
    pids: dict[str, object] = {
        "coolant_temp_c": 90.0,
        "fuel_sys_status": "Closed_Loop",
        "active_dtcs": [],
        "drive_cycles_since_clear": 3,
        "throttle_pos_pct": 15.0,
        "dfco_active": False,
    }
    pids.update(overrides)
    return pids


def test_r1_wot_uses_throttle_pos_pct() -> None:
    """F-C3-4: Gate 6 reads throttle_pos_pct and ignores raw throttle_pos."""
    assert (
        AnalyticsPreconditions.evaluate(_base_pids(throttle_pos_pct=95.0))
        == TrimAnalyticsGate.WOT_ACTIVE
    )
    pids_raw_only = _base_pids(throttle_pos_pct=15.0, throttle_pos=95.0)
    assert AnalyticsPreconditions.evaluate(pids_raw_only) == TrimAnalyticsGate.VALID


def test_r2_ect_below_75_not_valid() -> None:
    """F-C3-7: ECT_WARM_THRESHOLD is 75 °C; ECT 70.0–74.9 returns ENGINE_COLD."""
    assert ECT_WARM_THRESHOLD == 75
    for ect in (70.0, 72.0, 74.9):
        result = AnalyticsPreconditions.evaluate(_base_pids(coolant_temp_c=ect))
        assert result == TrimAnalyticsGate.ENGINE_COLD
    assert (
        AnalyticsPreconditions.evaluate(_base_pids(coolant_temp_c=75.0))
        == TrimAnalyticsGate.VALID
    )


def test_r3_p0148_p0149_not_o2_fault_active() -> None:
    """F-C3-18: P0148 and P0149 are fuel-delivery codes, not O2 sensor faults."""
    for code in ("P0148", "P0149"):
        assert code not in O2_FAULT_DTCS
        assert (
            AnalyticsPreconditions.evaluate(_base_pids(active_dtcs=[code]))
            == TrimAnalyticsGate.VALID
        )


def test_r3_p0162_p0167_are_o2_fault_active() -> None:
    """F-C3-18: P0162–P0167 (Bank 2 Sensor 3) are in O2_FAULT_DTCS (36 codes total)."""
    assert len(O2_FAULT_DTCS) == 36
    for code in ("P0162", "P0163", "P0164", "P0165", "P0166", "P0167"):
        assert code in O2_FAULT_DTCS
        assert (
            AnalyticsPreconditions.evaluate(_base_pids(active_dtcs=[code]))
            == TrimAnalyticsGate.O2_FAULT_ACTIVE
        )
