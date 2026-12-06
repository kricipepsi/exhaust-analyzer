"""Fuel-system-status closed-loop gate tests for T-COMV2-FUELSYS-GATE-1."""

from __future__ import annotations



from comlab.schemas.ingestion import OBDLiveDataPayload
from comlab.schemas.vocabulary import FuelSystemStatus
from tests.unit.test_fault_atlas_router import (
    _make_request,
)


def test_fuelsys_schema_mirrors_enum() -> None:
    """The optional JSON field validates to COMLab's local enum mirror."""
    request = _make_request()
    assert request.obd_live_data is not None
    payload = request.obd_live_data.model_dump(mode="json")
    payload["fuel_system_status"] = "OL"

    validated = OBDLiveDataPayload.model_validate(payload)

    assert validated.fuel_system_status == FuelSystemStatus.OL
