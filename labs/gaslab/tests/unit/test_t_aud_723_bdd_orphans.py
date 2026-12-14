"""T-AUD-723 (F-D2-26): tests for the orphan scenarios of ``docs/BDD_GASLab.md``.

One test per scenario. Each test asserts the scenario's Then clause on current behaviour.
T-AUD-781 corrected the scenario at line 298 to the code (UNCLASSIFIED, T-AUD-374) and added its test.
"""

from __future__ import annotations

import os
import subprocess
import sys

import pytest

from gaslab.brettschneider import lambda_chem
from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading, SampleValidity
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.process import GasLabContext, process
from gaslab.resolution import apply_differentiators
from gaslab.rule_engine import _candidate_rank, _matching_fault_candidates, _resolve_candidates, classify

_IDLE = EngineStateBucket.STABILIZED_IDLE


@pytest.fixture(scope="module")
def ontology() -> dict:
    return load_ontology()


def _dna(**overrides: object) -> GasLabDnaView:
    """Build a minimal valid ``GasLabDnaView`` with optional overrides."""
    defaults: dict[str, object] = dict(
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
    defaults.update(overrides)
    return GasLabDnaView(**defaults)  # type: ignore[arg-type]


# BDD_GASLab.md:68 — NOx is included when the analyser reports it
def test_nox_correction_added_to_4gas_lambda() -> None:
    """A non-zero NOx channel adds NOx_ppm/1e6 × 0.5 / vol_frac to the 4-gas lambda (GAS_VOCABULARY §6)."""
    without_nox = lambda_chem(GasReading(hc=50, co=0.5, co2=14.5, o2=1.0, nox=0))
    with_nox = lambda_chem(GasReading(hc=50, co=0.5, co2=14.5, o2=1.0, nox=1000))
    nox_correction = 1000 / 1_000_000 * 0.5 / 0.16  # vol_frac = (0.5 + 14.5 + 1.0) / 100
    assert with_nox - without_nox == pytest.approx(nox_correction, abs=1e-12)
    assert nox_correction == pytest.approx(0.003125)


# BDD_GASLab.md:73 — A degenerate all-zero sample returns a safe value
def test_all_zero_sample_lambda_sentinel_and_invalid(ontology: dict) -> None:
    """A zero carbon sum returns the 1.0 sentinel; validity gating flags SAMPLE_INVALID independently."""
    reading = GasReading(hc=0, co=0.0, co2=0.0, o2=0.0, nox=0)
    assert lambda_chem(reading) == 1.0
    assert classify(reading, _dna(), _IDLE, ontology) == (
        ChemicalSignature.SAMPLE_INVALID, SampleValidity.INVALID,
    )


# BDD_GASLab.md:144 — A catalyst fault is impossible on a catalyst-free vehicle
@pytest.mark.parametrize(
    ("reading", "catalyst_fault"),
    [
        (GasReading(hc=100, co=0.7, co2=14.0, o2=0.5, nox=50), "CATALYST_NOT_LIGHTING_OFF"),
        (GasReading(hc=300, co=2.0, co2=11.5, o2=0.5, nox=600), "CATALYST_OVERWHELMED"),
    ],
)
def test_no_catalyst_fault_survives_without_catalyst(
    ontology: dict, reading: GasReading, catalyst_fault: str,
) -> None:
    """Catalyst chemistry with has_catalyst=False leaves no CATALYST_* candidate and no CATALYST_* verdict."""
    with_cat = _dna(has_catalyst=True)
    no_cat = _dna(has_catalyst=False)
    # Control: the chemistry matches the catalyst fault, which wins when a catalyst is fitted.
    assert catalyst_fault in _matching_fault_candidates(reading, _IDLE, ontology, no_cat)
    assert classify(reading, with_cat, _IDLE, ontology)[0] == ChemicalSignature(catalyst_fault)

    survivors = _resolve_candidates(
        _matching_fault_candidates(reading, _IDLE, ontology, no_cat), reading, no_cat, ontology, _IDLE,
    )
    assert [c for c in survivors if c.startswith("CATALYST_")] == []
    assert not classify(reading, no_cat, _IDLE, ontology)[0].value.startswith("CATALYST_")


# BDD_GASLab.md:274 — A wear pattern with no matching leaf drops the whole family
def test_wear_family_dropped_when_no_leaf_matches(ontology: dict) -> None:
    """Co-surviving WORN_* and POA_SIGNATURE with no idle→2500 leaf pattern are all removed."""
    family = {"POA_SIGNATURE", "WORN_ENGINE", "WORN_VALVE_SEALS", "WORN_PISTON_RINGS"}
    candidates = ["NORMAL_OPERATION", "POA_SIGNATURE", "WORN_ENGINE", "WORN_VALVE_SEALS", "WORN_PISTON_RINGS"]
    reading = GasReading(hc=200, co=0.2, co2=15.0, o2=0.2, nox=50)

    # Control: a valve-seal pattern (HC drops to <= 35 ppm at 2500, λ ≈ 1.0) keeps one leaf.
    seals_high = GasReading(hc=20, co=0.1, co2=15.0, o2=0.15, nox=50)
    routed = apply_differentiators(candidates, reading, _dna(), ontology, _IDLE, reading_high=seals_high)
    assert [c for c in routed if c in family] == ["WORN_VALVE_SEALS"]

    # HC 200 → 100 matches no leaf: not seals (HC > 35), rings (idle HC > 150), engine (2500 HC < 150) or POA.
    no_leaf_high = GasReading(hc=100, co=0.2, co2=15.0, o2=0.2, nox=50)
    survivors = apply_differentiators(candidates, reading, _dna(), ontology, _IDLE, reading_high=no_leaf_high)
    assert {c for c in survivors if c.startswith("WORN_") or c == "POA_SIGNATURE"} == set()
    assert [c for c in survivors if c not in family] == ["NORMAL_OPERATION"]


# BDD_GASLab.md:293 — Catch-all signatures are chosen last
def test_catch_all_ranked_after_specific_fault(ontology: dict) -> None:
    """A narrower catch_all signature still loses to a broader specific fault."""
    faults = ontology["faults"]
    catch_all, specific = "EVAP_CANISTER_SATURATED", "INCOMPLETE_COMBUSTION"
    assert faults[catch_all].get("signature_type") == "catch_all"
    assert faults[specific].get("signature_type") != "catch_all"
    # The catch-all is narrower, so only the catch_all flag puts it last.
    assert _candidate_rank(catch_all, faults)[1] < _candidate_rank(specific, faults)[1]
    assert _candidate_rank(specific, faults) < _candidate_rank(catch_all, faults)

    reading = GasReading(hc=250, co=1.0, co2=13.0, o2=0.4, nox=20)
    dna = _dna()
    survivors = _resolve_candidates(
        _matching_fault_candidates(reading, _IDLE, ontology, dna), reading, dna, ontology, _IDLE,
    )
    assert {catch_all, specific} <= set(survivors)
    chem, _ = classify(reading, dna, _IDLE, ontology)
    assert chem == ChemicalSignature.INCOMPLETE_COMBUSTION
    assert chem != ChemicalSignature.EVAP_CANISTER_SATURATED


def _tie_ontology(ontology: dict, order: tuple[str, str]) -> dict:
    """Two faults with one identical signature, declared in ``order``."""
    signature = ontology["faults"]["NORMAL_OPERATION"]["signature"]
    return {"faults": {name: {"operating_state": _IDLE.value, "signature": signature} for name in order}}


_TIE_SCRIPT = """
from gaslab.contracts import EngineStateBucket, GasReading
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.rule_engine import classify
sig = load_ontology()["faults"]["NORMAL_OPERATION"]["signature"]
onto = {"faults": {n: {"operating_state": "STABILIZED_IDLE", "signature": sig} for n in ("RICH_MIXTURE", "LEAN_MIXTURE")}}
dna = GasLabDnaView(engine_displacement_liters=2.0, cylinder_count=4, number_of_banks=1,
    euro_emission_category="Euro 4", fuel_delivery_type="PORT", induction_type="NA",
    upstream_o2_type="WIDEBAND", has_catalyst=True, egr_equipped=False, confidence="HIGH")
chem, validity = classify(GasReading(hc=15, co=0.2, co2=15.0, o2=0.2, nox=50), dna,
    EngineStateBucket.STABILIZED_IDLE, onto)
print(chem.value, validity.value)
"""


# BDD_GASLab.md:303 — Identical candidates resolve deterministically
def test_tied_candidates_resolve_by_declaration_order(ontology: dict) -> None:
    """On a full ranking tie, the fault first in declaration order wins, in every process."""
    reading = GasReading(hc=15, co=0.2, co2=15.0, o2=0.2, nox=50)
    first = classify(reading, _dna(), _IDLE, _tie_ontology(ontology, ("RICH_MIXTURE", "LEAN_MIXTURE")))
    swapped = classify(reading, _dna(), _IDLE, _tie_ontology(ontology, ("LEAN_MIXTURE", "RICH_MIXTURE")))
    assert first[0] == ChemicalSignature.RICH_MIXTURE
    assert swapped[0] == ChemicalSignature.LEAN_MIXTURE

    outputs = set()
    for seed in ("0", "1", "4242"):
        env = dict(os.environ, PYTHONHASHSEED=seed, PYTHONDONTWRITEBYTECODE="1")
        run = subprocess.run(  # noqa: S603 — fixed interpreter and script
            [sys.executable, "-B", "-c", _TIE_SCRIPT], capture_output=True, text=True, env=env, timeout=60, check=True,
        )
        outputs.add(run.stdout.strip())
    assert outputs == {"RICH_MIXTURE VALID"}


# BDD_GASLab.md:322 — A directly-measured lambda is passed through when supplied
def test_lambda_measured_passed_through() -> None:
    """The payload's lambda_measured equals the value the context supplies."""
    reading = GasReading(hc=15, co=0.2, co2=15.0, o2=0.2, nox=50)
    payload = process(reading, GasLabContext(dna=_dna(), engine_state=_IDLE, lambda_measured=1.07))
    assert payload.lambda_measured == 1.07


# BDD_GASLab.md:328 — No directly-measured lambda leaves the field null
def test_lambda_measured_absent_stays_null() -> None:
    """Without lambda_measured in the context, the payload field is null."""
    reading = GasReading(hc=15, co=0.2, co2=15.0, o2=0.2, nox=50)
    payload = process(reading, GasLabContext(dna=_dna(), engine_state=_IDLE))
    assert payload.lambda_measured is None


# BDD_GASLab.md:298 — No surviving candidate yields an unclassified verdict (T-AUD-781)
def test_no_survivor_after_resolution_unclassified(ontology: dict, monkeypatch: pytest.MonkeyPatch) -> None:
    """Candidates match, resolution removes them all: classify emits UNCLASSIFIED, not NORMAL_OPERATION."""
    import gaslab.rule_engine as _re

    reading = GasReading(hc=20, co=0.06, co2=14.5, o2=0.4, nox=40)
    seen: list[list[str]] = []

    def _resolve_all_away(candidates: list[str], *args: object, **kwargs: object) -> list[str]:
        seen.append(list(candidates))
        return []

    monkeypatch.setattr(_re, "_resolve_candidates", _resolve_all_away)
    chem, validity = classify(reading, _dna(), _IDLE, ontology)
    assert seen and seen[-1] != []  # the matching step found candidates; resolution removed them
    assert chem == ChemicalSignature.UNCLASSIFIED
    assert validity == SampleValidity.VALID
