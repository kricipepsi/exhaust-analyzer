"""KR1 rate ratchet test for GASLab boundary-grid classification (T-AUD-1049)."""

from __future__ import annotations

from typing import Any

import pytest
from gaslab.brettschneider import lambda_chem
from gaslab.contracts import GasReading, SampleValidity
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.validity_gates import sample_validity
from harness.descriptor import FaultBox
from harness.generators.boundary import BoundaryGenerator
from tests.fixtures.descriptor import build_gaslab_descriptor

_DIM_ATTR: tuple[tuple[str, str], ...] = (
    ("gas_hc", "hc"),
    ("gas_co", "co"),
    ("gas_co2", "co2"),
    ("gas_o2", "o2"),
    ("gas_nox", "nox"),
)

_GRAMMAR_GATED: frozenset[str] = frozenset(
    {"SAMPLE_INVALID", "COOLANT_LEAK_INTERNAL", "EXHAUST_AIR_LEAK_UPSTREAM"}
)

_EXPECTED_VALID_POINTS = 412  # T-AUD-1053 on 7c55e853; PRD_GASLab KR1 boundary-grid valid subset
_RATCHET_FLOOR = 399  # T-AUD-1053 on 7c55e853 (96.8%); PRD_GASLab KR1 target >= 95%


def _containing_boxes(
    reading: GasReading,
    dna: GasLabDnaView,
    boxes: dict[str, FaultBox],
    ontology: dict[str, Any],
) -> list[str]:
    faults: dict[str, dict[str, Any]] = ontology["faults"]
    lam = lambda_chem(reading)
    hits: list[str] = []
    for sig, box in boxes.items():
        if sig in _GRAMMAR_GATED:
            continue
        entry = faults.get(sig, {})
        if entry.get("requires_dtc"):
            continue
        if not all(
            box.dimensions[d_key][0] <= getattr(reading, attr) <= box.dimensions[d_key][1]
            for d_key, attr in _DIM_ATTR
        ):
            continue
        lam_range = (entry.get("signature") or {}).get("lambda")
        if lam_range is not None and not (lam_range["min"] <= lam <= lam_range["max"]):
            continue
        dna_gate = entry.get("dna_gate")
        if dna_gate is not None:
            field_attr = dna_gate["field"].rsplit(".", 1)[-1]
            if getattr(dna, field_attr) != dna_gate["value"]:
                continue
        hits.append(sig)
    return hits


def _d_ok(verdict: dict[str, Any], hits: list[str]) -> bool:
    if verdict["oracle"] == "inside":
        return verdict["actual"] in hits
    return verdict["actual"] != verdict["box"]


@pytest.mark.slow
def test_kr1_rate_ratchet() -> None:
    """Measure KR1 on valid boundary-grid points with the ruled oracle and pin the ratchet floor."""
    desc = build_gaslab_descriptor()
    ontology = load_ontology()
    gen = BoundaryGenerator(desc)
    report = gen.run()

    n = 0
    correct = 0
    for case, verdict in zip(report.cases, report.verdicts, strict=True):
        row = gen._build_row(case.point, desc.boxes[case.box_signature].context)
        try:
            reading, ctx = desc.build_args(row)
        except ValueError:
            continue
        if sample_validity(reading) == SampleValidity.INVALID:
            continue
        hits = _containing_boxes(reading, ctx.dna, desc.boxes, ontology)
        if verdict["oracle"] == "inside" and not hits:
            continue
        n += 1
        if _d_ok(verdict, hits):
            correct += 1

    rate = (correct / n) if n else 0.0
    assert n == _EXPECTED_VALID_POINTS, (
        f"Expected {_EXPECTED_VALID_POINTS} valid boundary-grid points, got {n}"
    )
    assert correct >= _RATCHET_FLOOR, (
        f"KR1 {correct}/{n} = {rate:.1%}; target 95 % (PRD_GASLab KR1); ratchet floor {_RATCHET_FLOOR}"
    )
