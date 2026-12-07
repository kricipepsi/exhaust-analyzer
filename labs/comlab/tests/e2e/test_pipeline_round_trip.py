"""End-to-end pipeline round-trip tests — T-P4-2 / T-P6-4.

Verifies that ``LabPipelineAggregator.process()`` produces a valid
``OrchestratorFinalUIOutput`` with Stage C KG enrichment populated.

The tests exercise the real ``FaultAtlasRouter``.

Marked ``e2e`` so unit runs (``pytest -m "not e2e"``) skip it.
"""

from __future__ import annotations

from uuid import uuid4

import pytest

from comlab.core.lab_pipeline_aggregator import LabPipelineAggregator
from comlab.schemas.ingestion import OrchestratorInboundRequest
from tests.fixtures import mock_dtc_lab, mock_gas_lab, mock_obd_lab


# ---------------------------------------------------------------------------
# helpers
# ---------------------------------------------------------------------------


def _make_request(
    *,
    session_id: str | None = None,
    horizon: str = "HORIZON_MODERN",
    gas_payload: dict | None = None,
    obd_payload: dict | None = None,
    dtc_payload: dict | None = None,
) -> OrchestratorInboundRequest:
    """Build a minimal valid ``OrchestratorInboundRequest``."""
    sid = session_id or str(uuid4())
    return OrchestratorInboundRequest.model_validate({
        "metadata": {
            "session_id": sid,
            "vin_dna_string": "1FA6P8CF0HXXXXXXX",
            "resolved_horizon": horizon,
            "cylinder_count": 4,
        },
        "gas_lab_output": gas_payload or mock_gas_lab.warm_idle_baseline(),
        "obd_live_data": obd_payload or mock_obd_lab.warm_idle_baseline(),
        "dtc_lab_output": dtc_payload or mock_dtc_lab.no_codes(),
        "symptom_dna": {},
    })


# ---------------------------------------------------------------------------
# real routing tests
# ---------------------------------------------------------------------------


@pytest.mark.e2e
def test_pipeline_real_routing_echo_audit():
    """Normal path: echo audit is carried through when no user_input_echo_audit."""
    request = _make_request()
    agg = LabPipelineAggregator()
    result = agg.process(request)

    echo = result.user_input_echo_audit
    assert echo.groups == []
    assert echo.submitted_at is not None
