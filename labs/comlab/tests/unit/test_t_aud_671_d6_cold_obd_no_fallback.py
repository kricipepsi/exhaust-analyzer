"""T-AUD-791 (T-AUD-671 D6): a present OBD channel with a frozen lambda (None) does not fall back to the
gas-analyser lambda_measured; the fallback stays for cars with no OBD channel (T-FX-7)."""
from __future__ import annotations

import copy
import logging
from typing import Any

from comlab.core.lab_pipeline_aggregator import LabPipelineAggregator
from comlab.schemas.ingestion import OrchestratorInboundRequest

logging.disable(logging.CRITICAL)


def _request(*, with_obd: bool) -> OrchestratorInboundRequest:
    raw: dict[str, Any] = {
        "metadata": {
            "session_id": "6f1c8a3e-2b4d-4c1e-9f0a-1b2c3d4e5f60", "vin_dna_string": "WVWZZZ1JZ3W000001",
            "resolved_horizon": "HORIZON_MODERN", "cylinder_count": 4, "vin_confidence": "HIGH",
        },
        "gas_lab_output": {
            "chemical_state": "NORMAL_OPERATION", "gas_co": 0.1, "gas_hc": 50, "gas_co2": 14.5, "gas_o2": 0.3,
            "gas_nox": 10, "lambda_chem": 1.0, "sample_validity": "VALID",
            # diverges from lambda_chem by 0.25 > MODERN tolerance: a bias if it reaches detect()
            "lambda_measured": 1.25,
        },
        "symptom_dna": {"environmental_conditions": {"engine_state": "running", "occurs_during": "always"}},
    }
    if with_obd:
        # cold engine: OBDLab freezes normalized_obd_lambda to None
        raw["obd_live_data"] = {
            "engine_warmed": True, "total_trim_correction_delta": 0.0,
            "normalized_obd_lambda": None, "ve_pct": 72.0, "ve_validity": "VALID",
            "rpm_state_bucket": "STABILIZED_IDLE", "trim_analytics_gate": "VALID",
            "o2_failure_mode": "NO_FAULT", "maf_status": "REAL_SENSOR_FEED", "map_status": "REAL_SENSOR_FEED",
        }
    return OrchestratorInboundRequest.model_validate(copy.deepcopy(raw))


def _bias(request: OrchestratorInboundRequest) -> str | None:
    return LabPipelineAggregator().process(request).performance_analytics.o2_sensor_bias_verdict


def test_obd_present_with_none_lambda_ignores_gas_lambda_measured() -> None:
    assert _bias(_request(with_obd=True)) is None


def test_no_obd_channel_still_uses_gas_lambda_measured() -> None:
    assert _bias(_request(with_obd=False)) == "O2_SENSOR_BIASED_LOW"
