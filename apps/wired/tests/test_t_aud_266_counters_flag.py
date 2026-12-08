"""T-AUD-266: the PID $30/$31 counters-unsupported flag reaches COMLab's OBDLiveDataPayload.

Tags: NEW fails on the base fix/T-AUD-265 (the mirror had no clear_counters_unsupported_bool field).
"""

from __future__ import annotations

from wired import composition as wc

PROBE_OBD = {"engine_rpm": 800, "coolant_temp_c": 90.0, "shrtft1": 2.0, "longft1": 3.0,
             "fuel_sys_status": "CL", "pid_oxygen_sensor_volts": 0.45}


def _run(**extra: object):
    return wc._run_obdlab(dict(PROBE_OBD, **extra), wc._build_fallback_vin_dna(""))


def test_flag_reaches_comlab_payload() -> None:
    """NEW: obd_inputs clear_counters_unsupported_bool=True arrives on the COMLab payload."""
    assert _run(clear_counters_unsupported_bool=True).clear_counters_unsupported_bool is True


def test_absent_flag_stays_none() -> None:
    """NEW: no flag in obd_inputs leaves the payload field None (the gate keeps needing the counters)."""
    assert _run().clear_counters_unsupported_bool is None
