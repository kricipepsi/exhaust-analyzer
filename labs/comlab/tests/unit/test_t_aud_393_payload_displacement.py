"""T-AUD-393 — the VinDNA displacement reaches SessionMetadata and the sanitized payload metadata."""

from __future__ import annotations

from comlab.core.lab_pipeline_aggregator import LabPipelineAggregator
from comlab.schemas.ingestion import OrchestratorInboundRequest
from comlab.schemas.vocabulary import Horizon, LabRoutingDirective
from tests.unit.test_t_aud_4l_inbound_vehicle_dna import VIN_DNA, _gas, _vehicle_dna


def _request() -> OrchestratorInboundRequest:
    return OrchestratorInboundRequest.model_validate({"vehicle_dna": _vehicle_dna(), "gas_lab_output": _gas()})


def test_vehicle_dna_displacement_reaches_metadata() -> None:
    assert _request().metadata.engine_displacement_liters == VIN_DNA["engine_displacement_liters"]


def test_sanitized_payload_carries_displacement() -> None:
    # _gas() is model_construct-ed with plain strings; drop it so model_dump does not warn (not under test here).
    req = _request().model_copy(update={"gas_lab_output": None})
    sanitized = LabPipelineAggregator()._build_sanitized_payload(
        req, LabRoutingDirective(), Horizon.ADAPTIVE, "FULL_FUSION"
    )
    assert sanitized["metadata"]["engine_displacement_liters"] == req.metadata.engine_displacement_liters
    assert sanitized["metadata"]["engine_displacement_liters"] == 1.6
