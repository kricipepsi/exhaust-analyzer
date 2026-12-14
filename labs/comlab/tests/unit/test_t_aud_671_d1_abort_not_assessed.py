"""T-AUD-819 (T-AUD-671 D1): an aborted session reports NOT_ASSESSED severity, never OPTIMAL_HEALTH.

Tags: NEW fails on the base (abort_incomplete set OPTIMAL_HEALTH; no NOT_ASSESSED member).
"""

from __future__ import annotations

from uuid import uuid4

from comlab.core.lab_pipeline_aggregator import LabPipelineAggregator
from comlab.schemas.ingestion import SessionMetadata
from comlab.schemas.vocabulary import SeverityLevel, VinConfidence


def test_aborted_session_is_not_assessed() -> None:
    """NEW: abort_incomplete gives FATAL_INCOMPLETE with severity NOT_ASSESSED."""
    metadata = SessionMetadata(
        session_id=uuid4(),
        vin_dna_string="WME01MC01XH072806",
        resolved_horizon="HORIZON_LEGACY",
        cylinder_count=4,
        vin_confidence=VinConfidence.PARTIAL,
    )
    out = LabPipelineAggregator().abort_incomplete(metadata, "ERR-ABORT-001", "gas readings missing")
    assert out.execution_meta.degradation_mode == "FATAL_INCOMPLETE"
    assert out.performance_analytics.severity_level == SeverityLevel.NOT_ASSESSED == "NOT_ASSESSED"
