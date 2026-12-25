"""T-AUD-1124: CT-005 (VVT solenoid or wiring fault) takes only actuator circuit codes.

Non-circuit VVT codes (timing performance P0011/P0014/P0021 and crank/cam correlation P0016/P0019)
on healthy gas must not return CT-005. Circuit codes (P0010, P0013, P0020, P0023) keep CT-005.
Tags: NEW fails on BASE, PIN passes on both.
"""

from __future__ import annotations

import json
import pathlib

import pytest

from registry.integration_shim import RegistryV2Router

_CAM_TIMING_FILE = pathlib.Path(__file__).resolve().parent.parent / "rules" / "cam_timing.json"

_CIRCUIT_CODES = ["P0010", "P0013", "P0020", "P0023"]
_CT007_CODES = {
    "P0011",
    "P0012",
    "P0014",
    "P0015",
    "P0016",
    "P0017",
    "P0018",
    "P0019",
    "P0021",
    "P0022",
    "P0024",
    "P0025",
}

_METADATA = {
    "basic": {"vin_confidence": "NONE"},
    "high": {
        "vin_confidence": "HIGH",
        "engine_displacement_liters": 2.0,
        "cylinder_count_decoded": 4,
        "has_catalyst": True,
    },
}


def _winner(code: str, mode: str) -> str | None:
    payload = {
        "metadata": dict(_METADATA[mode]),
        "gas_lab_output": {
            "chemical_state": "NORMAL_OPERATION",
            "sample_validity": "VALID",
            "gas_hc": 15.0,
            "gas_co": 0.05,
            "gas_co2": 15.2,
            "gas_o2": 0.2,
            "gas_nox": 20.0,
        },
        "obd_live_data": {
            "shrtft1": 0.0,
            "longft1": 0.0,
        },
        "dtc_lab_output": {
            "confirmed_dtcs": [code],
            "routing_tags": ["VVT_HISTORY"],
        },
    }
    return RegistryV2Router().route_case_with_diagnostics(payload)[1]["winner_rule_id"]


@pytest.mark.parametrize("mode", ["basic", "high"])
@pytest.mark.parametrize("code", ["P0011", "P0014", "P0016", "P0019", "P0021"])  # NEW
def test_non_circuit_code_on_healthy_gas_not_ct005(mode: str, code: str) -> None:
    assert _winner(code, mode) != "CT-005"


@pytest.mark.parametrize("mode", ["basic", "high"])
@pytest.mark.parametrize("code", ["P0010", "P0023"])  # PIN
def test_circuit_code_on_healthy_gas_keeps_ct005(mode: str, code: str) -> None:
    assert _winner(code, mode) == "CT-005"


def test_ct005_code_list_equals_r1() -> None:  # NEW (fails on BASE where CT-005 holds P0010-P0025)
    data = json.loads(_CAM_TIMING_FILE.read_text(encoding="utf-8"))
    by_id = {rule["rule_id"]: rule for rule in data["rules"]}
    assert by_id["CT-005"]["dtc_evidence"][0]["dtc_codes"] == _CIRCUIT_CODES
    assert set(by_id["CT-007"]["dtc_evidence"][0]["dtc_codes"]) == _CT007_CODES
