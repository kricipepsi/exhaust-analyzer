"""T-AUD-1314: _open_signs is the single list of signs that withhold the clean verdict."""

from __future__ import annotations

from typing import cast

import registry.integration_shim as shim
from registry.integration_shim import _Observation
from registry.schema_v2 import ChemistryState

_CLEAN_PIDS = {"hc": 15.0, "co": 0.05, "co2": 15.2, "o2": 0.2, "nox": 20.0, "obd_lambda": 1.0}


def _clean_payload(**obd_extra: object) -> dict[str, object]:
    obd: dict[str, object] = {
        "normalized_obd_lambda": 1.0,
        "shrtft1": 0.0,
        "longft1": 0.0,
        "coolant_temp_c": 90.0,
        "trim_analytics_gate": "VALID",
        "fuel_system_status": "CL",
    }
    obd.update(obd_extra)
    return {
        "gas_lab_output": {
            "chemical_state": "NORMAL_OPERATION",
            "sample_validity": "VALID",
            "gas_hc": 15.0,
            "gas_co": 0.05,
            "gas_co2": 15.2,
            "gas_o2": 0.2,
            "gas_nox": 20.0,
            "lambda_chem": 1.0,
        },
        "obd_live_data": obd,
        "dtc_lab_output": {
            "confirmed_dtcs": [],
            "pending_dtcs": [],
            "permanent_dtcs": [],
            "active_mil": False,
        },
    }


def _obs(pids: dict[str, float], *, active_mil: bool | None = False) -> _Observation:
    return _Observation(
        chemistry_state=ChemistryState.NORMAL_OPERATION,
        dtcs=[],
        dtc_routing_tags=[],
        active_mil=active_mil,
        obd_pids={**_CLEAN_PIDS, **pids},
    )


def test_critical_fail_mode_06_withholds_health_and_names_monitor() -> None:
    """A CRITICAL_FAIL Mode $06 row withholds healthy reading and names its monitor ID."""
    payload = _clean_payload()
    cast(dict[str, object], payload["dtc_lab_output"])["mode_06_monitors"] = {
        "MID_21_TID_81": {"margin_pct": -40.0, "state": "CRITICAL_FAIL"}
    }
    obs = shim._build_observation(payload)
    assert shim._reads_healthy(obs) is False
    assert any("MID_21_TID_81" in s for s in shim._open_signs(obs))


def test_aborted_mode_06_with_null_margin_does_not_crash() -> None:
    """A MONITOR_ABORTED Mode $06 row with margin_pct None raises no error and adds no failed monitor."""
    payload = _clean_payload()
    cast(dict[str, object], payload["dtc_lab_output"])["mode_06_monitors"] = {
        "MID_21_TID_81": {"margin_pct": None, "state": "MONITOR_ABORTED"}
    }
    obs = shim._build_observation(payload)
    assert obs.failed_monitors == []


def test_miles_since_clear_zero_names_recently_cleared() -> None:
    """miles_since_clear == 0 adds a sign naming recently cleared code memory."""
    obs = _obs({"miles_since_clear": 0})
    assert any("recently cleared" in s for s in shim._open_signs(obs))


def test_trims_blocked_names_unusable_fuel_trims() -> None:
    """trims_blocked True adds a sign naming fuel trims that cannot be used."""
    obs = _obs({}).model_copy(update={"trims_blocked": True})
    assert any("fuel trims that cannot be used" in s for s in shim._open_signs(obs))
