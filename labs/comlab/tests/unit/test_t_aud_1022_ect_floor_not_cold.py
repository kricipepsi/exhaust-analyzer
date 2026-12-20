"""Regression tests for T-AUD-1022: ECT at J1979 floor (-40 C) is not a cold engine.

When ``LabPipelineAggregator(enable_fatal_gates=True)`` evaluates Stage A
``ERR-ABORT-002``, a coolant temperature at or below the SAE J1979 PID 0105
floor (-40.0 C, open-circuit reading) must not abort the session as a cold
engine, while a plausible cold reading (20.0 C) must still abort with
``FATAL_INCOMPLETE`` / ``ERR-ABORT-002``.
"""

from __future__ import annotations

from typing import Any
from uuid import uuid4

from comlab.core.lab_pipeline_aggregator import LabPipelineAggregator
from comlab.schemas.ingestion import OrchestratorInboundRequest


def _minimal_valid_payload() -> dict[str, Any]:
    """Return a dict matching tests/unit/test_fatal_gate_wiring.py."""
    return {
        "metadata": {
            "session_id": str(uuid4()),
            "vin_dna_string": "1FA6P8CF0HXXXXXXX",
            "resolved_horizon": "HORIZON_MODERN",
            "cylinder_count": 4,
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


def test_ect_floor_does_not_abort_as_cold_engine() -> None:
    """Decisive (a): ECT at J1979 floor (-40.0 C) with engine_warmed=False proceeds."""
    payload = _minimal_valid_payload()
    payload["obd_live_data"]["engine_warmed"] = False
    payload["obd_live_data"]["coolant_temp_c"] = -40.0
    request = OrchestratorInboundRequest.model_validate(payload)

    result = LabPipelineAggregator(enable_fatal_gates=True).process(request)

    assert result.execution_meta.degradation_mode != "FATAL_INCOMPLETE"


def test_plausible_cold_ect_still_aborts_err_abort_002() -> None:
    """Guard (b): plausible cold ECT (20.0 C) with engine_warmed=False still aborts ERR-ABORT-002."""
    payload = _minimal_valid_payload()
    payload["obd_live_data"]["engine_warmed"] = False
    payload["obd_live_data"]["coolant_temp_c"] = 20.0
    request = OrchestratorInboundRequest.model_validate(payload)

    result = LabPipelineAggregator(enable_fatal_gates=True).process(request)

    assert result.execution_meta.degradation_mode == "FATAL_INCOMPLETE"
    assert result.diagnostic_verdict.fault_code == "ERR-ABORT-002"
