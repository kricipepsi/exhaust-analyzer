"""T-AUD-393 — the SessionMetadata displacement reaches the sanitized payload metadata."""

from __future__ import annotations

import uuid

from comlab.core.lab_pipeline_aggregator import LabPipelineAggregator
from comlab.schemas.ingestion import GasLabPayload, OrchestratorInboundRequest, SessionMetadata
from comlab.schemas.vocabulary import Horizon, LabRoutingDirective


def _request() -> OrchestratorInboundRequest:
    return OrchestratorInboundRequest(
        metadata=SessionMetadata(
            session_id=uuid.uuid4(), vin_dna_string="WVWZZZ1JZXW000001", resolved_horizon="HORIZON_ADAPTIVE",
            cylinder_count=4, engine_displacement_liters=1.6,
        ),
        gas_lab_output=GasLabPayload.model_construct(chemical_state="NORMAL", sample_validity="VALID"),
    )


def test_sanitized_payload_carries_displacement() -> None:
    # The gas is model_construct-ed with plain strings; drop it so model_dump does not warn (not under test here).
    req = _request().model_copy(update={"gas_lab_output": None})
    sanitized = LabPipelineAggregator()._build_sanitized_payload(
        req, LabRoutingDirective(), Horizon.ADAPTIVE, "FULL_FUSION"
    )
    assert sanitized["metadata"]["engine_displacement_liters"] == req.metadata.engine_displacement_liters
    assert sanitized["metadata"]["engine_displacement_liters"] == 1.6
