"""T-AUD-845: absent required PIDs raise PIDValidationError (T-AUD-674 D13).

engine_rpm, coolant_temp_c, shrtft1 and longft1 are required (as in wired _OBD_REQUIRED_KEYS).
A missing one is a typed rejection, never a raw KeyError and never a fabricated cold-trim 0.0.
"""

from __future__ import annotations

import pytest

from obdlab.core.exceptions import PIDValidationError
from obdlab.core.sensor_signal_translator import SensorSignalTranslator

from .test_sensor_signal_translator import _dna_high, _warm_idle_input


@pytest.mark.parametrize("key", ["engine_rpm", "coolant_temp_c", "shrtft1", "longft1"])
def test_absent_required_pid_raises(key):
    inp = _warm_idle_input()
    inp.pop(key)
    with pytest.raises(PIDValidationError, match=key):
        SensorSignalTranslator().translate(inp, _dna_high())


def test_cold_frame_without_trims_raises_not_zero():
    # Cold engine (ECT 40 C) freezes trim analytics; absent trims must still not become 0.0.
    with pytest.raises(PIDValidationError, match="shrtft1, longft1"):
        SensorSignalTranslator().translate({"engine_rpm": 800, "coolant_temp_c": 40.0})


def test_cold_frame_with_trims_carries_them():
    out = SensorSignalTranslator().translate(
        {"engine_rpm": 800, "coolant_temp_c": 40.0, "shrtft1": 3.0, "longft1": -2.0}
    )
    assert (out.shrtft1, out.longft1) == (3.0, -2.0)
