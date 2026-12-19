"""T-AUD-1043: GASLab fuel-trim split — idle ``fuel_trim`` vs 2500 RPM ``fuel_trim_high``.

R1-R3: ``fuel_trim`` is the stabilized-idle total fuel trim (leak and O2-bias rules);
``fuel_trim_high`` is the 2500 RPM / high-idle total fuel trim read only by the
mechanical-wear branch of ``resolution.apply_differentiators`` (GAS_VOCABULARY §10.8).

All three public/internal entry points (``classify``, ``rank_candidates``, ``process``)
must agree on cases (a), (b), and (c).
"""

from __future__ import annotations

import pytest

from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.process import GasLabContext, process
from gaslab.ranking import rank_candidates
from gaslab.rule_engine import classify

IDLE = GasReading(hc=500, co=0.9, co2=13.0, o2=0.2, nox=50)
HIGH = GasReading(hc=30, co=0.15, co2=15.2, o2=0.1, nox=50)
_STATE = EngineStateBucket.STABILIZED_IDLE


@pytest.fixture(scope="module")
def ontology() -> dict:
    return load_ontology()


def _dna() -> GasLabDnaView:
    """Match ``_dna()`` defaults of ``test_rule_engine.py``."""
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


def _run_entry_point(
    entry_point: str,
    ontology: dict,
    *,
    fuel_trim: float | None = None,
    fuel_trim_high: float | None = None,
) -> ChemicalSignature:
    dna = _dna()
    kwargs: dict[str, object] = {"reading_high": HIGH}
    if fuel_trim is not None:
        kwargs["fuel_trim"] = fuel_trim
    if fuel_trim_high is not None:
        kwargs["fuel_trim_high"] = fuel_trim_high

    if entry_point == "classify":
        return classify(IDLE, dna, _STATE, ontology, **kwargs)[0]  # type: ignore[arg-type]
    if entry_point == "rank_candidates":
        return rank_candidates(IDLE, dna, _STATE, ontology, **kwargs)[0].signature  # type: ignore[arg-type]
    if entry_point == "process":
        ctx = GasLabContext(dna=dna, engine_state=_STATE, **kwargs)  # type: ignore[arg-type]
        return process(IDLE, ctx).chemical_state
    raise ValueError(f"Unknown entry_point: {entry_point}")


@pytest.mark.parametrize("entry_point", ["classify", "rank_candidates", "process"])
@pytest.mark.parametrize(
    ("case_id", "fuel_trim", "fuel_trim_high", "expected"),
    [
        ("a_idle_only_neg15", -15.0, None, ChemicalSignature.WORN_VALVE_SEALS),
        ("b_high_neg15", None, -15.0, ChemicalSignature.RICH_MIXTURE),
        ("c_high_pos2", None, 2.0, ChemicalSignature.WORN_VALVE_SEALS),
    ],
)
def test_trim_split_wear_routing(
    ontology: dict,
    entry_point: str,
    case_id: str,
    fuel_trim: float | None,
    fuel_trim_high: float | None,
    expected: ChemicalSignature,
) -> None:
    """Idle ``fuel_trim`` does not gate wear routing; 2500 RPM ``fuel_trim_high`` does."""
    del case_id
    actual = _run_entry_point(
        entry_point,
        ontology,
        fuel_trim=fuel_trim,
        fuel_trim_high=fuel_trim_high,
    )
    assert actual == expected
