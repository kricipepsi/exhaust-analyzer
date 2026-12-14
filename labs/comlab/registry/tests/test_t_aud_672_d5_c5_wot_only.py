"""T-AUD-796 (logic defect T-AUD-672 D5): C5 returns ``None`` only when all ten C5 columns are absent.

Before the fix the early return tested only the four idle/2500 trims, so a WOT-only fuel-delivery test was dropped.
"""

from __future__ import annotations

from registry.integration_shim import LeanRootCauseState, _lean_root_cause_state, _Observation


def _obs(pids: dict[str, float]) -> _Observation:
    return _Observation(chemistry_state=None, dtcs=[], dtc_routing_tags=[], obd_pids=pids)


# Lean wideband at WOT with rail pressure at half the desired value (below the 75 % edge at shim C5 step 2).
_WOT_SHORTFALL = {"wideband_lambda_wot": 1.10, "fuel_rail_pressure_load_kpa": 150.0,
                  "fuel_rail_pressure_desired_load_kpa": 300.0}


def test_wot_only_columns_give_fuel_delivery_shortfall() -> None:
    """NEW: kills the four-trim early return restored."""
    assert _lean_root_cause_state(_obs(_WOT_SHORTFALL)) == LeanRootCauseState.FUEL_DELIVERY_SHORTFALL


def test_no_c5_column_gives_none() -> None:
    """PIN: with none of the ten columns, C5 is absent."""
    assert _lean_root_cause_state(_obs({"co2_idle_pct": 14.0})) is None
