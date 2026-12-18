"""T-AUD-1004: OV-003 requires COOLANT_LEAK_INTERNAL chemistry; severe ECT without it routes to OV-001."""

from __future__ import annotations

from typing import Any

import pytest

from registry.integration_shim import RegistryV2Router


def _payload(
    *,
    ect_c: float,
    chemical_state: str | None = None,
    rpm: float | None = None,
) -> dict[str, Any]:
    gas_lab_output: dict[str, Any] = {"sample_validity": "VALID"}
    if chemical_state is not None:
        gas_lab_output["chemical_state"] = chemical_state

    dtc_lab_output: dict[str, Any] = {"confirmed_dtcs": []}
    if rpm is not None:
        dtc_lab_output["freeze_frame"] = {
            "coolant_temp_c": ect_c,
            "engine_rpm": rpm,
        }

    return {
        "gas_lab_output": gas_lab_output,
        "obd_live_data": {"coolant_temp_c": ect_c},
        "dtc_lab_output": dtc_lab_output,
    }


def _scores_by_rule_id(diagnostics: dict[str, Any]) -> dict[str, float]:
    return {
        entry["rule_id"]: float(entry["score"])
        for entry in diagnostics["scored_rules"]
    }


def test_severe_ect_without_chemistry_routes_to_ov001_not_ov003() -> None:
    """(a) Decisive: no chemical_state, ECT 120, no rpm -> OV-003 absent, winner OV-001."""
    output, diagnostics = RegistryV2Router().route_case_with_diagnostics(
        _payload(ect_c=120.0)  # wiki: OBD_VOCABULARY §23.1 (SEVERE_OVERHEAT > 115 degC)
    )
    scores = _scores_by_rule_id(diagnostics)
    assert "OV-003" not in scores, f"OV-003 must not score without coolant chemistry: {scores}"
    assert diagnostics["winner_rule_id"] == "OV-001"
    assert output["diagnostic_verdict"]["fault_code"] == "OV-001"


def test_severe_ect_with_normal_operation_and_rpm_routes_to_ov001() -> None:
    """(b) Decisive: NORMAL_OPERATION, ECT 120, rpm 1200 -> winner OV-001."""
    output, diagnostics = RegistryV2Router().route_case_with_diagnostics(
        _payload(
            ect_c=120.0,  # wiki: OBD_VOCABULARY §23.1 (SEVERE_OVERHEAT > 115 degC)
            chemical_state="NORMAL_OPERATION",
            rpm=1200.0,  # wiki: OBD_VOCABULARY §23.2 (ECU_COOLING_IDLE > 1000 rpm)
        )
    )
    assert diagnostics["winner_rule_id"] == "OV-001"
    assert output["diagnostic_verdict"]["fault_code"] == "OV-001"


def test_coolant_leak_internal_outscores_ov001() -> None:
    """(c) COOLANT_LEAK_INTERNAL, ECT 120, rpm 1200 -> OV-003 (0.88) > OV-001 (0.85)."""
    _output, diagnostics = RegistryV2Router().route_case_with_diagnostics(
        _payload(
            ect_c=120.0,  # wiki: OBD_VOCABULARY §23.1 (SEVERE_OVERHEAT > 115 degC)
            chemical_state="COOLANT_LEAK_INTERNAL",
            rpm=1200.0,  # wiki: OBD_VOCABULARY §23.2 (ECU_COOLING_IDLE > 1000 rpm)
        )
    )
    scores = _scores_by_rule_id(diagnostics)
    assert scores["OV-003"] == pytest.approx(0.88)  # design weight: R1 ceiling above OV-001 (0.85)
    assert scores["OV-001"] == pytest.approx(0.85)  # design weight: OV-001 confidence_ceiling
    assert scores["OV-003"] > scores["OV-001"]


def test_normal_operation_ect_110_no_rpm_scores_no_ov_rule() -> None:
    """(d) Guard: NORMAL_OPERATION, ECT 110, no rpm -> no OV rule in scored_rules."""
    _output, diagnostics = RegistryV2Router().route_case_with_diagnostics(
        _payload(
            ect_c=110.0,  # wiki: OBD_VOCABULARY §23.1 (between 108 GATING and 115 DEFINITIVE)
            chemical_state="NORMAL_OPERATION",
        )
    )
    ov_rules = [
        entry["rule_id"]
        for entry in diagnostics["scored_rules"]
        if entry["rule_id"].startswith("OV-")
    ]
    assert ov_rules == [], f"Expected no OV rule at ECT 110 under NORMAL_OPERATION, got {ov_rules}"
