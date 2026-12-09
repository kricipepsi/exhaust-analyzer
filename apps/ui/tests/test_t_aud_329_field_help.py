"""T-AUD-329: the fuel rail pressure help states kPa gauge and the 75 % of desired test.

Tags: NEW, fails on the base audit-T-AUD-328.
"""

from __future__ import annotations

import ui_payload as U


def test_actual_rail_pressure_help_states_gauge() -> None:
    assert U.FIELD_HELP["fuel_rail_pressure_load_kpa"].explanation == (
        "Fuel rail pressure under engine load, port or direct injection, in kPa gauge (above atmosphere)."
    )


def test_desired_rail_pressure_help() -> None:
    assert U.FIELD_HELP["fuel_rail_pressure_desired_load_kpa"].explanation == (
        "ECU desired fuel rail pressure at the same load point, in kPa gauge like the actual reading. "
        "A fuel delivery shortfall is flagged when actual is below 75 % of desired."
    )
