"""T-AUD-1148: a flashing MIL is the catalyst-damage misfire warning; it forces the red stop with or without a code.

98/69/EC Annex XI 3.3.3: the MI flashes "under any period during which engine misfire occurs at a level likely to
cause catalyst damage". Only a confirmed P0300-P0312 with the flashing lamp gave CRITICAL_IMMEDIATE_STOP; a flashing
lamp alone, or with a pending, permanent or P0314/P0316 code, gave a green or an information banner.
Tags: NEW fails on the base; PIN passes on the base and after.
"""

from __future__ import annotations

import logging
from typing import Any

import pytest
import ui_payload as U

from wired import composition as wc

_BASE: dict[str, Any] = dict(
    vin="", dna_module=False, use_decoded_dna=False, vin_confidence="NONE", gas_module=True, obd_module=True,
    dtc_module=True, active_number_of_banks=1, active_upstream_o2_type="NARROWBAND", triage_occurs_during="Always",
    triage_engine_state="Running", gas_hc=15, gas_co=0.05, gas_co2=15.2, gas_o2=0.2, gas_nox=20,
    gas_lambda_measured=1.0, gas_hc_high=10, gas_co_high=0.05, gas_co2_high=15.3, gas_o2_high=0.1, gas_nox_high=20,
    obd_upstream_o2_val=0.45, obd_shrtft1=0, obd_longft1=0, obd_engine_rpm=800, obd_coolant_temp_c=90,
    obd_fuel_sys_status="CL", ff_calculated_load_pct=20, ff_engine_rpm=800, ff_coolant_temp_c=90,
    ff_short_term_ft1=0, ff_long_term_ft1=0, ff_manifold_pressure_kpa=32, ff_vehicle_speed_kmh=0,
    ff_ignition_advance_deg=12, ff_intake_air_temp_c=25, ff_maf_gps=2.5, ff_throttle_pos_pct=5,
    ff_fuel_system_status="CL",
)
_FLASHING = dict(dtc_active_mil=True, dtc_mil_flashing=True)


def _severity(**over: Any) -> str:
    logging.disable(logging.CRITICAL)
    try:
        w = {**_BASE, **over}
        assert not U.validate_widgets(w)
        return wc.diagnose(U.build_diagnose_payload(w)).performance_analytics.severity_level
    finally:
        logging.disable(logging.NOTSET)


@pytest.mark.parametrize(
    "codes",
    [{}, {"dtc_pending": "P0300"}, {"dtc_permanent": "P0301"}, {"dtc_confirmed": "P0314"}, {"dtc_confirmed": "P0316"}],
    ids=["lamp_alone", "pending_P0300", "permanent_P0301", "confirmed_P0314", "confirmed_P0316"],
)
def test_flashing_mil_forces_the_stop(codes) -> None:
    """NEW: the flashing lamp alone, or with any misfire-related code, is the red stop."""
    assert _severity(**_FLASHING, **codes) == "CRITICAL_IMMEDIATE_STOP"


def test_flashing_mil_with_confirmed_p0301_stays_the_stop() -> None:
    """PIN: the case that already worked."""
    assert _severity(**_FLASHING, dtc_confirmed="P0301") == "CRITICAL_IMMEDIATE_STOP"


def test_steady_mil_is_not_the_stop() -> None:
    """PIN: a steady (not flashing) MIL with P0301 is not forced to the red stop."""
    assert _severity(dtc_active_mil=True, dtc_confirmed="P0301") != "CRITICAL_IMMEDIATE_STOP"
