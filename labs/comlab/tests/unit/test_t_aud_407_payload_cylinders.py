"""T-AUD-407 — the decoded cylinder count reaches SessionMetadata (VehicleDNA path) and the sanitized payload."""

from __future__ import annotations

import uuid

from comlab.core.lab_pipeline_aggregator import LabPipelineAggregator
from comlab.schemas.ingestion import OrchestratorInboundRequest, SessionMetadata
from comlab.schemas.vocabulary import Horizon, LabRoutingDirective
from tests.unit.test_t_aud_4l_inbound_vehicle_dna import VIN_DNA, _gas, _vehicle_dna


def _sanitized(req: OrchestratorInboundRequest) -> dict:
    # _gas() is model_construct-ed with plain strings; drop it so model_dump does not warn (not under test here).
    req = req.model_copy(update={"gas_lab_output": None})
    return LabPipelineAggregator()._build_sanitized_payload(req, LabRoutingDirective(), Horizon.ADAPTIVE, "FULL_FUSION")


def test_vehicle_dna_count_reaches_metadata_and_payload() -> None:
    req = OrchestratorInboundRequest.model_validate({"vehicle_dna": _vehicle_dna(), "gas_lab_output": _gas()})
    assert req.metadata.cylinder_count_decoded == VIN_DNA["cylinder_count"] == 4
    assert _sanitized(req)["metadata"]["cylinder_count_decoded"] == 4


def test_unknown_count_is_none_in_payload() -> None:
    """Kills a payload that copies cylinder_count (the `or 4`) into the decoded key."""
    req = OrchestratorInboundRequest.model_validate({"vehicle_dna": _vehicle_dna(), "gas_lab_output": _gas()})
    meta = SessionMetadata(
        session_id=uuid.uuid4(), vin_dna_string=req.metadata.vin_dna_string,
        resolved_horizon="HORIZON_ADAPTIVE", cylinder_count=4,
    )
    req = req.model_copy(update={"metadata": meta})
    out = _sanitized(req)["metadata"]
    assert out["cylinder_count"] == 4
    assert out["cylinder_count_decoded"] is None


def test_none_confidence_vehicle_dna_count_is_unknown() -> None:
    """NEW (Codex finding 2): a NONE-confidence VinDNA sends no decoded count."""
    vd = _vehicle_dna()
    vd["vin_dna"]["confidence"] = "NONE"
    req = OrchestratorInboundRequest.model_validate({"vehicle_dna": vd, "gas_lab_output": _gas()})
    assert req.metadata.cylinder_count == 4
    assert req.metadata.cylinder_count_decoded is None
