"""T-AUD-982: EGR_STUCK_OPEN idle CO 0.0-2.5 %; the band above 0.5 % needs a normalising 2500 RPM reading.

R1 widens the box to GASWIKI-06B §FAULT_EGR_STUCK_OPEN idle CO 0.0–2.5 % (963-Q18). R2: above ``ungated_co_max`` the
candidate stays only when a VALID high-idle reading normalises (lambda inside the NORMAL_OPERATION band, HC and CO
below the idle values). R4: RICH_MISFIRE keeps HC above ``rich_ndir_hc_min`` in that band. Plan: progress note
T-AUD-982; correction 1 (R4 option B, pairwise co-survival).
"""

from __future__ import annotations

import pytest

from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading, SampleValidity
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.ranking import rank_candidates
from gaslab.rule_engine import classify
from gaslab.validity_gates import sample_validity

_EGR = ChemicalSignature.EGR_STUCK_OPEN
_IDLE = EngineStateBucket.STABILIZED_IDLE

# idle I: co 1.2 is above ungated_co_max 0.5
_I = GasReading(hc=600, co=1.2, co2=13.0, o2=0.5, nox=20)
# normalising high idle HN: lambda 1.0089, VALID, HC and CO below I
_HN = GasReading(hc=60, co=0.1, co2=15.0, o2=0.3, nox=60)
# (g) co+co2+o2 9.4 is under the triangle floor: INVALID, lambda 1.0147
_INVALID_HIGH = GasReading(hc=60, co=0.1, co2=9.0, o2=0.3, nox=60)

# case: (idle, reading_high, egr_equipped, expected or None for "not EGR_STUCK_OPEN", rank top must equal classify)
_CASES = {
    "a": (_I, _HN, True, _EGR, True),
    "b": (_I, None, True, None, False),
    "c": (_I, _I, True, None, False),
    "d": (_I, GasReading(hc=700, co=0.1, co2=15.0, o2=0.3, nox=60), True, None, False),  # HC up
    "e": (_I, GasReading(hc=60, co=1.3, co2=14.0, o2=0.9, nox=60), True, None, False),  # CO up, lambda 1.0015
    "f": (_I, GasReading(hc=60, co=0.1, co2=13.0, o2=3.0, nox=60), True, None, False),  # lambda 1.1546
    "g": (_I, _INVALID_HIGH, True, None, False),
    "h": (_I, _HN, False, None, False),
    "i": (GasReading(hc=600, co=0.4, co2=13.0, o2=1.0, nox=20), None, True, _EGR, False),
    "j": (GasReading(hc=1500, co=2.5, co2=12.0, o2=2.0, nox=20), _HN, True, ChemicalSignature.RICH_MISFIRE, True),
    "k": (GasReading(hc=300, co=0.8, co2=14.0, o2=1.0, nox=20), _HN, True, _EGR, True),
}


@pytest.fixture(scope="module")
def ontology() -> dict:
    return load_ontology()


def _dna(egr_equipped: bool) -> GasLabDnaView:
    return GasLabDnaView(
        engine_displacement_liters=1.6,
        cylinder_count=4,
        number_of_banks=1,
        euro_emission_category="EURO_4",
        fuel_delivery_type="PORT_INJECTION",
        induction_type="NATURALLY_ASPIRATED",
        upstream_o2_type="NARROWBAND",
        has_catalyst=True,
        egr_equipped=egr_equipped,
    )


def test_case_g_premise() -> None:
    """Case g's high-idle reading is INVALID, so it is no normalising evidence."""
    assert sample_validity(_INVALID_HIGH) == SampleValidity.INVALID


@pytest.mark.parametrize("case", sorted(_CASES))
def test_egr_co_gate(ontology: dict, case: str) -> None:
    reading, reading_high, egr_equipped, expected, rank_equal = _CASES[case]
    if case == "g":
        assert sample_validity(reading_high) == SampleValidity.INVALID
    dna = _dna(egr_equipped)
    chem, _ = classify(reading, dna, _IDLE, ontology, reading_high=reading_high)
    if expected is None:
        assert chem != _EGR
    else:
        assert chem == expected
    if rank_equal:
        assert rank_candidates(reading, dna, _IDLE, ontology, reading_high=reading_high)[0].signature == chem
