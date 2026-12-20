"""BDD orphan coverage for T-AUD-756 (COMLab_BDD.md lines 262-339 at ffdc5aa1).

Covers the 5 live scenarios in that slice:
- :223 (ffdc5aa1:262) A second operating point promotes the delta-matched family
- :229 (ffdc5aa1:268) Without a second frame the path is single-point
- :258 (ffdc5aa1:297) Trim evidence is suppressed outside closed loop
- :263 (ffdc5aa1:302) Trim analytics blocked upstream are not used
- :300 (ffdc5aa1:339) A legacy car without a scanner degrades to gas-dominant

The other 3 scenarios (VE evidence gate :253/ffdc5aa1:292 and ECU hardware
digital-lie :275,:282/ffdc5aa1:314,:321) described modules deleted in
T-AUD-186 and T-AUD-188 and were retired from COMLab_BDD.md.
"""

from __future__ import annotations

from typing import Any
from uuid import UUID

import pytest

import registry.integration_shim as registry_shim
from comlab.analytics.delta_engine import DeltaEngine, DeltaSignature
from comlab.core.lab_pipeline_aggregator import LabPipelineAggregator
from comlab.schemas.ingestion import (
    DTCLabPayload,
    FreezeFrameRecord,
    GasLabPayload,
    OBDLiveDataPayload,
    OrchestratorInboundRequest,
    SecondOperatingPointFrame,
    SessionMetadata,
)
from comlab.schemas.vocabulary import (
    AirMeteringStrategy,
    EngineStateBucket,
    FuelSystemStatus,
    HistoricalFaultContext,
    InductionType,
    SampleValidity,
    TrimAnalyticsGate,
    VinConfidence,
)


def _delta_request(*, with_second_point: bool) -> OrchestratorInboundRequest:
    """Build a valid inbound request with an optional second operating point."""
    second_point: SecondOperatingPointFrame | None = None
    if with_second_point:
        second_point = SecondOperatingPointFrame(
            rpm_state_bucket=EngineStateBucket.REGULATORY_HIGH_IDLE,
            engine_rpm=4000,  # wiki: delta-relations/01 — ΔTrim stress-idle band
            total_trim_correction_delta=-20.0,
            sample_validity=SampleValidity.VALID,
            rpm_stable=True,
            air_metering_strategy=AirMeteringStrategy.MAF_ONLY,
            induction_type=InductionType.TURBOCHARGED,
        )
    return OrchestratorInboundRequest(
        metadata=SessionMetadata(
            session_id=UUID("00000000-0000-4000-8000-000000000756"),
            vin_dna_string="1FA6P8CF0HXXXXXXX",
            resolved_horizon="HORIZON_MODERN",
            cylinder_count=4,
            vin_confidence=VinConfidence.HIGH,
        ),
        gas_lab_output=GasLabPayload(
            chemical_state="NORMAL_OPERATION",
            gas_co=0.1,
            gas_hc=15,
            gas_co2=14.5,
            gas_o2=0.3,
            gas_nox=10,
            lambda_chem=1.0,
            sample_validity=SampleValidity.VALID,
        ),
        obd_live_data=OBDLiveDataPayload(
            engine_warmed=True,
            total_trim_correction_delta=0.0,
            normalized_obd_lambda=1.0,
            rpm_state_bucket=EngineStateBucket.STABILIZED_IDLE,
            trim_analytics_gate=TrimAnalyticsGate.VALID,
            shrtft1=0.0,
            longft1=0.0,
            mass_airflow_gps=3.5,
            coolant_temp_c=85.0,
        ),
        dtc_lab_output=DTCLabPayload(
            active_mil=False,
            mil_flashing=False,
            confirmed_dtcs=[],
            pending_dtcs=[],
            permanent_dtcs=[],
            routing_tags=[],
            mode_06_monitors={},
            historical_fault_context=HistoricalFaultContext.UNKNOWN,
            freeze_frame=FreezeFrameRecord(
                calculated_load_pct=20.0,
                engine_rpm=750,
                coolant_temp_c=85.0,
                short_term_ft1=0.0,
                long_term_ft1=0.0,
                manifold_pressure_kpa=32.0,
                vehicle_speed_kmh=0,
                ignition_advance_deg=12.0,
                intake_air_temp_c=22.0,
                maf_gps=3.5,
                throttle_pos_pct=4.0,
                fuel_system_status=FuelSystemStatus.CL,
                barometric_pressure_kpa=101.3,
            ),
        ),
        symptom_dna={},
        second_operating_point=second_point,
    )


def _delta_aggregator(*, enable_delta: bool) -> LabPipelineAggregator:
    """Return an aggregator with the v2 delta consumer toggled by *enable_delta*."""
    return LabPipelineAggregator(enable_delta_v2=enable_delta)


def _stub_v2_output(*, rule_id: str, family: str, score: float) -> dict[str, Any]:
    return {
        "session_id": "00000000-0000-4000-8000-000000000756",
        "execution_meta": {
            "resolved_horizon": "HORIZON_MODERN",
            "degradation_mode": "FULL_FUSION",
            "processing_confidence_rating": "HIGH_ASSURANCE",
            "vin_confidence": "HIGH",
            "lab_routing_directive": {
                "suppress_gaslab": False,
                "suppress_obd_live_pids": False,
                "suppress_mode06_ui": False,
                "cold_start_mode": False,
                "reasons": [],
            },
        },
        "diagnostic_verdict": {
            "is_fault_detected": True,
            "fault_code": rule_id,
            "fault_name": rule_id,
            "fault_family": family,
            "display_headline": rule_id,
            "confidence_score": score,
            "actionable_remediation": "test",
            "differential_siblings": [],
        },
        "performance_analytics": {
            "kinetic_power_loss_pct": 0.0,
            "catalyst_efficiency_index_pct": None,
            "lambda_perception_delta": 0.0,
            "o2_sensor_bias_verdict": None,
            "severity_level": "WARNING_DEGRADED_PERFORMANCE",
        },
        "fault_enrichment": {
            "component_group": "engine",
            "impacted_subsystems": [],
            "mechanical_failure_mode": rule_id,
            "ui_remediation_steps": ["test"],
            "editor_severity_hint": None,
        },
        "user_input_echo_audit": {
            "submitted_at": "2026-06-20T00:00:00Z",
            "groups": [],
        },
    }


def test_second_operating_point_promotes_delta_matched_family(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """BDD :223 — a valid second_operating_point produces a DeltaSignature and promotes its family."""
    rules = [
        {"rule_id": "VL-001", "fault_family": "vacuum_leak", "score": 0.85},
        {"rule_id": "LC-001", "fault_family": "lean_condition", "score": 0.75},
    ]

    def route_stub(_payload: dict[str, Any]) -> tuple[dict[str, Any], dict[str, Any]]:
        top = rules[0]
        return (
            _stub_v2_output(
                rule_id=str(top["rule_id"]),
                family=str(top["fault_family"]),
                score=float(top["score"]),
            ),
            {
                "scored_rules": [dict(r) for r in rules],
                "pruned_rules": [],
                "winner_rule_id": str(top["rule_id"]),
            },
        )

    def render_stub(
        _payload: dict[str, Any],
        rule_id: str,
        score: float,
    ) -> dict[str, Any]:
        family = next(str(r["fault_family"]) for r in rules if r["rule_id"] == rule_id)
        return _stub_v2_output(rule_id=rule_id, family=family, score=score)

    monkeypatch.setattr(registry_shim, "route_case_with_diagnostics", route_stub)
    monkeypatch.setattr(registry_shim, "render_ranked_rule", render_stub)

    request = _delta_request(with_second_point=True)
    signature = DeltaEngine.compute_delta_signature(request)

    assert isinstance(signature, DeltaSignature)
    assert signature.present is True
    assert signature.target_fault_family == "lean_condition"

    output = _delta_aggregator(enable_delta=True).process(request)

    assert output.diagnostic_verdict.fault_family == "lean_condition"
    assert output.diagnostic_verdict.fault_code == "LC-001"
    assert output.diagnostic_verdict.confidence_score > 0.85


def test_without_second_frame_path_is_single_point() -> None:
    """BDD :229 — without second_operating_point, DeltaEngine emits SINGLE_POINT while pipeline does not."""
    request = _delta_request(with_second_point=False)

    signature = DeltaEngine.compute_delta_signature(request)
    assert signature.present is False
    assert signature.degradation_mode == "SINGLE_POINT"

    delta_result = _delta_aggregator(enable_delta=True).process(request)
    single_result = _delta_aggregator(enable_delta=False).process(request)

    assert delta_result.execution_meta.degradation_mode != "SINGLE_POINT"
    assert delta_result.execution_meta.degradation_mode == "FULL_FUSION"
    assert (
        delta_result.diagnostic_verdict.fault_code
        == single_result.diagnostic_verdict.fault_code
    )
    assert (
        delta_result.diagnostic_verdict.confidence_score
        == single_result.diagnostic_verdict.confidence_score
    )


def test_trim_evidence_suppressed_outside_closed_loop() -> None:
    """BDD :258 — fuel_system_status=OL_FAULT suppresses live trim resolution."""
    open_loop_payload: dict[str, Any] = {
        "obd_live_data": {
            "shrtft1": 18.0,
            "longft1": 16.0,
            "fuel_system_status": "OL_FAULT",
        }
    }
    closed_loop_payload: dict[str, Any] = {
        "obd_live_data": {
            "shrtft1": 18.0,
            "longft1": 16.0,
            "fuel_system_status": "CL",
        }
    }

    assert registry_shim._open_loop(open_loop_payload["obd_live_data"]) is True
    assert registry_shim._resolve_pid_from_payload(open_loop_payload, "shrtft1") is None
    assert registry_shim._resolve_pid_from_payload(open_loop_payload, "longft1") is None
    assert registry_shim._resolve_pid_from_payload(closed_loop_payload, "shrtft1") == 18.0
    assert registry_shim._resolve_pid_from_payload(closed_loop_payload, "longft1") == 16.0


def test_trim_analytics_blocked_upstream_are_not_used() -> None:
    """BDD :263 — non-VALID trim_analytics_gate (e.g. ENGINE_COLD) drops live trims."""
    blocked_payload: dict[str, Any] = {
        "obd_live_data": {
            "shrtft1": 18.0,
            "longft1": 16.0,
            "trim_analytics_gate": "ENGINE_COLD",
        }
    }
    valid_payload: dict[str, Any] = {
        "obd_live_data": {
            "shrtft1": 18.0,
            "longft1": 16.0,
            "trim_analytics_gate": "VALID",
        }
    }

    assert registry_shim._trims_blocked(blocked_payload["obd_live_data"]) is True
    assert registry_shim._resolve_pid_from_payload(blocked_payload, "shrtft1") is None
    assert registry_shim._resolve_pid_from_payload(blocked_payload, "longft1") is None
    assert registry_shim._resolve_pid_from_payload(valid_payload, "shrtft1") == 18.0
    assert registry_shim._resolve_pid_from_payload(valid_payload, "longft1") == 16.0


def test_legacy_car_without_scanner_degrades_to_gas_dominant() -> None:
    """BDD :300 — legacy request with obd_live_data=None degrades to GAS_DOMINANT with chemistry verdict."""
    request = OrchestratorInboundRequest(
        metadata=SessionMetadata(
            session_id=UUID("00000000-0000-4000-8000-000000000757"),
            vin_dna_string="1FA6P8CF0HXXXXXXX",
            resolved_horizon="HORIZON_LEGACY",
            cylinder_count=4,
            vin_confidence=VinConfidence.HIGH,
        ),
        gas_lab_output=GasLabPayload(
            chemical_state="IGNITION_MISFIRE",
            gas_co=0.1,
            gas_hc=450,
            gas_co2=13.5,
            gas_o2=2.8,
            gas_nox=10,
            lambda_chem=1.12,
            sample_validity=SampleValidity.VALID,
        ),
        obd_live_data=None,
        dtc_lab_output=None,
        symptom_dna={},
    )

    result = LabPipelineAggregator().process(request)

    assert result.execution_meta.degradation_mode == "GAS_DOMINANT"
    assert result.diagnostic_verdict.is_fault_detected is True
    assert result.diagnostic_verdict.confidence_score > 0.0
    assert result.execution_meta.processing_confidence_rating == "DEGRADED_ASSURANCE"
