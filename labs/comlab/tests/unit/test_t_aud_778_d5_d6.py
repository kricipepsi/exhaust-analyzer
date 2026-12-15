"""T-AUD-778 D5 (C9 counters reject bool) and D6 (chemical_state is a ChemicalSignature value)."""

from __future__ import annotations

import pytest
from pydantic import ValidationError

from comlab.schemas.ingestion import GasLabPayload, OBDLiveDataPayload
from comlab.schemas.vocabulary import ChemicalSignature

COUNTERS = (
    "stored_dtc_count",
    "pending_dtc_count",
    "permanent_dtc_count",
    "warmup_cycles_since_clear",
    "miles_since_clear",
)
_OBD_BASE = {
    "engine_warmed": True,
    "total_trim_correction_delta": 0.0,
    "rpm_state_bucket": "STABILIZED_IDLE",
    "trim_analytics_gate": "VALID",
}
_GAS_BASE = {"gas_co": 0.1, "gas_hc": 50, "gas_co2": 14.5, "gas_o2": 0.5, "gas_nox": 100, "lambda_chem": 1.0, "sample_validity": "VALID"}


@pytest.mark.parametrize("key", COUNTERS)
def test_counter_rejects_bool(key: str) -> None:
    with pytest.raises(ValidationError):
        OBDLiveDataPayload.model_validate({**_OBD_BASE, key: True})


@pytest.mark.parametrize("key", COUNTERS)
def test_counter_keeps_int_and_whole_float(key: str) -> None:
    assert getattr(OBDLiveDataPayload.model_validate({**_OBD_BASE, key: 3}), key) == 3
    assert getattr(OBDLiveDataPayload.model_validate({**_OBD_BASE, key: 3.0}), key) == 3


def test_chemical_state_typo_rejected() -> None:
    with pytest.raises(ValidationError):
        GasLabPayload.model_validate({**_GAS_BASE, "chemical_state": "LEAN_MIXTUER"})


@pytest.mark.parametrize("label", [s.value for s in ChemicalSignature])
def test_every_signature_validates(label: str) -> None:
    assert GasLabPayload.model_validate({**_GAS_BASE, "chemical_state": label}).chemical_state == label
