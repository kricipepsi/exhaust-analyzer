"""T-AUD-329 (CK0248): the C5 fuel delivery shortfall is a relative rail pressure test.

S037 P008A: actual rail pressure below 75 % of the ECU desired value. Tags: NEW, fails on the base audit-T-AUD-328.
"""

from __future__ import annotations

import sys
from pathlib import Path

WORKSPACE_ROOT = Path(__file__).resolve().parents[4]
COMLAB_ROOT = WORKSPACE_ROOT / "labs/comlab"
if str(COMLAB_ROOT) not in sys.path:
    sys.path.insert(0, str(COMLAB_ROOT))

from registry.integration_shim import (  # noqa: E402
    LeanRootCauseState,
    _lean_root_cause_state,
    _Observation,
)

from wired import composition as wc  # noqa: E402

_SHORTFALL = LeanRootCauseState.FUEL_DELIVERY_SHORTFALL


def _state(pressure: float, desired: float | None, w_lambda: float = 1.06) -> LeanRootCauseState | None:
    """Run the C5 producer on a WOT-lean observation with flat idle/2500 trims."""
    pids: dict[str, float | None] = {
        "stft_idle_pct": 0.0,
        "ltft_idle_pct": 0.0,
        "stft_2500_pct": 0.0,
        "ltft_2500_pct": 0.0,
        "wideband_lambda_wot": w_lambda,
        "fuel_rail_pressure_load_kpa": pressure,
    }
    if desired is not None:
        pids["fuel_rail_pressure_desired_load_kpa"] = desired
    return _lean_root_cause_state(_Observation(obd_pids=pids))


def test_below_75_pct_of_desired_fires() -> None:
    assert _state(299.0, 400.0) is _SHORTFALL


def test_exactly_75_pct_of_desired_does_not_fire() -> None:
    """Kills `<` -> `<=`."""
    assert _state(299.0, 400.0) is _SHORTFALL
    assert _state(300.0, 400.0) is not _SHORTFALL


def test_between_75_and_80_pct_does_not_fire() -> None:
    """Kills 0.75 -> 0.80."""
    assert _state(299.0, 400.0) is _SHORTFALL
    assert _state(310.0, 400.0) is not _SHORTFALL


def test_old_absolute_port_edge_does_not_fire() -> None:
    """270 kPa is below the old 280 kPa port edge but is 90 % of desired."""
    assert _state(270.0, 300.0) is not _SHORTFALL


def test_no_desired_value_does_not_fire() -> None:
    """An unknown desired pressure is not a fault."""
    assert _state(100.0, None) is not _SHORTFALL


def test_lambda_term_stays() -> None:
    assert _state(299.0, 400.0) is _SHORTFALL
    assert _state(299.0, 400.0, w_lambda=1.05) is not _SHORTFALL


def test_composition_range_for_desired_pressure() -> None:
    assert wc._OBD_RAW_RANGES["fuel_rail_pressure_desired_load_kpa"] == (0.0, 250000.0, float)
