"""T-AUD-1307 (closes T-AUD-1237): HC up to 30,000 ppm is a valid reading.

Source: library/research/answers/motor.md:407-409, "During a no-start condition, the HC concentration can reach a level of
30,000 ppm". Published no-start samples at 20,200 and 26,710 ppm (ats.md:60, :66) were rejected at the 20,000 ppm cap.
"""

from __future__ import annotations

import pytest

from gaslab.contracts import GasReading


@pytest.mark.parametrize("hc", [20_200, 26_710, 30_000])
def test_no_start_hc_is_accepted(hc: int) -> None:
    assert GasReading(hc=hc, co=0.006, co2=0.16, o2=19.73, nox=14).hc == hc


def test_hc_above_30000_is_rejected() -> None:
    with pytest.raises(ValueError):
        GasReading(hc=30_001, co=0.006, co2=0.16, o2=19.73, nox=14)
