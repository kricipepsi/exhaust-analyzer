"""T-AUD-817 (T-AUD-776 D4, twin D5): the ECT rows of OV-001 and OV-004 are GATING, so rpm alone fires no OV rule.

wiki:
- OBD_VOCABULARY §23.1: OV-001 ECT row ge 108 degC, OV-004 ECT row gt 110 degC.
- OBD_VOCABULARY §23.3: ECT < 95 degC is not diagnostic of overheating.
"""

from __future__ import annotations

from typing import Any

from registry.integration_shim import RegistryV2Router


def _payload(ect_c: float, rpm: float) -> dict[str, Any]:
    """Live coolant temperature and freeze-frame rpm (the only `rpm` source of `_PID_DISPATCH`)."""
    return {
        "metadata": {"session_id": "00000000-0000-4000-8000-000000000000"},
        "horizon_ctx": "HORIZON_MODERN",
        "degradation_mode": "FULL_FUSION",
        "gas_lab_output": {
            "chemical_state": "NORMAL",
            "sample_validity": "VALID",
            "gas_hc": 20.0,
            "gas_co": 0.1,
            "gas_co2": 15.0,
            "gas_o2": 0.2,
            "gas_nox": 45.0,
        },
        "obd_live_data": {"normalized_obd_lambda": 1.0, "coolant_temp_c": ect_c},
        "dtc_lab_output": {
            "confirmed_dtcs": [],
            "routing_tags": [],
            "freeze_frame": {"engine_rpm": rpm, "coolant_temp_c": ect_c},
        },
    }


def _scored(ect_c: float, rpm: float) -> set[str]:
    _, diagnostics = RegistryV2Router().route_case_with_diagnostics(_payload(ect_c, rpm))
    return {row["rule_id"] for row in diagnostics["scored_rules"]}


def test_r2a_ect_90_rpm_1200_does_not_fire_ov001() -> None:
    """R2(a): a normal 90 degC engine at 1200 rpm does not score OV-001 on the rpm row alone."""
    assert "OV-001" not in _scored(90.0, 1200.0)


def test_r2b_ect_90_rpm_850_does_not_fire_ov004() -> None:
    """R2(b): a normal 90 degC engine at 850 rpm does not score OV-004 on the rpm row alone."""
    assert "OV-004" not in _scored(90.0, 850.0)


def test_r2c_ect_112_rpm_1200_fires_ov001() -> None:
    """R2(c): ECT 112 degC (ge 108) with rpm 1200 (gt 1000) scores OV-001."""
    assert "OV-001" in _scored(112.0, 1200.0)
