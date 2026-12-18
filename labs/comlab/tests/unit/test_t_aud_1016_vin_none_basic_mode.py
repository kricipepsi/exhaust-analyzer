"""Regression tests for T-AUD-1016: VIN confidence NONE proceeds in basic mode.

With Stage A fatal gates enabled, ``vin_confidence="NONE"`` must not abort with
``ERR-ABORT-004`` / ``FATAL_INCOMPLETE``; it is diagnosed in basic mode.
Invalid sample validity (``ERR-ABORT-001``) must still abort as ``FATAL_INCOMPLETE``.

Source: T-AUD-1016 (T-AUD-885 survey / T-AUD-671 D2).
"""

from __future__ import annotations

from uuid import uuid4

from comlab.core.lab_pipeline_aggregator import LabPipelineAggregator
from comlab.schemas.ingestion import OrchestratorInboundRequest


def _valid_warm_payload() -> dict:
    """Return a minimal valid warm ``OrchestratorInboundRequest`` dict."""
    return {
        "metadata": {
            "session_id": str(uuid4()),
            "vin_dna_string": "1FA6P8CF0HXXXXXXX",
            "resolved_horizon": "HORIZON_MODERN",
            "cylinder_count": 4,
            "vin_confidence": "NONE",
        },
        "gas_lab_output": {
            "chemical_state": "NORMAL_OPERATION",
            "gas_co": 0.5,
            "gas_hc": 50,
            "gas_co2": 14.0,
            "gas_o2": 1.0,
            "gas_nox": 200,
            "lambda_chem": 1.0,
            "sample_validity": "VALID",
        },
        "obd_live_data": {
            "engine_warmed": True,
            "total_trim_correction_delta": -5.0,
            "ve_pct": 75.0,
            "ve_validity": "VALID",
            "rpm_state_bucket": "STABILIZED_IDLE",
            "trim_analytics_gate": "VALID",
            "o2_failure_mode": "STUCK_LEAN",
            "maf_status": "REAL_SENSOR_FEED",
            "map_status": "REAL_SENSOR_FEED",
        },
        "dtc_lab_output": {
            "active_mil": False,
            "mil_flashing": False,
            "confirmed_dtcs": [],
            "pending_dtcs": [],
            "permanent_dtcs": [],
            "routing_tags": [],
            "mode_06_monitors": {},
            "historical_fault_context": "UNKNOWN",
            "freeze_frame": {
                "fuel_system_status": "CL",
                "engine_rpm": 750,
                "vehicle_speed_kmh": 0,
                "coolant_temp_c": 90.0,
                "intake_air_temp_c": 25.0,
                "throttle_pos_pct": 5.0,
                "calculated_load_pct": 20.0,
                "maf_gps": 3.5,
                "manifold_pressure_kpa": 30.0,
                "short_term_ft1": -3.0,
                "long_term_ft1": -5.0,
                "ignition_advance_deg": 10.0,
                "o2_voltage_b1s1": 0.45,
            },
        },
        "symptom_dna": {},
    }


def test_vin_none_does_not_abort_with_fatal_gates_on() -> None:
    """Decisive: valid warm request with vin_confidence=NONE does not abort."""
    request = OrchestratorInboundRequest.model_validate(_valid_warm_payload())

    result = LabPipelineAggregator(enable_fatal_gates=True).process(request)

    assert result.execution_meta.degradation_mode != "FATAL_INCOMPLETE"
    assert result.diagnostic_verdict.fault_code != "ERR-ABORT-004"


def test_vin_none_invalid_sample_still_aborts_err_abort_001() -> None:
    """Guard: same request with sample_validity=INVALID still aborts ERR-ABORT-001."""
    payload = _valid_warm_payload()
    payload["gas_lab_output"]["sample_validity"] = "INVALID"
    request = OrchestratorInboundRequest.model_validate(payload)

    result = LabPipelineAggregator(enable_fatal_gates=True).process(request)

    assert result.execution_meta.degradation_mode == "FATAL_INCOMPLETE"
    assert result.diagnostic_verdict.fault_code == "ERR-ABORT-001"
