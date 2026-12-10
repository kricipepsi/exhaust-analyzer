"""T-AUD-61 (fix plan G1a): narrowband O2 voltage gates follow the OBDLab wiki zones. The stoich band is 0.41-0.59 V
(OW0140), so a biased-high reading is > 0.6 V (OW0156) and a biased-low one < 0.4 V (OW0154); a pegged-rich sensor
reads > 0.90 V (OW0079), above the 0.8-0.9 V rich peaks of a healthy switching sensor. Sources: T-AUD-60 (no page
states a trip threshold; the values are design choices inside the sourced 0.1-0.9 V swing and 0.45 V pivot).
Tags: NEW fails on the base.
"""

from __future__ import annotations

import pytest


def _rows(rule_id: str):
    from registry.integration_shim import RegistryV2Router

    rule = next(r for r in RegistryV2Router().rules if r.rule_id == rule_id)
    return [(e.operator, e.value, e.tier.value) for e in rule.obd_evidence if e.pid == "o2_voltage"]


@pytest.mark.parametrize(
    ("rule_id", "row"),
    [("SF-003", ("gt", 0.9, "GATING"))],
)
def test_o2_voltage_gate_follows_the_wiki_zone(rule_id, row):
    """NEW: SF-003 stuck rich > 0.90 V (T-AUD-348). SF-001 > 0.6 V and SF-002 < 0.4 V were dropped in T-AUD-336."""
    assert row in _rows(rule_id)


@pytest.mark.parametrize("rule_id", ["SF-001", "SF-002"])
def test_biased_rules_have_no_single_reading_gate(rule_id):
    """T-AUD-336 (operator ruling on the T-AUD-335 DISPUTE): a biased sensor still switches, so one o2_voltage sample
    is no bias evidence; SF-001/SF-002 rest on the lambda perception delta."""
    assert _rows(rule_id) == []


def test_stuck_rich_texts_say_090():
    """NEW: the SF-003 description states the same 0.90 V as the gate (KG text retired in T-AUD-173)."""
    import json
    from pathlib import Path

    root = Path(__file__).resolve().parents[3] / "labs/comlab"
    text = (root / "registry/rules/sensor_fault.json").read_text(encoding="utf-8")
    assert "> 0.7 V" not in text and "> 0.80 V" not in text and "> 0.85 V" not in text
    sf3 = next(r for r in json.loads(text)["rules"] if r["rule_id"] == "SF-003")
    assert "> 0.90 V" in sf3["description"]
