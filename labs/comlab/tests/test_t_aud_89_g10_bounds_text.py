"""T-AUD-89 (fix plan G10, sourcing T-AUD-88): the wiki states the bounds the code enforces (P002 P014 P051 P085)."""

import json
import pathlib

REPO = pathlib.Path(__file__).resolve().parents[3]


def _read(rel: str) -> str:
    return (REPO / rel).read_text(encoding="utf-8")


def test_wiki_bounds_match_code() -> None:
    assert "| `ve_pct` / `ve_validity` | float % / Enum | 0–200" in _read("labs/comlab/wiki/02_lab_input_contract.md")
    assert "| `intake_air_temp_c` | −40 | 140 | °C |" in _read("labs/obdlab/wiki/OBDLab_KG_Wiki.md")
    five = _read("labs/gaslab/wiki/03_five_gases_reference.md")
    assert "~15.5 %" not in five and "about 14.7 %" in five and "about 16 %" in five
    assert "The only value where `sample_validity = INVALID`" not in _read("labs/gaslab/wiki/05_fault_atlas_part_a.md")


def test_ef005_text_names_the_gate_band() -> None:
    rules = json.loads(_read("labs/comlab/registry/rules/ecu_fault.json"))["rules"]
    text = next(r["description"] for r in rules if r["rule_id"] == "EF-005")
    assert "outside [14,18]" in text and "[14,16]" not in text
