"""T-AUD-1000: downstream_o2_present reaches FaultAtlasRouter so catalyst_efficiency_index_pct computes."""

from __future__ import annotations

import copy
from typing import Any

import pytest

from wired import composition
from wired.composition import diagnose

# Real in-scope VINs verified against VINLab:
# - VF7SA5FR8AW511081: Citroen MY 2010, confidence="HIGH", downstream_o2_present=True, has_catalyst=True
# - WVWZZZ1JZXW000001: VW MY 1999, confidence="PARTIAL", downstream_o2_present=True (UI treats PARTIAL as basic mode)
# - UNKNOWNVIN0000000: fallback decode, confidence="NONE" (basic mode)
_HIGH_VIN = "VF7SA5FR8AW511081"
_PARTIAL_VIN = "WVWZZZ1JZXW000001"
_BASIC_VIN = "UNKNOWNVIN0000000"

# Gas inputs yielding lambda_chem = 1.0022125458506295 (> 1.000 lean branch in PowerLossAnalytics):
# co_baseline = 0.15 -> co_eff = 0.0; hc_eff = (250 - 80) / 250 * 100 = 68.0 -> round(0.30 * 68.0, 1) = 20.4.
_EXPECTED_CHI = 20.4


def _base_inputs(
    *,
    vin: str = _HIGH_VIN,
    obd: dict[str, Any] | None = None,
    overrides: dict[str, Any] | None = None,
) -> dict[str, Any]:
    payload: dict[str, Any] = {
        "vin": vin,
        "triage": {
            "tier_1": "rough_idle_shudder",
            "tier_2": "constant_vibration_shudder",
            "occurs_during": "always",
            "engine_state": "running",
            "load_state": "idle",
        },
        "gas": {
            "co": 0.3,
            "co2": 14.8,
            "o2": 0.3,
            "hc": 80,
            "nox": 50,
            "engine_state": "STABILIZED_IDLE",
        },
    }
    if obd is not None:
        payload["obd"] = obd
    if overrides is not None:
        payload["overrides"] = overrides
    return payload


def _obd_with_downstream(downstream_o2_v: float | str | None = 0.65) -> dict[str, Any]:
    obd: dict[str, Any] = {
        "pid_oxygen_sensor_volts": 0.45,
        "shrtft1": 2.0,
        "longft1": 1.0,
        "engine_rpm": 800.0,
        "coolant_temp_c": 90.0,
    }
    if downstream_o2_v is not None:
        obd["downstream_o2_v"] = downstream_o2_v
    return obd


def test_a_full_mode_high_vin_computes_catalyst_index() -> None:
    """(a) Decisive: real HIGH VIN with downstream_o2_present=True and catalyst computes CHI."""
    res_with_obd = diagnose(_base_inputs(vin=_HIGH_VIN, obd=_obd_with_downstream(0.65)))
    assert res_with_obd.performance_analytics.catalyst_efficiency_index_pct == _EXPECTED_CHI

    # Full mode uses the decoded emissions flag even when OBD is omitted.
    res_no_obd = diagnose(_base_inputs(vin=_HIGH_VIN, obd=None))
    assert res_no_obd.performance_analytics.catalyst_efficiency_index_pct == _EXPECTED_CHI


def test_b_decat_override_keeps_catalyst_index_none() -> None:
    """(b) Guard: has_catalyst=False (de-cat override) returns None even with downstream sensor."""
    res = diagnose(
        _base_inputs(
            vin=_HIGH_VIN,
            obd=_obd_with_downstream(0.65),
            overrides={"de_cat": True},
        )
    )
    assert res.performance_analytics.catalyst_efficiency_index_pct is None


def test_c_full_mode_high_decode_without_downstream_o2_returns_none(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """(c) Guard (full mode): a built HIGH decode with downstream_o2_present=False returns None."""
    real_build = composition.build_vehicle_dna

    class _PatchedVehicleDNA:
        def __init__(self, payload: dict[str, Any]) -> None:
            self._payload = payload

        def to_json_payload(self) -> dict[str, Any]:
            return copy.deepcopy(self._payload)

    def _build_high_no_downstream(vin: str, triage: dict[str, Any]) -> _PatchedVehicleDNA:
        payload = real_build(vin, triage).to_json_payload()
        assert payload["vin_dna"]["confidence"] == "HIGH"
        payload["vin_dna"]["emissions"]["downstream_o2_present"] = False
        payload["vin_dna"]["emissions"]["has_catalyst"] = True
        return _PatchedVehicleDNA(payload)

    monkeypatch.setattr(composition, "build_vehicle_dna", _build_high_no_downstream)
    res = diagnose(_base_inputs(vin=_HIGH_VIN, obd=_obd_with_downstream(0.65)))
    assert res.performance_analytics.catalyst_efficiency_index_pct is None


def test_c_basic_mode_partial_vin_without_downstream_o2_v_returns_none() -> None:
    """(c) Guard (C1): PARTIAL VIN is basic mode (apps/ui/app.py:345-350); no downstream_o2_v -> None."""
    res = diagnose(_base_inputs(vin=_PARTIAL_VIN, obd=_obd_with_downstream(None)))
    assert res.performance_analytics.catalyst_efficiency_index_pct is None


@pytest.mark.parametrize("vin", [_BASIC_VIN, _PARTIAL_VIN])
def test_d_basic_mode_with_downstream_o2_v_computes_catalyst_index(vin: str) -> None:
    """(d) Basic mode (NONE or PARTIAL) with downstream_o2_v sent computes CHI."""
    res = diagnose(_base_inputs(vin=vin, obd=_obd_with_downstream(0.65)))
    assert res.performance_analytics.catalyst_efficiency_index_pct == _EXPECTED_CHI


@pytest.mark.parametrize("obd", [None, _obd_with_downstream(None), _obd_with_downstream("")])
def test_e_basic_mode_without_downstream_o2_v_returns_none(obd: dict[str, Any] | None) -> None:
    """(e) Basic mode without downstream_o2_v (no OBD, key absent, or blank widget) returns None."""
    res = diagnose(_base_inputs(vin=_BASIC_VIN, obd=obd))
    assert res.performance_analytics.catalyst_efficiency_index_pct is None


def test_f_basic_mode_zero_volt_downstream_o2_v_counts_as_sent() -> None:
    """(f) Numeric low edge: downstream_o2_v=0.0 counts as sent (not falsy)."""
    res = diagnose(_base_inputs(vin=_BASIC_VIN, obd=_obd_with_downstream(0.0)))
    assert res.performance_analytics.catalyst_efficiency_index_pct is not None
