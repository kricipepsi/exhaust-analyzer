"""BDD orphan coverage for T-AUD-718 (COMLab_BDD.md lines 172-250).

Covers live scenario :178 ("The same request always produces the same verdict").
The other 7 scenarios in lines 172-250 (:172, :183, :188, :225, :231, :243, :250)
described retired v1 triage/KG paths deleted in T-AUD-148/163/167/170/171/172/173
(ADR-0012) and were retired from COMLab_BDD.md.
"""

from __future__ import annotations

from uuid import UUID

from comlab.core.lab_pipeline_aggregator import LabPipelineAggregator
from comlab.schemas.ingestion import (
    DTCLabPayload,
    FreezeFramePIDs,
    FreezeFrameRecord,
    GasLabPayload,
    OBDLiveDataPayload,
    OrchestratorInboundRequest,
    SessionMetadata,
)
from comlab.schemas.vocabulary import (
    EngineStateBucket,
    FuelSystemStatus,
    HistoricalFaultContext,
    SampleValidity,
    TrimAnalyticsGate,
    VinConfidence,
)


def _fixed_misfire_request() -> OrchestratorInboundRequest:
    """Return a fixed inbound request that triggers a deterministic fault verdict."""
    return OrchestratorInboundRequest(
        metadata=SessionMetadata(
            session_id=UUID("00000000-0000-4000-8000-000000000718"),
            vin_dna_string="1FA6P8CF0HXXXXXXX",
            resolved_horizon="HORIZON_MODERN",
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
        obd_live_data=OBDLiveDataPayload(
            engine_warmed=True,
            total_trim_correction_delta=18.0,
            normalized_obd_lambda=1.0,
            rpm_state_bucket=EngineStateBucket.STABILIZED_IDLE,
            trim_analytics_gate=TrimAnalyticsGate.VALID,
            shrtft1=18.0,
            longft1=0.0,
            mass_airflow_gps=3.5,
            coolant_temp_c=85.0,
            freeze_frame_pids=FreezeFramePIDs(
                calculated_engine_load_pct=25.0,
                freeze_frame_engine_rpm=800,
            ),
        ),
        dtc_lab_output=DTCLabPayload(
            active_mil=True,
            mil_flashing=False,
            confirmed_dtcs=["P0302"],
            pending_dtcs=[],
            permanent_dtcs=[],
            routing_tags=[],
            mode_06_monitors={},
            historical_fault_context=HistoricalFaultContext.UNKNOWN,
            freeze_frame=FreezeFrameRecord(
                calculated_load_pct=25.0,
                engine_rpm=800,
                coolant_temp_c=85.0,
                short_term_ft1=18.0,
                long_term_ft1=0.0,
                manifold_pressure_kpa=35.0,
                vehicle_speed_kmh=0,
                ignition_advance_deg=10.0,
                intake_air_temp_c=20.0,
                maf_gps=3.5,
                throttle_pos_pct=5.0,
                fuel_system_status=FuelSystemStatus.CL,
                barometric_pressure_kpa=101.3,
            ),
        ),
        symptom_dna={},
    )


def test_same_request_run_twice_produces_same_verdict() -> None:
    """BDD :178 — running triage twice on a fixed request yields the same fault and score."""
    aggregator = LabPipelineAggregator()
    req = _fixed_misfire_request()

    # Run the triage pipeline twice on the same fixed request.
    first = aggregator.process(req)
    second = aggregator.process(req)

    assert first.diagnostic_verdict.is_fault_detected is True
    assert first.diagnostic_verdict.confidence_score > 0.0
    assert first.diagnostic_verdict.fault_code == second.diagnostic_verdict.fault_code
    assert (
        first.diagnostic_verdict.confidence_score
        == second.diagnostic_verdict.confidence_score
    )
