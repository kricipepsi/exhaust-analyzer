"""T-AUD-1063: GASLab CAM_TIMING_DIRECTION_UNKNOWN reaches COMLab rule CT-011 (family cam_timing), not a sink.

CT-011 names `UNIT-T-AUD-1063-CAM_TIMING_DIRECTION_UNKNOWN` in `passes_cases`; this file is the case that executes it.
The request mirrors `test_t_coma_27_unrouted_states.py` (the F-C1-2 probe gas numbers).
"""

from __future__ import annotations

from uuid import uuid4

import pytest

from comlab.core.lab_pipeline_aggregator import LabPipelineAggregator
from comlab.schemas.ingestion import OrchestratorInboundRequest
from tests.fixtures import mock_dtc_lab, mock_gas_lab, mock_obd_lab

PROBE_GAS = {"gas_co": 0.3, "gas_hc": 80, "gas_co2": 14.8, "gas_o2": 0.4, "gas_nox": 50, "lambda_chem": 1.0}
STATE = "CAM_TIMING_DIRECTION_UNKNOWN"


def _request(*, with_obd_dtc: bool) -> OrchestratorInboundRequest:
    gas = mock_gas_lab.warm_idle_baseline() | PROBE_GAS | {"chemical_state": STATE}
    return OrchestratorInboundRequest.model_validate({
        "metadata": {
            "session_id": str(uuid4()),
            "vin_dna_string": "1FA6P8CF0HXXXXXXX",
            "resolved_horizon": "HORIZON_MODERN",
            "cylinder_count": 4,
        },
        "gas_lab_output": gas,
        "obd_live_data": mock_obd_lab.warm_idle_baseline() if with_obd_dtc else None,
        "dtc_lab_output": mock_dtc_lab.no_codes() if with_obd_dtc else None,
        "symptom_dna": {},
    })


@pytest.mark.parametrize("with_obd_dtc", [True, False])
def test_direction_unknown_routes_to_ct_011(with_obd_dtc: bool) -> None:
    verdict = LabPipelineAggregator().process(_request(with_obd_dtc=with_obd_dtc)).diagnostic_verdict
    assert (verdict.fault_code, verdict.fault_family) == ("CT-011", "cam_timing")
