"""T-AUD-407 — the decoded cylinder count in SessionMetadata reaches the sanitized payload."""

from __future__ import annotations

import uuid

from comlab.core.lab_pipeline_aggregator import LabPipelineAggregator
from comlab.schemas.ingestion import GasLabPayload, OrchestratorInboundRequest, SessionMetadata
from comlab.schemas.vocabulary import Horizon, LabRoutingDirective


def _request() -> OrchestratorInboundRequest:
    return OrchestratorInboundRequest(
        metadata=SessionMetadata(
            session_id=uuid.uuid4(), vin_dna_string="WVWZZZ1JZXW000001", resolved_horizon="HORIZON_ADAPTIVE",
            cylinder_count=4, cylinder_count_decoded=4,
        ),
        gas_lab_output=GasLabPayload.model_construct(chemical_state="NORMAL", sample_validity="VALID"),
    )


def _sanitized(req: OrchestratorInboundRequest) -> dict:
    # The gas is model_construct-ed with plain strings; drop it so model_dump does not warn (not under test here).
    req = req.model_copy(update={"gas_lab_output": None})
    return LabPipelineAggregator()._build_sanitized_payload(req, LabRoutingDirective(), Horizon.ADAPTIVE, "FULL_FUSION")


def test_decoded_count_reaches_metadata_and_payload() -> None:
    req = _request()
    assert req.metadata.cylinder_count_decoded == 4
    assert _sanitized(req)["metadata"]["cylinder_count_decoded"] == 4


def test_unknown_count_is_none_in_payload() -> None:
    """Kills a payload that copies cylinder_count (the `or 4`) into the decoded key."""
    req = _request()
    meta = SessionMetadata(
        session_id=uuid.uuid4(), vin_dna_string=req.metadata.vin_dna_string,
        resolved_horizon="HORIZON_ADAPTIVE", cylinder_count=4,
    )
    req = req.model_copy(update={"metadata": meta})
    out = _sanitized(req)["metadata"]
    assert out["cylinder_count"] == 4
    assert out["cylinder_count_decoded"] is None
