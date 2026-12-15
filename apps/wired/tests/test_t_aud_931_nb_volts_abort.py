"""T-AUD-931: narrowband volts outside the J1979 PID range abort diagnose cleanly.

OBDLab raises PIDValidationError for pid_oxygen_sensor_volts outside 0-1.275 V (T-AUD-812). Wired checks the
same bound in _out_of_range_input, so diagnose returns OBD_INPUT_OUT_OF_RANGE instead of an uncaught exception.
Tags: NEW fails on the base (diagnose raised); PIN passes there and after.
"""

from __future__ import annotations

import pytest
from test_t_aud_1a_inputs import OBD, _assert_abort, _raw

from wired import composition as wc


@pytest.mark.parametrize("volts", [14.7, -50.0, 1.2751])
def test_diagnose_aborts_on_out_of_range_volts(volts: float) -> None:
    """NEW: an AFR or sign-error value in the volts field gives the abort verdict naming the channel."""
    res = wc.diagnose(_raw(obd=dict(OBD, pid_oxygen_sensor_volts=volts)))
    _assert_abort(res, "OBD_INPUT_OUT_OF_RANGE", "pid_oxygen_sensor_volts")


@pytest.mark.parametrize("volts", [0.0, 0.45, 1.275])
def test_in_range_volts_do_not_abort(volts: float) -> None:
    """PIN: a reading inside the PID range is not an input error."""
    assert wc._out_of_range_input(dict(OBD, pid_oxygen_sensor_volts=volts)) is None
