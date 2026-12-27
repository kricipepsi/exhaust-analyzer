"""T-AUD-807 (T-AUD-673 D5): drop INVALID high-idle reading before classification.

process() checks context.reading_high with sample_validity() and drops it to
None (with a warning log) when SampleValidity.INVALID, before classify() and
before populating the six high_idle_* payload fields.
"""

from __future__ import annotations

import logging

import pytest

from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading, SampleValidity
from gaslab.dna_view import GasLabDnaView
from gaslab.process import GasLabContext, process
from gaslab.validity_gates import sample_validity


def _d5_dna() -> GasLabDnaView:
    """Return the GasLabDnaView used by audit/logic_20261213/probes/T-AUD-673/D5.py."""
    return GasLabDnaView(
        engine_displacement_liters=2.0,
        cylinder_count=4,
        number_of_banks=1,
        euro_emission_category="EURO_4",
        fuel_delivery_type="PORT_INJECTION",
        induction_type="NATURALLY_ASPIRATED",
        upstream_o2_type="NARROWBAND",
        has_catalyst=True,
        egr_equipped=False,
        confidence="HIGH",
    )


def _d5_idle() -> GasReading:
    """Return the D5 idle reading (VALID, STABILIZED_IDLE)."""
    return GasReading(hc=350, co=0.2, co2=14.5, o2=0.2, nox=30)


def test_invalid_diluted_reading_high_is_dropped_and_high_idle_fields_none(
    caplog: pytest.LogCaptureFixture,
) -> None:
    """R4(a): diluted INVALID high-idle reading is dropped; all six high_idle_* are None."""
    dna = _d5_dna()
    idle = _d5_idle()
    diluted_high = GasReading(hc=8, co=0.01, co2=4.5, o2=0.05, nox=5)
    assert sample_validity(diluted_high) == SampleValidity.INVALID

    baseline = process(
        idle,
        GasLabContext(dna=dna, engine_state=EngineStateBucket.STABILIZED_IDLE, reading_high=None),
    )
    with caplog.at_level(logging.WARNING, logger="gaslab.process"):
        payload = process(
            idle,
            GasLabContext(dna=dna, engine_state=EngineStateBucket.STABILIZED_IDLE, reading_high=diluted_high),
        )

    assert payload.chemical_state == baseline.chemical_state
    assert payload.sample_validity == baseline.sample_validity == SampleValidity.VALID
    assert payload.high_idle_hc is None
    assert payload.high_idle_co is None
    assert payload.high_idle_co2 is None
    assert payload.high_idle_o2 is None
    assert payload.high_idle_nox is None
    assert payload.high_idle_lambda is None
    assert any(
        "INVALID" in rec.getMessage() and "drop" in rec.getMessage().lower()
        for rec in caplog.records
    )


def test_valid_reading_high_is_preserved_for_classification_and_payload() -> None:
    """R4(b): valid high-idle reading is UNCLASSIFIED (T-AUD-1323: no wear part) and populates high_idle_hc."""
    dna = _d5_dna()
    idle = _d5_idle()
    valid_high = GasReading(hc=20, co=0.1, co2=14.8, o2=0.1, nox=30)
    assert sample_validity(valid_high) == SampleValidity.VALID

    payload = process(
        idle,
        GasLabContext(dna=dna, engine_state=EngineStateBucket.STABILIZED_IDLE, reading_high=valid_high),
    )

    assert payload.chemical_state == ChemicalSignature.UNCLASSIFIED
    assert payload.sample_validity == SampleValidity.VALID
    assert payload.high_idle_hc == 20


def test_invalid_diluted_reading_high_cannot_flip_chemical_state_to_vvt_failure() -> None:
    """R4(c): diluted INVALID high-idle reading that would trigger VVT_FAILURE is dropped."""
    dna = _d5_dna()
    idle = _d5_idle()
    diluted_high = GasReading(hc=10, co=0.02, co2=5.0, o2=0.1, nox=10)
    assert sample_validity(diluted_high) == SampleValidity.INVALID

    baseline = process(
        idle,
        GasLabContext(dna=dna, engine_state=EngineStateBucket.STABILIZED_IDLE, reading_high=None),
    )
    payload = process(
        idle,
        GasLabContext(dna=dna, engine_state=EngineStateBucket.STABILIZED_IDLE, reading_high=diluted_high),
    )

    assert payload.chemical_state == baseline.chemical_state
    assert payload.high_idle_hc is None
    assert payload.high_idle_co is None
    assert payload.high_idle_co2 is None
    assert payload.high_idle_o2 is None
    assert payload.high_idle_nox is None
    assert payload.high_idle_lambda is None
