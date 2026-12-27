"""Tests for OBDLivePayload Pydantic model per OBDLab_KG_Wiki.md §5."""

import pytest
from pydantic import ValidationError

from obdlab.schemas.payload import OBDLivePayload
from obdlab.schemas.vocabulary import (
    FuelSystemStatus,
    RpmStateBucket,
    TrimAnalyticsGate,
)

# ── canonical 16-field dict ────────────────────────────────────────────

def _canonical_kwargs(**overrides):
    base = {
        "engine_warmed": True,
        "rpm_state_bucket": RpmStateBucket.STABILIZED_IDLE,
        "engine_rpm": 800,
        "coolant_temp_c": 92.0,
        "mass_airflow_gps": 3.5,
        "shrtft1": -3.0,
        "longft1": -5.0,
        "shrtft2": None,
        "longft2": None,
        "total_trim_correction_delta": -8.0,
        "normalized_obd_lambda": 1.0,
        "trim_analytics_gate": TrimAnalyticsGate.VALID,
        "fuel_system_status": FuelSystemStatus.CL,
        "freeze_frame_pids": {},
        "control_module_voltage_v": 14.0,
    }
    base.update(overrides)
    return base


# ── construction ───────────────────────────────────────────────────────

def test_canonical_construction_round_trip():
    """All fields construct and model_dump round-trips."""
    payload = OBDLivePayload(**_canonical_kwargs())
    dumped = payload.model_dump()
    assert set(dumped.keys()) == {
        "engine_warmed", "rpm_state_bucket", "engine_rpm",
        "coolant_temp_c", "mass_airflow_gps",
        "shrtft1", "longft1", "shrtft2", "longft2",
        "total_trim_correction_delta",
        "normalized_obd_lambda", "o2_normalization_mode",
        "trim_analytics_gate",
        "fuel_system_status", "freeze_frame_pids",
        "control_module_voltage_v",
    }


def test_model_validate_json_round_trip():
    """model_validate_json round-trips the canonical payload."""
    payload = OBDLivePayload(**_canonical_kwargs())
    json_str = payload.model_dump_json()
    reloaded = OBDLivePayload.model_validate_json(json_str)
    assert reloaded == payload


def test_2_bank_payload():
    """2-bank payload: shrtft2 and longft2 populated."""
    kwargs = _canonical_kwargs(
        shrtft2=-8.0, longft2=-12.0, total_trim_correction_delta=-28.0,
    )
    payload = OBDLivePayload(**kwargs)
    assert payload.shrtft2 == -8.0
    assert payload.longft2 == -12.0


# ── field constraints — positive cases ─────────────────────────────────

def test_engine_rpm_at_boundary():
    """engine_rpm at min (0) and max (8000) are accepted."""
    assert OBDLivePayload(**_canonical_kwargs(engine_rpm=0)).engine_rpm == 0
    assert OBDLivePayload(**_canonical_kwargs(engine_rpm=8000)).engine_rpm == 8000


def test_coolant_temp_c_at_boundary():
    """coolant_temp_c at min (-40) and max (140) accepted."""
    assert OBDLivePayload(**_canonical_kwargs(coolant_temp_c=-40)).coolant_temp_c == -40
    assert OBDLivePayload(**_canonical_kwargs(coolant_temp_c=140)).coolant_temp_c == 140


def test_shrtft1_at_boundary():
    """shrtft1 at min (-100.0) and max (99.22) accepted (SAE J1979 PID 06)."""
    assert OBDLivePayload(**_canonical_kwargs(shrtft1=-100.0)).shrtft1 == -100.0
    assert OBDLivePayload(**_canonical_kwargs(shrtft1=99.22)).shrtft1 == 99.22


def test_normalized_obd_lambda_at_boundary():
    """normalized_obd_lambda at 0.7 and 1.3 accepted."""
    assert OBDLivePayload(**_canonical_kwargs(normalized_obd_lambda=0.7)).normalized_obd_lambda == 0.7
    assert OBDLivePayload(**_canonical_kwargs(normalized_obd_lambda=1.3)).normalized_obd_lambda == 1.3


def test_mass_airflow_null_accepted():
    """mass_airflow_gps null (None) is accepted (MAP_ONLY routing)."""
    payload = OBDLivePayload(**_canonical_kwargs(mass_airflow_gps=None))
    assert payload.mass_airflow_gps is None


def test_freeze_frame_pids_defaults_to_empty_dict():
    """freeze_frame_pids defaults to {} when not provided."""
    kwargs = _canonical_kwargs()
    del kwargs["freeze_frame_pids"]
    payload = OBDLivePayload(**kwargs)
    assert payload.freeze_frame_pids == {}


# ── field constraints — negative cases ─────────────────────────────────

def test_engine_rpm_below_zero_rejected():
    """engine_rpm < 0 raises ValidationError."""
    with pytest.raises(ValidationError):
        OBDLivePayload(**_canonical_kwargs(engine_rpm=-1))


def test_engine_rpm_above_8000_rejected():
    """engine_rpm > 8000 raises ValidationError."""
    with pytest.raises(ValidationError):
        OBDLivePayload(**_canonical_kwargs(engine_rpm=8001))


def test_coolant_temp_c_below_minus_40_rejected():
    """coolant_temp_c < -40 raises ValidationError."""
    with pytest.raises(ValidationError):
        OBDLivePayload(**_canonical_kwargs(coolant_temp_c=-41))


def test_coolant_temp_c_above_140_rejected():
    """coolant_temp_c > 140 raises ValidationError."""
    with pytest.raises(ValidationError):
        OBDLivePayload(**_canonical_kwargs(coolant_temp_c=141))


def test_shrtft1_below_minus_100_rejected():
    """shrtft1 < -100.0 raises ValidationError (SAE J1979 PID 06)."""
    with pytest.raises(ValidationError):
        OBDLivePayload(**_canonical_kwargs(shrtft1=-100.1))


def test_shrtft1_above_99_22_rejected():
    """shrtft1 > 99.22 raises ValidationError (SAE J1979 PID 06)."""
    with pytest.raises(ValidationError):
        OBDLivePayload(**_canonical_kwargs(shrtft1=99.3))


def test_shrtft1_rejects_old_127_rail():
    """shrtft1=127.0 (old T-W-6 rail) is rejected under SAE J1979 [-100.0, 99.22] (T-AUD-24a)."""
    with pytest.raises(ValidationError):
        OBDLivePayload(**_canonical_kwargs(shrtft1=127.0))


def test_normalized_obd_lambda_below_0_7_rejected():
    """normalized_obd_lambda < 0.7 raises ValidationError."""
    with pytest.raises(ValidationError):
        OBDLivePayload(**_canonical_kwargs(normalized_obd_lambda=0.69))


def test_normalized_obd_lambda_above_1_3_rejected():
    """normalized_obd_lambda > 1.3 raises ValidationError."""
    with pytest.raises(ValidationError):
        OBDLivePayload(**_canonical_kwargs(normalized_obd_lambda=1.31))


def test_mass_airflow_negative_rejected():
    """mass_airflow_gps < 0 raises ValidationError."""
    with pytest.raises(ValidationError):
        OBDLivePayload(**_canonical_kwargs(mass_airflow_gps=-0.1))


# ── control_module_voltage_v boundaries ────────────────────────────────

def test_vpwr_at_boundaries():
    """control_module_voltage_v at boundaries is accepted."""
    assert OBDLivePayload(**_canonical_kwargs(control_module_voltage_v=0.0)).control_module_voltage_v == 0.0
    assert OBDLivePayload(**_canonical_kwargs(control_module_voltage_v=18.0)).control_module_voltage_v == 18.0


def test_vpwr_out_of_bounds_rejected():
    """control_module_voltage_v out of bounds raises ValidationError."""
    with pytest.raises(ValidationError):
        OBDLivePayload(**_canonical_kwargs(control_module_voltage_v=-0.1))
    with pytest.raises(ValidationError):
        OBDLivePayload(**_canonical_kwargs(control_module_voltage_v=18.1))
