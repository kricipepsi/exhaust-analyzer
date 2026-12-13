"""T-AUD-701 (F-C5-6): Confidence Rating reflects verdict.confidence_score (with abstain -> Low Certainty)
and processing_confidence_rating renders on a separate Data coverage line.
"""
from __future__ import annotations

from pathlib import Path
from typing import Literal
from uuid import UUID

import pytest
from comlab.core.lab_pipeline_aggregator import LabPipelineAggregator
from comlab.schemas.ingestion import SessionMetadata
from comlab.schemas.response import ConfidenceLit, OrchestratorFinalUIOutput

APP = Path(__file__).resolve().parents[1] / "app.py"


def _make_result(
    *,
    score: float,
    processing_rating: ConfidenceLit,
    abstained: bool = False,
    abstain_reason: Literal["floor", "margin", "no_rule"] | None = None,
) -> OrchestratorFinalUIOutput:
    meta = SessionMetadata(
        session_id=UUID("6f1c8a3e-2b4d-4c1e-9f0a-1b2c3d4e5f60"),
        vin_dna_string="WVWZZZ1JZ3W000001",
        resolved_horizon="HORIZON_LEGACY",
        cylinder_count=4,
    )
    base = LabPipelineAggregator().abort_incomplete(meta, "MF-001", "Misfire check.")
    return base.model_copy(
        update={
            "execution_meta": base.execution_meta.model_copy(
                update={
                    "degradation_mode": "FULL_DIAGNOSTIC",
                    "processing_confidence_rating": processing_rating,
                }
            ),
            "diagnostic_verdict": base.diagnostic_verdict.model_copy(
                update={
                    "is_fault_detected": True,
                    "fault_code": "MF-001",
                    "fault_name": "Primary Misfire",
                    "confidence_score": score,
                    "abstained": abstained,
                    "abstain_reason": abstain_reason,
                }
            ),
        }
    )


def _render_markdown(result: OrchestratorFinalUIOutput) -> list[str]:
    from streamlit.testing.v1 import AppTest

    at = AppTest.from_file(str(APP), default_timeout=120)
    at.session_state["diagnose_result"] = result
    at.run()
    assert not at.exception, at.exception
    return [str(m.value) for m in at.markdown]


def test_p2_score_one_with_low_certainty_rating_shows_high_assurance_and_data_coverage() -> None:
    """R1 + R2: score 1.00 with LOW_CERTAINTY processing rating -> High Assurance + Data coverage line."""
    lines = _render_markdown(_make_result(score=1.00, processing_rating="LOW_CERTAINTY"))
    conf_idx = next(i for i, text in enumerate(lines) if "**Confidence Rating:**" in text)
    assert lines[conf_idx] == "**Confidence Rating:** `High Assurance` (Score: `1.00`)"
    assert lines[conf_idx + 1] == "**Data coverage:** `Low Certainty`"


def test_abstained_high_score_shows_low_certainty() -> None:
    """R1 + R2: abstained verdict with score 0.90 shows Low Certainty whatever its score."""
    lines = _render_markdown(
        _make_result(
            score=0.90,
            processing_rating="HIGH_ASSURANCE",
            abstained=True,
            abstain_reason="margin",
        )
    )
    conf_idx = next(i for i, text in enumerate(lines) if "**Confidence Rating:**" in text)
    assert lines[conf_idx] == "**Confidence Rating:** `Low Certainty` (Score: `0.90`)"
    assert lines[conf_idx + 1] == "**Data coverage:** `High Assurance`"


@pytest.mark.parametrize(
    ("score", "processing_rating", "expected_band", "expected_coverage"),
    [
        (0.80, "LOW_CERTAINTY", "High Assurance", "Low Certainty"),
        (0.79, "HIGH_ASSURANCE", "Degraded Assurance", "High Assurance"),
        (0.50, "DEGRADED_ASSURANCE", "Degraded Assurance", "Degraded Assurance"),
        (0.49, "HIGH_ASSURANCE", "Low Certainty", "High Assurance"),
    ],
)
def test_score_band_thresholds(
    score: float,
    processing_rating: ConfidenceLit,
    expected_band: str,
    expected_coverage: str,
) -> None:
    """P1 thresholds (wiki 09 CONCEPT_CONF_TIER): >=0.80 High, >=0.50 Degraded, else Low."""
    lines = _render_markdown(_make_result(score=score, processing_rating=processing_rating))
    conf_idx = next(i for i, text in enumerate(lines) if "**Confidence Rating:**" in text)
    assert lines[conf_idx] == f"**Confidence Rating:** `{expected_band}` (Score: `{score:.2f}`)"
    assert lines[conf_idx + 1] == f"**Data coverage:** `{expected_coverage}`"
