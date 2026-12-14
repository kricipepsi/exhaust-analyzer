"""T-AUD-790 (logic defect T-AUD-671 D5): a directive that suppresses OBD live PIDs makes the aggregator ignore OBD.

A cranking engine routes with ``suppress_obd_live_pids``; its verdict and ``lambda_perception_delta`` must equal the
same request with no OBD channel. A running engine (OBD not suppressed) still reads the OBD lambda.
"""

from __future__ import annotations

import logging

import pytest
from comlab.core.lab_pipeline_aggregator import LabPipelineAggregator

from .test_t_coma_21_mode_and_rating import _request

logging.disable(logging.CRITICAL)

_BIASED_OBD_LAMBDA = 0.85  # the gas lambda_chem in _request is 1.0; any visible gap works


def _process(*, obd: bool, engine_state: str):  # noqa: ANN202
    req = _request(obd=obd, engine_state=engine_state)
    if req.obd_live_data is not None:
        req = req.model_copy(
            update={"obd_live_data": req.obd_live_data.model_copy(update={"normalized_obd_lambda": _BIASED_OBD_LAMBDA})}
        )
    return LabPipelineAggregator().process(req)


@pytest.mark.parametrize("engine_state", ["cranking"])
def test_suppressed_obd_equals_no_obd(engine_state: str) -> None:
    """Kills: the D5 fix removed (the biased OBD lambda reaches the perception detector)."""
    with_obd = _process(obd=True, engine_state=engine_state)
    no_obd = _process(obd=False, engine_state=engine_state)
    assert with_obd.execution_meta.lab_routing_directive.suppress_obd_live_pids is True
    assert with_obd.diagnostic_verdict.fault_code == no_obd.diagnostic_verdict.fault_code
    assert (
        with_obd.performance_analytics.lambda_perception_delta
        == no_obd.performance_analytics.lambda_perception_delta
    )
    assert with_obd.performance_analytics.o2_sensor_bias_verdict == no_obd.performance_analytics.o2_sensor_bias_verdict


def test_running_engine_still_reads_obd_lambda() -> None:
    """PIN: with OBD not suppressed, the OBD lambda is the perception channel (delta differs from no-OBD)."""
    with_obd = _process(obd=True, engine_state="running")
    no_obd = _process(obd=False, engine_state="running")
    assert with_obd.execution_meta.lab_routing_directive.suppress_obd_live_pids is False
    assert with_obd.performance_analytics.lambda_perception_delta != no_obd.performance_analytics.lambda_perception_delta
