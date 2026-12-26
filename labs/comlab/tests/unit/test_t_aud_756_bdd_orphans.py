"""BDD orphan coverage for T-AUD-756 (COMLab_BDD.md lines 262-339 at ffdc5aa1).

Covers the 3 live scenarios in that slice:
- :258 (ffdc5aa1:297) Trim evidence is suppressed outside closed loop
- :263 (ffdc5aa1:302) Trim analytics blocked upstream are not used
- :300 (ffdc5aa1:339) A legacy car without a scanner degrades to gas-dominant

The two delta-engine scenarios (:223, :229) went with the engine (T-AUD-1317).
The other 3 scenarios (VE evidence gate :253/ffdc5aa1:292 and ECU hardware
digital-lie :275,:282/ffdc5aa1:314,:321) described modules deleted in
T-AUD-186 and T-AUD-188 and were retired from COMLab_BDD.md.
"""

from __future__ import annotations

from typing import Any
from uuid import UUID

import registry.integration_shim as registry_shim
from comlab.core.lab_pipeline_aggregator import LabPipelineAggregator
from comlab.schemas.ingestion import (
    GasLabPayload,
    OrchestratorInboundRequest,
    SessionMetadata,
)
from comlab.schemas.vocabulary import SampleValidity, VinConfidence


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
