"""T-AUD-1132: own fault gates (C3 EF-001/002/003 and ECT > 115.0 C) withhold NF-001 and are named.

Clean gas with a C3 electrical-reference gate firing or coolant temperature above 115.0 C (OV-001 DEFINITIVE)
must not certify NF-001 (0.93) and must name the sign via _open_signs within the 140-character headline limit.
Note: on full router.route_case() those inputs also trigger OV-001/EF-001/EF-002/EF-003, so the winning rule
branch renders each rule's display_name; naming is verified through _open_signs and _translate_to_output(None, ...),
matching test_t_aud_1259_open_sign_named.py.
Tags: NEW fails on BASE; PIN passes on BASE and after.
"""

from __future__ import annotations

import pytest

import registry.integration_shim as shim
from registry.integration_shim import RegistryV2Router, _Observation, _translate_to_output
from registry.schema_v2 import ChemistryState

_CLEAN_PIDS = {"hc": 15.0, "co": 0.05, "co2": 15.2, "o2": 0.2, "nox": 20.0, "obd_lambda": 1.0}

_NEW_CASES = [
    (
        {"coolant_temp_c": 118.0},
        {"ect_c": 118.0},
        "a coolant temperature of 118 C",
    ),
    (
        {"dlc_signal_ground_drop_v": 0.35},
        {"dlc_signal_ground_drop_v": 0.35},
        "a ground drop of 0.35 V at the diagnostic socket",
    ),
    (
        {"koeo_map_baro_delta_kpa": 8.0},
        {"koeo_map_baro_delta_kpa": 8.0},
        "a KOEO MAP/baro difference of 8 kPa",
    ),
    (
        {"bidirectional_fuel_response_ok_bool": 0.0, "module_voltage_loaded_v": 11.5},
        {"bidirectional_fuel_response_ok_bool": 0.0, "module_voltage_loaded_v": 11.5},
        "a failed fuel response at 11.5 V loaded supply",
    ),
]
_NEW_IDS = ["ect_118", "gnd_drop_0_35", "map_baro_8", "bidir_fail_11_5"]

_PIN_CASES = [
    ({"dlc_signal_ground_drop_v": 0.15}, {"dlc_signal_ground_drop_v": 0.15}),
    ({"koeo_map_baro_delta_kpa": 3.0}, {"koeo_map_baro_delta_kpa": 3.0}),
    ({"coolant_temp_c": 110.0}, {"ect_c": 110.0}),
]
_PIN_IDS = ["gnd_drop_0_15", "map_baro_3", "ect_110"]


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


@pytest.fixture(scope="module")
def router() -> RegistryV2Router:
    return RegistryV2Router()


@pytest.mark.parametrize(("payload_pids", "obs_pids", "expected_sign"), _NEW_CASES, ids=_NEW_IDS)
def test_own_fault_withholds_nf001_router(
    router: RegistryV2Router,
    payload_pids: dict[str, float],
    obs_pids: dict[str, float],
    expected_sign: str,
) -> None:
    """NEW: each own fault gate withholds NF-001 end-to-end through route_case."""
    del obs_pids, expected_sign
    out = router.route_case(_clean_payload(**payload_pids))
    assert out["diagnostic_verdict"]["fault_code"] != "NF-001"


@pytest.mark.parametrize(("payload_pids", "obs_pids", "expected_sign"), _NEW_CASES, ids=_NEW_IDS)
def test_own_fault_names_sign_in_headline_or_advice(
    payload_pids: dict[str, float],
    obs_pids: dict[str, float],
    expected_sign: str,
) -> None:
    """NEW: each own fault gate contradicts health, names R2 words in headline or advice, and fits 140 chars."""
    del payload_pids
    obs = _obs(obs_pids)
    # T-AUD-1314: _health_contradicted removed; _open_signs is the single list.
    assert shim._reads_healthy(obs) is False
    signs = shim._open_signs(obs)
    assert expected_sign in signs
    out = _translate_to_output(None, {}, False, shim._reads_healthy(obs), (), signs)
    verdict = out["diagnostic_verdict"]
    assert len(verdict["display_headline"]) <= 140
    assert expected_sign in verdict["display_headline"] or expected_sign in verdict["actionable_remediation"]


def test_open_signs_order_and_headline_fit() -> None:
    """NEW: existing signs come first, then EF-001, EF-002, EF-003, then coolant temperature; headline <= 140."""
    obs = _obs(
        {
            "module_voltage_loaded_v": 11.5,
            "dlc_signal_ground_drop_v": 0.35,
            "koeo_map_baro_delta_kpa": 8.0,
            "bidirectional_fuel_response_ok_bool": 0.0,
            "ect_c": 118.0,
        },
        active_mil=True,
    )
    assert shim._open_signs(obs) == (
        "the MIL on",
        "an ECU supply of 11.5 V under load (check battery and charging)",
        "a ground drop of 0.35 V at the diagnostic socket",
        "a KOEO MAP/baro difference of 8 kPa",
        "a failed fuel response at 11.5 V loaded supply",
        "a coolant temperature of 118 C",
    )
    out = _translate_to_output(None, {}, False, False, (), shim._open_signs(obs))
    assert len(out["diagnostic_verdict"]["display_headline"]) <= 140


@pytest.mark.parametrize(("payload_pids", "obs_pids"), _PIN_CASES, ids=_PIN_IDS)
def test_below_gate_keeps_nf001(
    router: RegistryV2Router,
    payload_pids: dict[str, float],
    obs_pids: dict[str, float],
) -> None:
    """PIN: ground drop 0.15 V, MAP/baro 3 kPa and 110 C keep NF-001 at 0.93 with no open sign."""
    out = router.route_case(_clean_payload(**payload_pids))
    verdict = out["diagnostic_verdict"]
    assert verdict["fault_code"] == "NF-001"
    assert verdict["confidence_score"] == pytest.approx(0.93)
    assert len(verdict["display_headline"]) <= 140
    assert shim._open_signs(_obs(obs_pids)) == ()
