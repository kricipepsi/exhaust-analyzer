"""T-AUD-95 (fix plan G14 ROUND batch): aligned values (P001 P013 P039 P043 P052 P059 P068 P075).

P060/P061 (NF O2 <= 0.5) stay: the corpus healthy case_028 reads O2 0.4 (inside the ±0.20 noise floor, CW0458).
"""

import json
import pathlib

LAB = pathlib.Path(__file__).resolve().parent.parent
KG = LAB / "comlab" / "config" / "kg"
RULES = LAB / "registry" / "rules"


def _rule(name: str, rule_id: str) -> dict:
    return next(r for r in json.loads((RULES / name).read_text(encoding="utf-8"))["rules"] if r["rule_id"] == rule_id)


def test_kg_texts_aligned() -> None:
    kg = "".join((KG / f).read_text(encoding="utf-8") for f in ("cam_timing.json", "lean_condition.json", "mechanical_wear.json", "non_starter.json"))
    assert "17-22 inHg" not in kg and "17\u201322 inHg" not in kg
    assert "below 10.0 V starves" not in kg and "lambda > 1.02)" not in kg
    assert "below 10.0 V starves" not in (LAB / "comlab" / "config" / "global_fault_registry.json").read_text(encoding="utf-8")


def test_rules_aligned() -> None:
    nf2 = _rule("no_fault.json", "NF-002")
    co2 = [e for k, v in nf2.items() if k.endswith("_evidence") for e in v if e.get("pid") == "co2"]
    assert [e["value"] for e in co2] == [14.5]
    assert "lambda > 1.05" in _rule("lean_condition.json", "LC-001")["description"]
    assert "~16% theoretical" not in _rule("invalid_input.json", "II-001")["description"]
