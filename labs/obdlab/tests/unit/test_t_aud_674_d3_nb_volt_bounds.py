"""T-AUD-812 (T-AUD-674 D3): narrowband volts outside the J1979 PID range are rejected, not clamped.

SAE J1979 PIDs $14-$1B encode O2 sensor volts as A x 0.005, so a reading lies in 0-1.275 V. Inside that
range the section 6.7 STUCK clamps stay (below 0.10 V lean, above 0.90 V rich); outside it the value is
no sensor reading (for example an AFR of 14.7 typed in the volts field) and raises PIDValidationError.
"""
from __future__ import annotations

import pytest

from obdlab.core.exceptions import PIDValidationError
from obdlab.core.o2_normalizer import O2Normalizer
from obdlab.schemas.vocabulary import O2NormalizationMode

_N = O2Normalizer()


@pytest.mark.parametrize("branch", ["_narrowband_to_lambda", "_wideband_nb_sim_to_lambda"])
@pytest.mark.parametrize("volts", [14.7, -50.0, -0.001, 1.2751, 5.0])
def test_out_of_pid_range_raises(branch: str, volts: float) -> None:
    with pytest.raises(PIDValidationError, match="0.0-1.275 V"):
        getattr(_N, branch)({"pid_oxygen_sensor_volts": volts})


@pytest.mark.parametrize("branch", ["_narrowband_to_lambda", "_wideband_nb_sim_to_lambda"])
@pytest.mark.parametrize(
    ("volts", "expected"),
    [(0.0, 1.05), (0.05, 1.05), (1.0, 0.95), (1.275, 0.95)],
)
def test_in_pid_range_keeps_stuck_clamps(branch: str, volts: float, expected: float) -> None:
    assert getattr(_N, branch)({"pid_oxygen_sensor_volts": volts}) == (expected, O2NormalizationMode.O2_CHANNEL_FAULT)


@pytest.mark.parametrize("branch", ["_narrowband_to_lambda", "_wideband_nb_sim_to_lambda"])
def test_zone_reading_unchanged(branch: str) -> None:
    lam, _ = getattr(_N, branch)({"pid_oxygen_sensor_volts": 0.45})
    assert lam == 1.00
