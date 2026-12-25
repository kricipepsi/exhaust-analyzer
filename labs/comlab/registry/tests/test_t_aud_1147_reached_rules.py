"""T-AUD-1147: PIN regression tests for reached COMLab slice-2 rules.

Each test pins one REACHED rule from the 21-rule slice-2 audit
(MF-006..VL-003) winning through ``RegistryV2Router.route_case_with_diagnostics``.
"""

from __future__ import annotations

from typing import Any

import pytest

from registry.integration_shim import RegistryV2Router


@pytest.fixture(scope="module")
def router() -> RegistryV2Router:
    return RegistryV2Router()


def _route(router: RegistryV2Router, payload: dict[str, Any]) -> tuple[str, float]:
    _out, diagnostics = router.route_case_with_diagnostics(payload)
    winner = str(diagnostics["winner_rule_id"])
    scores = {str(r["rule_id"]): float(r["score"]) for r in diagnostics["scored_rules"]}
    return winner, scores[winner]


REACHED_CASES: list[tuple[str, dict[str, Any], float]] = [
    (
        "MF-008",
        {
            "gas_lab_output": {
                "sample_validity": "VALID",
                "chemical_state": "EGR_STUCK_OPEN",
            },
        },
        0.90,
    ),
    (
        "MW-001",
        {
            "gas_lab_output": {
                "sample_validity": "VALID",
                "chemical_state": "WORN_PISTON_RINGS",
                "gas_hc": 250.0,  # wiki: GAS_VOCABULARY §2 (hc >= 200 ppm)
                "gas_o2": 0.2,  # wiki: GAS_VOCABULARY §2 (o2 <= 0.5 %)
                "gas_co": 0.2,
                "gas_co2": 15.0,
            },
        },
        0.95,
    ),
    (
        "MW-003",
        {
            "gas_lab_output": {
                "sample_validity": "VALID",
                "chemical_state": "COOLANT_LEAK_INTERNAL",
                "gas_hc": 350.0,
                "gas_co": 0.2,
                "gas_co2": 11.0,
                "gas_o2": 0.5,
            },
            "obd_live_data": {
                "coolant_temp_c": 112.0,  # wiki: OBD_VOCABULARY §8 (ect_c > 110 degC)
            },
        },
        0.95,
    ),
    (
        "MW-004",
        {
            "gas_lab_output": {
                "sample_validity": "VALID",
                "chemical_state": "WORN_ENGINE",
                "gas_hc": 180.0,
                "gas_co": 0.3,
                "gas_co2": 13.5,
                "gas_o2": 0.2,
            },
        },
        0.80,
    ),
    (
        "MW-008",
        {
            "gas_lab_output": {
                "sample_validity": "VALID",
                "chemical_state": "POA_SIGNATURE",
                "gas_hc": 600.0,  # wiki: planning/OilburnCases.md §P_NEW_11 (hc >= 500 ppm)
                "high_idle_hc": 150.0,  # wiki: planning/OilburnCases.md §P_NEW_11 (< 250 ppm)
                "lambda_chem": 0.92,  # wiki: planning/OilburnCases.md §P_NEW_11 (< 0.94)
                "gas_co": 2.0,
                "gas_co2": 13.0,
                "gas_o2": 0.3,
            },
        },
        0.97,
    ),
    (
        "MW-009",
        {
            "gas_lab_output": {
                "sample_validity": "VALID",
                "chemical_state": "POA_SIGNATURE",
                "gas_hc": 600.0,  # wiki: planning/OilburnCases.md §P_NEW_13 (hc >= 500 ppm)
                "gas_co": 0.05,  # wiki: planning/OilburnCases.md §P_NEW_13 (co < 0.1 %)
                "lambda_chem": 1.0,  # wiki: planning/OilburnCases.md §P_NEW_13 (<= 1.01)
                "lambda_combustion": 1.0,  # wiki: planning/OilburnCases.md §P_NEW_13 (>= 0.99)
                "high_idle_hc": 100.0,  # wiki: planning/OilburnCases.md §P_NEW_13 (< 200 ppm)
                "gas_co2": 15.0,
                "gas_o2": 0.2,
            },
        },
        1.00,
    ),
    (
        "MW-010",
        {
            "gas_lab_output": {
                "sample_validity": "VALID",
                "chemical_state": "GDI_INTAKE_VALVE_CARBON",
            },
        },
        0.90,
    ),
    (
        "NS-003",
        {
            "routing_directive": {"suppress_gaslab": True},
            "gas_lab_output": {
                "sample_validity": "VALID",
                "chemical_state": "INCOMPLETE_COMBUSTION",
                "gas_co": 0.5,
                "gas_co2": 6.0,  # wiki: GAS_VOCABULARY §2 (co2 < 8.0 %)
            },
            "dtc_lab_output": {
                "confirmed_dtcs": [],
                "freeze_frame": {"engine_rpm": 220.0},  # wiki: OBD_VOCABULARY §5 (rpm < 400)
            },
        },
        0.80,
    ),
    (
        "OV-002",
        {
            "gas_lab_output": {
                "sample_validity": "VALID",
                "chemical_state": "NORMAL_OPERATION",
            },
            "obd_live_data": {
                "coolant_temp_c": 108.0,  # wiki: OBD_VOCABULARY §23.1 (ect_c > 105 degC)
            },
            "dtc_lab_output": {"confirmed_dtcs": ["P0217"]},
        },
        0.80,
    ),
    (
        "SF-003",
        {
            "gas_lab_output": {
                "sample_validity": "VALID",
                "chemical_state": "NORMAL_OPERATION",
            },
            "perception_result": {
                "lambda_perception_delta": 0.08,  # wiki: T-FX-6 §PerceptionContradictionResult
                "guard_suppressed": False,
                "bias_verdict": None,
                "qualifiers": [],
            },
            "dtc_lab_output": {
                "confirmed_dtcs": ["P0132"],
                "freeze_frame": {"o2_voltage_b1s1": 0.95},  # wiki: OBD_VOCABULARY §12.1 (> 0.9 V)
            },
        },
        0.90,
    ),
    (
        "SF-005",
        {
            "gas_lab_output": {
                "sample_validity": "VALID",
                "chemical_state": "TIMING_RETARDED",
            },
            "dtc_lab_output": {
                "confirmed_dtcs": [],
                "freeze_frame": {"manifold_pressure_kpa": 25.0},  # wiki: OBD_VOCABULARY §3 (< 30 kPa)
            },
        },
        0.75,
    ),
    (
        "SF-006",
        {
            "gas_lab_output": {
                "sample_validity": "VALID",
                "chemical_state": "TIMING_RETARDED",
            },
            "obd_live_data": {
                "coolant_temp_c": 50.0,  # wiki: OBD_VOCABULARY §11.4 (<= 60 degC)
            },
        },
        0.70,
    ),
    (
        "SF-007",
        {
            "gas_lab_output": {
                "sample_validity": "VALID",
                "chemical_state": "TIMING_RETARDED",
            },
            "dtc_lab_output": {
                "confirmed_dtcs": ["P0053"],
                "freeze_frame": {"o2_voltage_b1s1": 0.1},  # wiki: OBD_VOCABULARY §12.1 (<= 0.2 V)
            },
        },
        0.65,
    ),
    (
        "SF-009",
        {
            "gas_lab_output": {
                "sample_validity": "VALID",
                "chemical_state": "NORMAL_OPERATION",
            },
            "perception_result": {
                "lambda_perception_delta": 0.08,  # wiki: T-FX-6 §PerceptionContradictionResult
                "guard_suppressed": False,
                "bias_verdict": None,
                "qualifiers": [],
            },
            "dtc_lab_output": {
                "confirmed_dtcs": ["P0131"],
                "freeze_frame": {"o2_voltage_b1s1": 0.1},  # wiki: OBD_VOCABULARY §12.1 (< 0.2 V)
            },
        },
        0.90,
    ),
    (
        "VL-003",
        {
            "gas_lab_output": {
                "sample_validity": "VALID",
                "chemical_state": "LEAN_MIXTURE",
                "lambda_chem": 1.1,
            },
            "obd_live_data": {
                "longft1": 0.0,
                "shrtft1": 10.0,  # wiki: OBD_VOCABULARY §2 (>= 10 %)
                "koeo_map_baro_delta_kpa": 8.0,  # wiki: C3 KOEO MAP-baro gate (>= 5 kPa)
            },
            "dtc_lab_output": {
                "confirmed_dtcs": [],
                "freeze_frame": {"manifold_pressure_kpa": 85.0},  # wiki: OBD_VOCABULARY §3 (> 80 kPa)
            },
        },
        0.90,
    ),
]


@pytest.mark.parametrize(
    ("rule_id", "payload", "expected_score"),
    REACHED_CASES,
    ids=[case[0] for case in REACHED_CASES],
)
def test_pin_reached_rule_wins(
    router: RegistryV2Router,
    rule_id: str,
    payload: dict[str, Any],
    expected_score: float,
) -> None:
    """PIN: each REACHED slice-2 rule wins on its documented input."""
    winner, score = _route(router, payload)
    assert winner == rule_id, f"Expected {rule_id} to win, got {winner} ({score})"
    assert score == pytest.approx(expected_score)
