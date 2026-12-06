"""ECU-hardware digital-lie consumer tests for T-COMV2-ECU-HW-1."""

from __future__ import annotations


import pytest
from pydantic import ValidationError

from comlab.core.ecu_hardware_checker import ECUHardwareChecker
from comlab.schemas.ingestion import (
    OBDLiveDataPayload,
    OrchestratorInboundRequest,
)
from tests.unit.test_fault_atlas_router import (
    _make_request,
)


def _digital_lie_request() -> OrchestratorInboundRequest:
    """Build the full coherent ECU hardware-lie request."""
    request = _make_request(
        total_trim_correction_delta=30.0,
        per_bank_trim_delta=3.0,
    )
    assert request.obd_live_data is not None
    request.obd_live_data.intake_air_temp_c = -40.0
    request.obd_live_data.coolant_temp_c = -40.0
    request.obd_live_data.throttle_pos_pct = 100.0
    return request


@pytest.mark.parametrize(
    ("field_name", "invalid_value"),
    [
        ("intake_air_temp_c", -40.1),
        ("throttle_pos_pct", 100.1),
    ],
)
def test_ecu_hw_schema_mirrors_bounds(
    field_name: str,
    invalid_value: float,
) -> None:
    """The optional mirrors accept emitter bounds and reject drift."""
    request = _digital_lie_request()
    assert request.obd_live_data is not None
    payload = request.obd_live_data.model_dump(mode="json")

    validated = OBDLiveDataPayload.model_validate(payload)

    assert validated.intake_air_temp_c == -40.0
    assert validated.throttle_pos_pct == 100.0
    payload[field_name] = invalid_value
    with pytest.raises(ValidationError):
        OBDLiveDataPayload.model_validate(payload)


@pytest.mark.parametrize(
    ("overrides", "expected"),
    [
        ({}, True),
        ({"intake_air_temp_c": 20.0}, False),
        ({"coolant_temp_c": 20.0}, False),
        ({"throttle_pos_pct": 99.0}, False),
        ({"total_trim_correction_delta": 24.0}, False),
        ({"per_bank_trim_delta": 6.0}, False),
        ({"intake_air_temp_c": None}, False),
        ({"coolant_temp_c": None}, False),
        ({"throttle_pos_pct": None}, False),
        ({"total_trim_correction_delta": None}, False),
        ({"per_bank_trim_delta": None}, True),
    ],
)
def test_ecu_hw_checker_unit(
    overrides: dict[str, float | None],
    expected: bool,
) -> None:
    """The pure checker requires the full coherent, bank-symmetric tuple."""
    values: dict[str, float | None] = {
        "intake_air_temp_c": -40.0,
        "coolant_temp_c": -40.0,
        "throttle_pos_pct": 100.0,
        "total_trim_correction_delta": 30.0,
        "per_bank_trim_delta": 3.0,
    }
    values.update(overrides)

    verdict = ECUHardwareChecker().check(**values)

    assert verdict.is_ecu_hardware_fault is expected
    assert verdict.confidence == (0.80 if expected else 0.0)
