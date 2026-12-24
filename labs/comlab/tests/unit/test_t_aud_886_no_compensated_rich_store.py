"""T-AUD-886 (T-AUD-671 D13): the aggregator no longer computes or stores a compensated-rich result nothing reads."""

from __future__ import annotations

from typing import Any

import pytest

from comlab.core.lab_pipeline_aggregator import LabPipelineAggregator
from tests.e2e.test_pipeline_round_trip import _make_request
from tests.fixtures import mock_dtc_lab, mock_gas_lab


def _process(gas: dict, dtc: dict) -> tuple[Any, dict]:
    agg = LabPipelineAggregator()
    seen: dict = {}
    route = agg._router.route

    def spy(sanitized: dict):
        seen.update(sanitized)
        return route(sanitized)

    agg._router.route = spy
    result = agg.process(_make_request(gas_payload=gas, dtc_payload=dtc))
    return result.diagnostic_verdict, seen


def test_rich_reading_stores_no_compensated_rich_result() -> None:
    """Decisive: on a rich reading with P0172 the sanitized payload has no compensated_rich_result key."""
    _verdict, sanitized = _process(mock_gas_lab.rich_unmetered_intrusion(), mock_dtc_lab.fuel_system_rich())
    assert "compensated_rich_result" not in sanitized
    assert "perception_result" in sanitized


@pytest.mark.parametrize(
    ("dtc", "fault_code", "confidence"),
    [
        (mock_dtc_lab.fuel_system_rich(), "RM-001", 1.0),
        (mock_dtc_lab.no_codes(), "CF-003", 0.85),  # T-AUD-1095: was MF-001 on HC alone; CF-003 on CO2 alone is T-AUD-1096
    ],
)
def test_rich_reading_verdict_unchanged(dtc: dict, fault_code: str, confidence: float) -> None:
    """Guard: the verdict equals the measured one (no reader used the stored value)."""
    verdict, _ = _process(mock_gas_lab.rich_unmetered_intrusion(), dtc)
    assert verdict.fault_code == fault_code
    assert verdict.confidence_score == pytest.approx(confidence)
