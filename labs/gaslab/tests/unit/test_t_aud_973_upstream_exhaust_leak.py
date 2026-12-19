"""Tests for T-AUD-973: upstream exhaust air leak state (EXHAUST_AIR_LEAK_UPSTREAM).

Covers R4 (a)-(c) and Cowork plan correction C1 (d):
- (a) R1-box reading with positive fuel trim (+15 %) emits EXHAUST_AIR_LEAK_UPSTREAM.
- (b) Same gas with no positive trim does not emit EXHAUST_AIR_LEAK_UPSTREAM.
- (c) Downstream air-leak reading still emits EXHAUST_AIR_LEAK.
- (d) Chased rich misfire (hc=1500 > rich_ndir_hc_min=1000) with +15 % trim keeps RICH_MISFIRE.

Source: ``labs/gaslab/wiki/05_fault_atlas_part_a.md`` §FAULT_EXHAUST_AIR_LEAK (``RULING_963`` 963-Q14);
``GAS_WIKI §7.6`` / ``GASWIKI-05 §FAULT_IGNITION_MISFIRE``.
"""

from __future__ import annotations

import pytest

from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading, SampleValidity
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.ranking import classify_top3, rank_candidates
from gaslab.rule_engine import classify


@pytest.fixture(scope="module")
def ontology() -> dict:
    return load_ontology()


def _dna(**overrides: object) -> GasLabDnaView:
    defaults: dict[str, object] = dict(
        engine_displacement_liters=2.0,
        cylinder_count=4,
        number_of_banks=1,
        euro_emission_category="Euro 4",
        fuel_delivery_type="NON_GDI",
        induction_type="NA",
        upstream_o2_type="NARROWBAND",
        has_catalyst=True,
        egr_equipped=False,
        confidence="HIGH",
    )
    defaults.update(overrides)
    return GasLabDnaView(**defaults)  # type: ignore[arg-type]


# ---------------------------------------------------------------------------
# R4(a): R1-box reading with positive fuel trim (+15 %) -> EXHAUST_AIR_LEAK_UPSTREAM
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "reading",
    [
        # O2 > 2.0, moderate HC (would hit collision RICH_MISFIRE without upstream rule)
        GasReading(hc=350, co=3.5, co2=11.0, o2=2.5, nox=30),
        # O2 > 2.0, normal HC (would hit collision EXHAUST_AIR_LEAK without upstream rule)
        GasReading(hc=80, co=2.5, co2=11.8, o2=2.5, nox=30),
        # O2 <= 2.0, normal HC (outside collision rule, inside R1 box)
        GasReading(hc=80, co=2.5, co2=12.5, o2=1.5, nox=30),
        # O2 <= 2.0, moderate HC (outside collision rule, inside R1 box)
        GasReading(hc=400, co=4.2, co2=11.0, o2=1.2, nox=30),
    ],
    ids=["o2_hi_hc_mod", "o2_hi_hc_norm", "o2_lo_hc_norm", "o2_lo_hc_mod"],
)
def test_r4a_upstream_leak_with_positive_trim(ontology: dict, reading: GasReading) -> None:
    """R4(a): R1-box gas with fuel_trim=+15 % emits EXHAUST_AIR_LEAK_UPSTREAM."""
    dna = _dna()
    sig, validity = classify(
        reading, dna, EngineStateBucket.STABILIZED_IDLE, ontology, fuel_trim=15.0
    )
    assert sig is ChemicalSignature.EXHAUST_AIR_LEAK_UPSTREAM
    assert validity is SampleValidity.VALID

    ranked = rank_candidates(
        reading, dna, EngineStateBucket.STABILIZED_IDLE, ontology, fuel_trim=15.0
    )
    assert ranked[0].signature is ChemicalSignature.EXHAUST_AIR_LEAK_UPSTREAM

    top3 = classify_top3(
        reading, dna, EngineStateBucket.STABILIZED_IDLE, ontology, fuel_trim=15.0
    )
    assert top3[0][0] == "exhaust_leak"


@pytest.mark.parametrize("trim", [10.0, 15.0, 25.0])
def test_r4a_trim_band_boundaries_emit_upstream(ontology: dict, trim: float) -> None:
    """Exact wiki floor (+10.0 %) through +25.0 % emits EXHAUST_AIR_LEAK_UPSTREAM."""
    reading = GasReading(hc=350, co=3.5, co2=11.0, o2=2.5, nox=30)
    sig, _ = classify(
        reading, _dna(), EngineStateBucket.STABILIZED_IDLE, ontology, fuel_trim=trim
    )
    assert sig is ChemicalSignature.EXHAUST_AIR_LEAK_UPSTREAM


# ---------------------------------------------------------------------------
# R4(b): Same gas with no positive trim -> NOT EXHAUST_AIR_LEAK_UPSTREAM
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("trim", [None, 0.0, -15.0, 9.9])
def test_r4b_same_gas_without_positive_trim_does_not_emit_upstream(
    ontology: dict, trim: float | None
) -> None:
    """R4(b): without fuel_trim >= +10 %, the R1-box reading stays on its BASE state."""
    dna = _dna()
    rich_misfire_like = GasReading(hc=350, co=3.5, co2=11.0, o2=2.5, nox=30)
    sig_rm, _ = classify(
        rich_misfire_like, dna, EngineStateBucket.STABILIZED_IDLE, ontology, fuel_trim=trim
    )
    assert sig_rm is not ChemicalSignature.EXHAUST_AIR_LEAK_UPSTREAM
    assert sig_rm is ChemicalSignature.RICH_MISFIRE

    low_o2_point = GasReading(hc=80, co=2.5, co2=12.5, o2=1.5, nox=30)
    sig_lo, _ = classify(
        low_o2_point, dna, EngineStateBucket.STABILIZED_IDLE, ontology, fuel_trim=trim
    )
    assert sig_lo is not ChemicalSignature.EXHAUST_AIR_LEAK_UPSTREAM


# ---------------------------------------------------------------------------
# R4(c): Downstream air-leak reading still emits EXHAUST_AIR_LEAK
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "reading",
    [
        GasReading(hc=30, co=0.2, co2=11.5, o2=4.5, nox=20),
        GasReading(hc=40, co=0.4, co2=12.0, o2=2.8, nox=20),
    ],
    ids=["downstream_o2_4p5", "downstream_o2_2p8"],
)
@pytest.mark.parametrize("trim", [None, 0.0, 15.0])
def test_r4c_downstream_air_leak_stays_exhaust_air_leak(
    ontology: dict, reading: GasReading, trim: float | None
) -> None:
    """R4(c): downstream exhaust air leak stays EXHAUST_AIR_LEAK regardless of trim."""
    sig, _ = classify(
        reading, _dna(), EngineStateBucket.STABILIZED_IDLE, ontology, fuel_trim=trim
    )
    assert sig is ChemicalSignature.EXHAUST_AIR_LEAK


# ---------------------------------------------------------------------------
# C1(d): Chased rich misfire (HC > rich_ndir_hc_min = 1000) keeps RICH_MISFIRE
# ---------------------------------------------------------------------------


def test_c1d_chased_misfire_keeps_rich_misfire(ontology: dict) -> None:
    """C1(d): high-HC chased misfire (hc=1500 > 1000) with +15 % trim keeps RICH_MISFIRE."""
    reading = GasReading(hc=1500, co=3.0, co2=11.5, o2=2.5, nox=30)
    sig, _ = classify(
        reading, _dna(), EngineStateBucket.STABILIZED_IDLE, ontology, fuel_trim=15.0
    )
    assert sig is ChemicalSignature.RICH_MISFIRE


def test_c1_hc_at_exact_rich_ndir_hc_min_boundary_emits_upstream(ontology: dict) -> None:
    """At hc == rich_ndir_hc_min (1000 ppm), upstream leak rule still admits the reading."""
    reading = GasReading(hc=1000, co=3.0, co2=11.5, o2=2.5, nox=30)
    sig, _ = classify(
        reading, _dna(), EngineStateBucket.STABILIZED_IDLE, ontology, fuel_trim=15.0
    )
    assert sig is ChemicalSignature.EXHAUST_AIR_LEAK_UPSTREAM


# ---------------------------------------------------------------------------
# Guards & ontology provenance
# ---------------------------------------------------------------------------


def test_guards_invalid_triangle_masking_and_high_idle(ontology: dict) -> None:
    """Validity gate, Pri-85 masking, and STABILIZED_IDLE state gate remain intact."""
    dna = _dna()
    # Triangle sum 3.0 + 9.9 + 0.8 = 13.7 < 14.0 -> SAMPLE_INVALID
    invalid_reading = GasReading(hc=100, co=3.0, co2=9.9, o2=0.8, nox=30)
    sig_inv, val_inv = classify(
        invalid_reading, dna, EngineStateBucket.STABILIZED_IDLE, ontology, fuel_trim=15.0
    )
    assert sig_inv is ChemicalSignature.SAMPLE_INVALID
    assert val_inv is SampleValidity.INVALID

    # Pri-85 masking: hc > 1000, o2 > 3.0, nox < 50, co <= 2.6 -> IGNITION_MISFIRE
    mask_reading = GasReading(hc=1200, co=1.5, co2=11.7, o2=3.1, nox=30)
    sig_mask, _ = classify(
        mask_reading, dna, EngineStateBucket.STABILIZED_IDLE, ontology, fuel_trim=15.0
    )
    assert sig_mask is ChemicalSignature.IGNITION_MISFIRE

    # Non-idle bucket does not emit EXHAUST_AIR_LEAK_UPSTREAM
    r1_reading = GasReading(hc=350, co=3.5, co2=11.0, o2=2.5, nox=30)
    sig_hi, _ = classify(
        r1_reading, dna, EngineStateBucket.REGULATORY_HIGH_IDLE, ontology, fuel_trim=15.0
    )
    assert sig_hi is not ChemicalSignature.EXHAUST_AIR_LEAK_UPSTREAM


def test_ontology_entry_matches_r1_wiki_box(ontology: dict) -> None:
    """R1: ontology bounds match GASWIKI-05 §FAULT_EXHAUST_AIR_LEAK (963-Q14) verbatim."""
    entry = ontology["faults"]["EXHAUST_AIR_LEAK_UPSTREAM"]
    assert entry["operating_state"] == "STABILIZED_IDLE"
    assert entry["fuel_trim_min"] == 10.0
    sig = entry["signature"]
    assert sig["co"] == {"min": 0.9, "max": 5.5}
    assert sig["o2"] == {"min": 0.6, "max": 3.1}
    assert sig["co2"] == {"min": 9.9, "max": 14.2}
    assert sig["lambda"] == {"min": 0.87, "max": 1.12}
