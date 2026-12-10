"""T-AUD-431 (RK0240): a negative Mode $06 O2 response margin (a failed monitor) is in range.

The UI form, the composition guard and the COMLab schema accept -100.0..100.0, so the value reaches
the C6 sensor-dynamics check instead of aborting with OBD_INPUT_OUT_OF_RANGE.
Tags: NEW fails on the base fix/T-AUD-431 spec commit; PIN passes there and after.
"""

from __future__ import annotations

from typing import Any

from wired import composition as wc

PROBE_OBD = {"engine_rpm": 800, "coolant_temp_c": 90.0, "shrtft1": 2.0, "longft1": 3.0,
             "fuel_sys_status": "CL", "pid_oxygen_sensor_volts": 0.45}


def _run(**extra: Any):
    return wc._run_obdlab(dict(PROBE_OBD, **extra), wc._build_fallback_vin_dna(""))


def test_negative_margin_is_not_out_of_range() -> None:
    """NEW: a negative margin passes the composition input guard."""
    assert wc._out_of_range_input({"mode06_o2_response_margin_pct": -5.0}) is None


def test_negative_margin_reaches_obdlab_output() -> None:
    """NEW: a negative margin passes through _run_obdlab and the COMLab schema unchanged."""
    out = _run(mode06_o2_response_margin_pct=-5.0)
    assert out.mode06_o2_response_margin_pct == -5.0


def test_margin_below_minus_100_still_aborts() -> None:
    """PIN: a margin below -100 still aborts with OBD_INPUT_OUT_OF_RANGE."""
    res = wc._out_of_range_input({"mode06_o2_response_margin_pct": -100.5})
    assert res is not None
    assert res[0] == "OBD_INPUT_OUT_OF_RANGE"
