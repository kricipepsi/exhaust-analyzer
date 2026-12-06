"""T-AUD-95 (fix plan G14 ROUND batch): aligned values (P001 P013 P039 P043 P052 P059 P068 P075).

P060/P061 (NF O2 <= 0.5) stay: the corpus healthy case_028 reads O2 0.4 (inside the ±0.20 noise floor, CW0458).
"""

import json
import pathlib

LAB = pathlib.Path(__file__).resolve().parent.parent
KG = LAB / "comlab" / "config" / "kg"
RULES = LAB / "registry" / "rules"
EN_DASH = chr(0x2013)


def _rule(name: str, rule_id: str) -> dict:
    return next(r for r in json.loads((RULES / name).read_text(encoding="utf-8"))["rules"] if r["rule_id"] == rule_id)


def _strings(node: object) -> list[str]:
    if isinstance(node, str):
        return [node]
    if isinstance(node, dict):
        return [t for v in node.values() for t in _strings(v)]
    if isinstance(node, list):
        return [t for v in node for t in _strings(v)]
    return []


def _decoded(path: pathlib.Path) -> str:
    """Every string value of a JSON file, decoded (so a stored \\u2013 escape reads as the dash itself)."""
    return " | ".join(_strings(json.loads(path.read_text(encoding="utf-8")))).replace(EN_DASH, "-")


def test_kg_texts_aligned() -> None:
    names = ("cam_timing.json", "lean_condition.json", "mechanical_wear.json", "non_starter.json")
    kg = " | ".join(_decoded(KG / f) for f in names)
    assert "17-22 inHg" not in kg and "18-22 inHg" in kg
    assert "below 10.0 V starves" not in kg and "lambda > 1.02)" not in kg
    assert "below 10.0 V starves" not in _decoded(LAB / "comlab" / "config" / "global_fault_registry.json")


def test_rules_aligned() -> None:
    nf2 = _rule("no_fault.json", "NF-002")
    co2 = [e for k, v in nf2.items() if k.endswith("_evidence") for e in v if e.get("pid") == "co2"]
    assert [e["value"] for e in co2] == [14.5]
    assert "lambda > 1.05" in _rule("lean_condition.json", "LC-001")["description"]
    assert "~16% theoretical" not in _rule("invalid_input.json", "II-001")["description"]
