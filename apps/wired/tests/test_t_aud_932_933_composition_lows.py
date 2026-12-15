"""T-AUD-932 and T-AUD-933: two Lows of the 2026-12-15 batch second review, in wired composition.

932: a blank lambda_measured raised a pydantic ValidationError out of diagnose (GASLab GasLabPayload got "").
933: _out_of_range_input checked pid_oxygen_sensor_volts on every car; a WIDEBAND_LINEAR car never reads it, so a
leftover volts value aborted a valid session.
Tags: NEW fails on the base; PIN passes there and after.
"""

from __future__ import annotations

from typing import Any

from test_t_aud_1a_inputs import GAS, OBD, _assert_abort, _raw

from wired import composition as wc


def test_932_blank_lambda_measured_runs() -> None:
    """NEW: a blank lambda_measured is no reading, so diagnose runs (no ValidationError, no abort)."""
    res = wc.diagnose(_raw(gas=dict(GAS, lambda_measured="")))
    assert res.execution_meta.degradation_mode != "FATAL_INCOMPLETE"


def _wideband_obd(volts: float) -> dict[str, Any]:
    return dict(OBD, pid_wideband_equivalence_ratio=1.0, pid_oxygen_sensor_volts=volts)


def test_933_wideband_car_ignores_leftover_volts() -> None:
    """NEW: on a WIDEBAND_LINEAR car a volts value of 4.0 is not read, so it does not abort."""
    res = wc.diagnose(_raw(obd=_wideband_obd(4.0), overrides={"upstream_o2_type": "WIDEBAND_AFR"}))
    assert res.diagnostic_verdict.fault_code != "OBD_INPUT_OUT_OF_RANGE"


def test_933_narrowband_car_still_aborts() -> None:
    """PIN: on a narrowband car the same volts value still aborts (T-AUD-931)."""
    res = wc.diagnose(_raw(obd=dict(OBD, pid_oxygen_sensor_volts=4.0)))
    _assert_abort(res, "OBD_INPUT_OUT_OF_RANGE", "pid_oxygen_sensor_volts")


def test_933_unknown_sensor_type_checks_volts() -> None:
    """PIN: without vin_dna the check stays strict (the one-argument callers)."""
    assert wc._out_of_range_input(dict(OBD, pid_oxygen_sensor_volts=4.0)) is not None
