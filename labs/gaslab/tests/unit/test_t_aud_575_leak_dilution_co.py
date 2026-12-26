"""T-AUD-575: an air-diluted sample is EXHAUST_AIR_LEAK even when its CO is below the 0.1 % floor.

Air dilution lowers CO, CO2 and HC and raises O2, so the EXHAUST_AIR_LEAK CO floor is waived when
CO + CO2 < 12.0 % vol (below the undiluted 12.53-14.31 % at lambda 1.05-1.15, T-AUD-528 463/Q02).
"""

from __future__ import annotations

import pytest

from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading, SampleValidity
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.rule_engine import classify


@pytest.fixture(scope="module")
def ontology() -> dict:
    return load_ontology()


def _dna() -> GasLabDnaView:
    """The minimal valid DNA of ``test_rule_engine._dna()``."""
    return GasLabDnaView(
        engine_displacement_liters=2.0,
        cylinder_count=4,
        number_of_banks=1,
        euro_emission_category="Euro 4",
        fuel_delivery_type="PORT",
        induction_type="NA",
        upstream_o2_type="WIDEBAND",
        has_catalyst=True,
        egr_equipped=False,
        confidence="HIGH",
    )


def _classify(
    ontology: dict, fuel_trim: float | None = None, **gases: object,
) -> tuple[ChemicalSignature, SampleValidity]:
    reading = GasReading(**gases)  # type: ignore[arg-type]
    return classify(reading, _dna(), EngineStateBucket.STABILIZED_IDLE, ontology, fuel_trim=fuel_trim)


# D40: 40 % air into stoichiometric exhaust (CO + CO2 8.83, sum 17.53).
_D40 = dict(hc=60, co=0.03, co2=8.8, o2=8.7, nox=30)


def test_a_diluted_sample_below_co_floor_is_leak(ontology: dict) -> None:
    chem, validity = _classify(ontology, **_D40)
    assert chem == ChemicalSignature.EXHAUST_AIR_LEAK
    assert validity == SampleValidity.EXTERNAL_O2_SUSPECT


def test_b_lean_mixture_l115_stays_lean(ontology: dict) -> None:
    """The lean idle reading of ``test_lean_mixture_vacuum_leak_normalises`` (CO + CO2 12.05)."""
    chem, _ = _classify(ontology, hc=100, co=0.05, co2=12.0, o2=3.0, nox=100)
    assert chem == ChemicalSignature.LEAN_MIXTURE


def test_c_d60_stays_invalid(ontology: dict) -> None:
    """60 % air: sum 18.6 is above ``sum_external_o2_max`` 18.0."""
    assert _classify(ontology, hc=40, co=0.02, co2=5.9, o2=12.7, nox=20) == (
        ChemicalSignature.SAMPLE_INVALID, SampleValidity.INVALID,
    )


def test_d_leak_inside_old_co_band_is_still_leak(ontology: dict) -> None:
    chem, _ = _classify(ontology, hc=60, co=0.3, co2=11.0, o2=6.0, nox=30)
    assert chem == ChemicalSignature.EXHAUST_AIR_LEAK


def test_e_d40_with_flat_trim_is_sampling_leak(ontology: dict) -> None:
    """Above ``sum_valid_max``, flat STFT routes the diluted sample to the §4.4 sampling-leak split."""
    assert _classify(ontology, fuel_trim=2.0, **_D40) == (ChemicalSignature.SAMPLE_INVALID, SampleValidity.INVALID)


def test_f_low_triangle_sample_is_invalid(ontology: dict) -> None:
    """T-AUD-1164: sum 13.03 < 14 is an invalid sample, not a leak (air raises the sum)."""
    assert _classify(ontology, hc=50, co=0.03, co2=9.0, o2=4.0, nox=30) == (
        ChemicalSignature.SAMPLE_INVALID, SampleValidity.INVALID,
    )


def test_g_corpus_leak_just_below_edge_is_leak(ontology: dict) -> None:
    """The era1_016 idle reading (CO + CO2 11.52)."""
    chem, _ = _classify(ontology, hc=45, co=0.02, co2=11.5, o2=5.5, nox=30)
    assert chem == ChemicalSignature.EXHAUST_AIR_LEAK


def test_h_edge_is_exclusive(ontology: dict) -> None:
    """CO + CO2 exactly 12.0: no waiver, the base classification holds."""
    assert _classify(ontology, hc=45, co=0.02, co2=11.98, o2=5.5, nox=30) == (
        ChemicalSignature.LEAN_MIXTURE, SampleValidity.VALID,
    )


def test_i_old_band_leak_above_edge_is_kept(ontology: dict) -> None:
    """CO 0.3 inside the old band, CO + CO2 12.8 above the edge: the base leak verdict holds."""
    assert _classify(ontology, hc=60, co=0.3, co2=12.5, o2=4.5, nox=30) == (
        ChemicalSignature.EXHAUST_AIR_LEAK, SampleValidity.VALID,
    )
