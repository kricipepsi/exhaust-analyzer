"""Validation audit helpers for GASLab.

Pure functions used by the T-P5-1 validation suite: collision audit
(unresolved overlapping fault pairs) and vocabulary-threshold parsing
(wiki-drift guard). Source: ``GasLabIteration §5``.
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any

import yaml


# ---------------------------------------------------------------------------
# Collision audit
# ---------------------------------------------------------------------------


def _signatures_overlap(sig_a: dict, sig_b: dict) -> bool:
    """Return True if two fault signatures overlap in all six dimensions."""
    for gas in ("hc", "co", "co2", "o2", "nox", "lambda"):
        a_min = sig_a[gas]["min"]
        a_max = sig_a[gas]["max"]
        b_min = sig_b[gas]["min"]
        b_max = sig_b[gas]["max"]
        if a_min > b_max or b_min > a_max:
            return False
    return True


def _is_catch_all(entry: dict) -> bool:
    """Return True if the fault entry carries ``signature_type: catch_all``."""
    return entry.get("signature_type") == "catch_all"


def _is_filtering_edge(edge: dict) -> bool:
    """Return True if ``resolution.py`` can drop or route a candidate on this edge.

    ``dna`` edges filter on a DNA field; ``rpm_differential`` edges filter on
    ``appears_in_states`` or route on ``route_when_matched``. ``physical_check``
    edges and note-only edges are informational and never filter
    (``resolution.apply_differentiators``). T-GASA-10, F-C2-13.
    """
    kind = edge.get("type")
    if kind == "dna":
        return True
    if kind == "rpm_differential":
        return bool(edge.get("appears_in_states") or edge.get("route_when_matched"))
    return False


def _has_resolution(entry: dict) -> bool:
    """Return True if the fault entry carries a DNA gate or a filtering differentiator edge."""
    if entry.get("dna_gate"):
        return True
    return any(_is_filtering_edge(e) for e in entry.get("differentiator_edges") or [])


def _dna_constraints(entry: dict) -> list[tuple[str, bool, Any]]:
    """Return the entry's DNA constraints as ``(field, must_equal, value)``: its ``dna_gate`` and ``dna`` edges."""
    out: list[tuple[str, bool, Any]] = []
    gate = entry.get("dna_gate")
    if gate:
        out.append((gate.get("field"), True, gate.get("value")))
    for edge in entry.get("differentiator_edges") or []:
        if edge.get("type") != "dna":
            continue
        if "not_equals" in edge:
            out.append((edge.get("field"), False, edge["not_equals"]))
        elif "equals" in edge:
            out.append((edge.get("field"), True, edge["equals"]))
    return out


def _dna_exclusive(entry_a: dict, entry_b: dict) -> bool:
    """True when no vehicle passes both entries' DNA constraints (equals v1 vs equals v2, or equals v vs not v)."""
    for field_a, eq_a, val_a in _dna_constraints(entry_a):
        for field_b, eq_b, val_b in _dna_constraints(entry_b):
            if field_a != field_b:
                continue
            if eq_a and eq_b and val_a != val_b:
                return True
            if eq_a != eq_b and val_a == val_b:
                return True
    return False


def _state_set(entry: dict) -> set[str] | None:
    """Return the states named by the entry's ``rpm_differential`` ``appears_in_states`` edges, or None."""
    states = [
        set(edge["appears_in_states"])
        for edge in entry.get("differentiator_edges") or []
        if edge.get("type") == "rpm_differential" and edge.get("appears_in_states")
    ]
    return set().union(*states) if states else None


def _routes(entry: dict) -> bool:
    """True when the entry carries a ``route_when_matched`` edge: the route decides the pair."""
    return any(
        edge.get("type") == "rpm_differential" and edge.get("route_when_matched")
        for edge in entry.get("differentiator_edges") or []
    )


def _separated(entry_a: dict, entry_b: dict) -> bool:
    """True when a gate or edge keeps both faults from surviving together (T-AUD-835, T-AUD-673 D15).

    A one-sided or shared gate does not separate: on a vehicle that passes it both faults survive
    ``resolution.apply_differentiators``.
    """
    if _dna_exclusive(entry_a, entry_b) or _routes(entry_a) or _routes(entry_b):
        return True
    states_a, states_b = _state_set(entry_a), _state_set(entry_b)
    return states_a is not None and states_b is not None and not states_a & states_b


def find_uncovered_overlaps(ontology: dict) -> list[tuple[str, str]]:
    """Return fault pairs whose signatures overlap with no resolution path.

    A pair is "uncovered" when their per-gas bounds overlap in all six
    dimensions AND no gate or edge separates them (``_separated``; T-AUD-835:
    a one-sided or shared gate no longer hides the pair).  SAMPLE_INVALID is excluded from the comparison
    because its catch-all signature would flag every other fault as overlapping.

    Source: ``GasLabIteration §5`` collision audit.
    """
    faults: dict[str, dict[str, Any]] = ontology.get("faults", {})
    names = sorted(faults.keys())
    uncovered: list[tuple[str, str]] = []

    for i, name_a in enumerate(names):
        if name_a == "SAMPLE_INVALID":
            continue
        entry_a = faults[name_a]
        if _is_catch_all(entry_a):
            continue
        sig_a = entry_a.get("signature")
        if sig_a is None:
            continue

        for j in range(i + 1, len(names)):
            name_b = names[j]
            if name_b == "SAMPLE_INVALID":
                continue
            entry_b = faults[name_b]
            if _is_catch_all(entry_b):
                continue
            sig_b = entry_b.get("signature")
            if sig_b is None:
                continue

            if _separated(entry_a, entry_b):
                continue

            if _signatures_overlap(sig_a, sig_b):
                uncovered.append((name_a, name_b))

    return uncovered


# ---------------------------------------------------------------------------
# Wiki-drift guard
# ---------------------------------------------------------------------------

# Map GAS_VOCABULARY §10 subsection numbers to the short gas keys used in
# gas_lab_ontology.yaml and the rule engine.  Source: GAS_VOCABULARY §10.
_SECTION_TO_GAS: dict[str, str] = {
    "10.1": "hc",              # vocab: GAS_VOCABULARY §10.1
    "10.2": "co",              # vocab: GAS_VOCABULARY §10.2
    "10.3": "co2",             # vocab: GAS_VOCABULARY §10.3
    "10.4": "o2",              # vocab: GAS_VOCABULARY §10.4
    "10.5": "nox",             # vocab: GAS_VOCABULARY §10.5
    "10.6": "volumetric_sum",  # vocab: GAS_VOCABULARY §10.6
    "10.7": "lambda",          # vocab: GAS_VOCABULARY §10.7
}


def parse_vocabulary_thresholds(vocab_md: Path) -> dict[str, dict[str, dict[str, float]]]:
    """Parse per-gas threshold tables from ``GAS_VOCABULARY.md §10``.

    Returns a dict keyed by short gas name (``"hc"``, ``"co"``, …) whose
    values are tier-name → ``{min, max}`` mappings.  Only ``min`` and/or
    ``max`` are present when the tier defines that bound; open-ended tiers
    omit the missing key.

    The function extracts YAML blocks from the markdown fenced sections
    beneath each ``### 10.N`` heading.  If the markdown table format
    changes, this function raises ``ValueError`` — the wiki-drift test
    fails loudly, which is the intended behaviour.
    """
    text = vocab_md.read_text(encoding="utf-8")
    result: dict[str, dict[str, dict[str, float]]] = {}

    for section_num, gas_key in _SECTION_TO_GAS.items():
        pattern = re.compile(
            rf"###\s+{re.escape(section_num)}\s.*?\n\n```yaml\n(.*?)```",
            re.DOTALL,
        )
        match = pattern.search(text)
        if match is None:
            raise ValueError(
                f"Could not find §{section_num} YAML block in {vocab_md}. "
                f"Has the markdown table format changed?"
            )
        yaml_text = match.group(1)
        parsed: dict[str, dict[str, dict[str, float]]] = yaml.safe_load(yaml_text)
        result[gas_key] = parsed.get("thresholds", {})

    return result
