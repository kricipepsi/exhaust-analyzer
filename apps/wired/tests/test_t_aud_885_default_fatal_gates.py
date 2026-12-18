"""T-AUD-885: Stage A fatal gates are default-on in diagnose() and LabPipelineAggregator."""

from __future__ import annotations

import inspect

from comlab.core.lab_pipeline_aggregator import LabPipelineAggregator

from wired import diagnose
from wired.run_case import load_case

NORMAL_CASE_ID = "MW-002"
INVALID_CASE_ID = "INVALID_sample"
FATAL_DEGRADATION = "FATAL_INCOMPLETE"
INVALID_SAMPLE_ABORT = "ERR-ABORT-001"


def test_diagnose_invalid_sample_aborts_by_default() -> None:
    """Default diagnose() aborts an invalid GAS sample with FATAL_INCOMPLETE / ERR-ABORT-001."""
    result = diagnose(load_case(INVALID_CASE_ID))

    assert result.execution_meta.degradation_mode == FATAL_DEGRADATION
    assert result.diagnostic_verdict.fault_code == INVALID_SAMPLE_ABORT


def test_diagnose_normal_case_not_fatal_by_default() -> None:
    """Default diagnose() on a normal case does not abort with FATAL_INCOMPLETE."""
    result = diagnose(load_case(NORMAL_CASE_ID))

    assert result.execution_meta.degradation_mode != FATAL_DEGRADATION


def test_aggregator_enable_fatal_gates_defaults_true() -> None:
    """LabPipelineAggregator.__init__ defaults enable_fatal_gates to True."""
    default = inspect.signature(LabPipelineAggregator.__init__).parameters["enable_fatal_gates"].default

    assert default is True
