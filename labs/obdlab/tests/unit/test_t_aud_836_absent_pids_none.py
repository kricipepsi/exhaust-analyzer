"""T-AUD-836: unmeasured load, IAT, TPS and VPWR stay None (T-AUD-674 D1, T-AUD-779 D1).

An absent PID is not a measurement: the payload must not invent 0.0 %, 25.0 C, 0.0 % or 14.0 V.
"""

from __future__ import annotations

import pytest

from obdlab.core.sensor_signal_translator import SensorSignalTranslator

from .test_sensor_signal_translator import _dna_high, _warm_idle_input

_ABSENT = (
    "calculated_engine_load_pct",
    "intake_air_temp_c",
    "throttle_pos_pct",
    "control_module_voltage_v",
)


def _without(*keys):
    inp = _warm_idle_input()
    for k in keys:
        inp.pop(k, None)
    return inp


@pytest.mark.parametrize("field", _ABSENT)
def test_absent_pid_gives_none(field):
    out = SensorSignalTranslator().translate(_without(field), _dna_high())
    assert getattr(out, field) is None


def test_all_four_absent_give_none():
    out = SensorSignalTranslator().translate(_without(*_ABSENT), _dna_high())
    assert [getattr(out, f) for f in _ABSENT] == [None, None, None, None]


def test_present_values_carry_through():
    inp = _warm_idle_input(throttle_pos_pct=12.5, control_module_voltage_v=13.9)
    out = SensorSignalTranslator().translate(inp, _dna_high())
    assert out.calculated_engine_load_pct == 22.0
    assert out.intake_air_temp_c == 35.0
    assert out.throttle_pos_pct == 12.5
    assert out.control_module_voltage_v == 13.9
