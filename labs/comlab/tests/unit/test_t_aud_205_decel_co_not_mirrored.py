"""Unit tests for T-AUD-205: decel_co_pct is not mirrored on GasLabPayload (no reader since T-AUD-203)."""

from __future__ import annotations

from comlab.schemas.ingestion import GasLabPayload, SampleValidity


def test_decel_co_pct_not_in_gaslab_payload_fields() -> None:
    """GasLabPayload no longer defines decel_co_pct in model_fields."""
    assert "decel_co_pct" not in GasLabPayload.model_fields


def test_gaslab_payload_ignores_decel_co_pct_when_sent() -> None:
    """GasLabPayload accepts payloads that still send decel_co_pct and ignores it."""
    data = {
        "chemical_state": "WORN_PISTON_RINGS",
        "gas_co": 0.2,
        "gas_hc": 120,
        "gas_co2": 14.5,
        "gas_o2": 0.3,
        "gas_nox": 50,
        "lambda_chem": 1.0,
        "sample_validity": SampleValidity.VALID,
    }
    payload = GasLabPayload(**{**data, "decel_co_pct": 1.5})
    assert "decel_co_pct" not in payload.model_dump()
