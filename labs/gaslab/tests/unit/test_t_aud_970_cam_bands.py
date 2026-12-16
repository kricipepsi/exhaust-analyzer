"""T-AUD-970: cam-timing idle signatures carry the mass-balance-consistent bands.

Source: ``GASWIKI-06B`` severe idle vector per cam fault (T-AUD-967; RULING_963 finding 4).
"""

from __future__ import annotations

import pytest

from gaslab.contracts import EngineStateBucket, GasReading
from gaslab.ontology_loader import load_ontology
from gaslab.rule_engine import _matching_fault_candidates


@pytest.fixture(scope="module")
def ontology() -> dict:
    return load_ontology()


# Ruling-table idle samples; lambda is read as lambda_chem(reading), so none is stated.
@pytest.mark.parametrize(
    ("fault", "sample"),
    [
        # lambda_chem 0.8551 — wiki: GASWIKI-06B §CAM_TIMING_RETARDED_MAP (RULING_963)
        ("CAM_TIMING_RETARDED_MAP", dict(hc=600, co=5.0, co2=11.6, o2=0.3, nox=5)),
        # lambda_chem 1.1243 — wiki: GASWIKI-06B §CAM_TIMING_RETARDED_MAF (RULING_963)
        ("CAM_TIMING_RETARDED_MAF", dict(hc=1000, co=0.3, co2=13.0, o2=3.5, nox=5)),
        # lambda_chem 1.0437 — wiki: GASWIKI-06B §CAM_TIMING_ADVANCED (RULING_963)
        ("CAM_TIMING_ADVANCED", dict(hc=400, co=0.4, co2=14.0, o2=1.5, nox=20)),
    ],
)
def test_cam_idle_sample_matches_signature(ontology: dict, fault: str, sample: dict[str, float]) -> None:
    """A severe idle sample of each cam fault sits inside that fault's signature window."""
    candidates = _matching_fault_candidates(
        GasReading(**sample),  # type: ignore[arg-type]
        EngineStateBucket.STABILIZED_IDLE,
        ontology,
    )
    assert fault in candidates
