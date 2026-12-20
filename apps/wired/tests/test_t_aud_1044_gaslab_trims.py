"""T-AUD-1044: wired composition forwards gated idle and 2500 RPM fuel trims to GASLab."""

from __future__ import annotations

import copy
from typing import Any

import pytest
from gaslab import GasLabContext, GasReading
from test_composition import _WIDEBAND_RAW

from wired import composition


def _capture_gas_context(monkeypatch: pytest.MonkeyPatch, raw: dict[str, Any]) -> GasLabContext:
    """Spy ``composition.process``, run ``composition.diagnose(raw)``, and return its ``GasLabContext``."""
    captured: list[GasLabContext] = []
    real_process = composition.process

    def _spy(reading: GasReading, context: GasLabContext) -> Any:
        captured.append(context)
        return real_process(reading, context)

    monkeypatch.setattr(composition, "process", _spy)
    composition.diagnose(raw)
    assert len(captured) == 1
    return captured[0]


def test_gaslab_trims_valid_gate_forwards_idle_and_high(monkeypatch: pytest.MonkeyPatch) -> None:
    """Case (a): VALID gate forwards idle STFT+LTFT (21.0) and 2500 RPM STFT+LTFT (3.8)."""
    raw = copy.deepcopy(_WIDEBAND_RAW)
    ctx = _capture_gas_context(monkeypatch, raw)
    assert ctx.fuel_trim == pytest.approx(21.0)
    assert ctx.fuel_trim_high == pytest.approx(3.8)


def test_gaslab_trims_missing_idle_half_forwards_only_high(monkeypatch: pytest.MonkeyPatch) -> None:
    """Case (b): missing ltft_idle_pct drops idle fuel_trim while keeping fuel_trim_high (3.8)."""
    raw = copy.deepcopy(_WIDEBAND_RAW)
    raw["obd"].pop("ltft_idle_pct")
    ctx = _capture_gas_context(monkeypatch, raw)
    assert ctx.fuel_trim is None
    assert ctx.fuel_trim_high == pytest.approx(3.8)


def test_gaslab_trims_engine_cold_drops_both(monkeypatch: pytest.MonkeyPatch) -> None:
    """Case (c): coolant_temp_c=50.0 (OBDLab gate ENGINE_COLD) drops both trims."""
    raw = copy.deepcopy(_WIDEBAND_RAW)
    raw["obd"]["coolant_temp_c"] = 50.0
    ctx = _capture_gas_context(monkeypatch, raw)
    assert ctx.fuel_trim is None
    assert ctx.fuel_trim_high is None


def test_gaslab_trims_open_loop_drops_both(monkeypatch: pytest.MonkeyPatch) -> None:
    """Case (d): fuel_sys_status='OL_DRIVE' (OBDLab gate OPEN_LOOP) drops both trims."""
    raw = copy.deepcopy(_WIDEBAND_RAW)
    raw["obd"]["fuel_sys_status"] = "OL_DRIVE"
    ctx = _capture_gas_context(monkeypatch, raw)
    assert ctx.fuel_trim is None
    assert ctx.fuel_trim_high is None


def test_gaslab_trims_no_obd_drops_both(monkeypatch: pytest.MonkeyPatch) -> None:
    """Case (e): absent obd block drops both trims."""
    raw = copy.deepcopy(_WIDEBAND_RAW)
    raw.pop("obd")
    ctx = _capture_gas_context(monkeypatch, raw)
    assert ctx.fuel_trim is None
    assert ctx.fuel_trim_high is None
