"""T-AUD-1127: a low ECU supply under load (< 12.0 V) or an out-of-band rail withholds the clean verdict.

Clean gas with module_voltage_loaded_v < 12.0 V or RAIL_OUT_OF_BAND on control_module_voltage_v must not
certify NF-001 (0.93) and must name the supply issue within the 140-character headline limit.
Tags: NEW fails on BASE; PIN passes on BASE and after.
"""

from __future__ import annotations

import pytest

import registry.integration_shim as shim
from comlab.core.lab_pipeline_aggregator import LabPipelineAggregator
from comlab.schemas.ingestion import OrchestratorInboundRequest
from registry.integration_shim import RegistryV2Router

_SID = "7a1d8b2e-1127-4c1e-9f0a-1b2c3d4e5f60"
_EXPECTED_RAIL_SIGN = "an ECU supply outside 12.0-15.0 V (check battery and charging)"


def _clean_payload(*, module_voltage_loaded_v: float | None = None) -> dict:
    obd: dict[str, object] = {
        "normalized_obd_lambda": 1.0,
        "shrtft1": 0.0,
        "longft1": 0.0,
        "coolant_temp_c": 90.0,
        "trim_analytics_gate": "VALID",
        "fuel_system_status": "CL",
    }
    if module_voltage_loaded_v is not None:
        obd["module_voltage_loaded_v"] = module_voltage_loaded_v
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


def _clean_request(
    *,
    control_module_voltage_v: float | None = None,
    module_voltage_loaded_v: float | None = None,
) -> OrchestratorInboundRequest:
    obd: dict[str, object] = {
        "engine_warmed": True,
        "total_trim_correction_delta": 0.0,
        "shrtft1": 0.0,
        "longft1": 0.0,
        "coolant_temp_c": 90.0,
        "normalized_obd_lambda": 1.0,
        "rpm_state_bucket": "STABILIZED_IDLE",
        "trim_analytics_gate": "VALID",
        "fuel_system_status": "CL",
    }
    if control_module_voltage_v is not None:
        obd["control_module_voltage_v"] = control_module_voltage_v
    if module_voltage_loaded_v is not None:
        obd["module_voltage_loaded_v"] = module_voltage_loaded_v
    return OrchestratorInboundRequest.model_validate(
        {
            "metadata": {
                "session_id": _SID,
                "vin_dna_string": "WVWZZZ1JZXW000001",
                "resolved_horizon": "HORIZON_MODERN",
                "cylinder_count": 4,
            },
            "gas_lab_output": {
                "chemical_state": "NORMAL_OPERATION",
                "gas_co": 0.05,
                "gas_hc": 15.0,
                "gas_co2": 15.2,
                "gas_o2": 0.2,
                "gas_nox": 20.0,
                "lambda_chem": 1.0,
                "sample_validity": "VALID",
            },
            "obd_live_data": obd,
            "dtc_lab_output": {
                "confirmed_dtcs": [],
                "pending_dtcs": [],
                "permanent_dtcs": [],
                "active_mil": False,
                "mil_flashing": False,
                "routing_tags": [],
                "historical_fault_context": "UNKNOWN",
                "freeze_frame": {
                    "calculated_load_pct": 20.0,
                    "engine_rpm": 800,
                    "coolant_temp_c": 90.0,
                    "short_term_ft1": 0.0,
                    "long_term_ft1": 0.0,
                    "manifold_pressure_kpa": 32.0,
                    "vehicle_speed_kmh": 0,
                    "ignition_advance_deg": 12.0,
                    "intake_air_temp_c": 25.0,
                    "maf_gps": 2.5,
                    "throttle_pos_pct": 5.0,
                    "fuel_system_status": "CL",
                },
            },
            "symptom_dna": {},
        }
    )


@pytest.fixture(scope="module")
def router() -> RegistryV2Router:
    return RegistryV2Router()


@pytest.mark.parametrize(
    ("voltage", "expected_sign"),
    [
        (11.0, "an ECU supply of 11 V under load (check battery and charging)"),
        (11.9, "an ECU supply of 11.9 V under load (check battery and charging)"),
    ],
    ids=["loaded_11_0v", "loaded_11_9v"],
)
def test_low_loaded_supply_withholds_nf001_and_names_supply(
    router: RegistryV2Router, voltage: float, expected_sign: str
) -> None:
    """NEW: loaded ECU supply below 12.0 V withholds NF-001 and names the supply within 140 chars."""
    out = router.route_case(_clean_payload(module_voltage_loaded_v=voltage))
    verdict = out["diagnostic_verdict"]
    assert verdict["fault_code"] != "NF-001"
    assert out["performance_analytics"]["severity_level"] == "NOT_ASSESSED"
    assert expected_sign in verdict["display_headline"]
    assert len(verdict["display_headline"]) <= 140


@pytest.mark.parametrize("voltage", [11.0, 15.2], ids=["rail_11_0v", "rail_15_2v"])
def test_rail_out_of_band_withholds_nf001_and_names_rail(voltage: float) -> None:
    """NEW: control_module_voltage_v outside 12.0-15.0 V withholds NF-001 and names _RAIL_SIGN within 140 chars."""
    result = LabPipelineAggregator(enable_vpwr_gate=True).process(
        _clean_request(control_module_voltage_v=voltage)
    )
    verdict = result.diagnostic_verdict
    assert verdict.fault_code != "NF-001"
    assert result.performance_analytics.severity_level == "NOT_ASSESSED"
    assert shim._RAIL_SIGN == _EXPECTED_RAIL_SIGN
    assert shim._RAIL_SIGN in verdict.display_headline
    assert len(verdict.display_headline) <= 140


def test_loaded_and_rail_together_headline_fits_140() -> None:
    """NEW: both low loaded voltage and out-of-band rail still withhold NF-001 and keep headline <= 140 chars."""
    result = LabPipelineAggregator(enable_vpwr_gate=True).process(
        _clean_request(control_module_voltage_v=11.0, module_voltage_loaded_v=11.0)
    )
    verdict = result.diagnostic_verdict
    assert verdict.fault_code != "NF-001"
    assert result.performance_analytics.severity_level == "NOT_ASSESSED"
    assert len(verdict.display_headline) <= 140
    assert "an ECU supply of 11 V under load (check battery and charging)" in verdict.fault_name
    assert shim._RAIL_SIGN in verdict.fault_name


@pytest.mark.parametrize("voltage", [12.0, 12.6], ids=["loaded_12_0v", "loaded_12_6v"])
def test_in_band_loaded_supply_keeps_nf001(router: RegistryV2Router, voltage: float) -> None:
    """PIN: loaded ECU supply of 12.0 V and above keeps NF-001 at 0.93."""
    out = router.route_case(_clean_payload(module_voltage_loaded_v=voltage))
    verdict = out["diagnostic_verdict"]
    assert verdict["fault_code"] == "NF-001"
    assert verdict["confidence_score"] == pytest.approx(0.93)
    assert len(verdict["display_headline"]) <= 140


def test_in_band_rail_keeps_nf001() -> None:
    """PIN: in-band control_module_voltage_v (13.8 V) keeps NF-001 at 0.93."""
    result = LabPipelineAggregator(enable_vpwr_gate=True).process(
        _clean_request(control_module_voltage_v=13.8)
    )
    verdict = result.diagnostic_verdict
    assert verdict.fault_code == "NF-001"
    assert verdict.confidence_score == pytest.approx(0.93)
    assert len(verdict.display_headline) <= 140
