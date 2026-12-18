"""T-AUD-904 (T-AUD-776 D10/D11/D12): no registry rule carries a dead non-GATING chemistry row.

`_check_chemistry_evidence` matches each chemistry row by equality against the single
`obs.chemistry_state`, and `_score_rule_raw` returns `None` unless every GATING row
passes. Therefore any non-GATING chemistry row whose state is not one of the rule's
GATING chemistry states can never score.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

RULES_DIR = Path(__file__).resolve().parents[1] / "rules"


def _dead_chemistry_rows(rule: dict[str, Any]) -> list[tuple[str, str]]:
    """Return `(state, tier)` pairs for non-GATING chemistry rows unreachable under GATING."""
    chemistry_rows: list[dict[str, Any]] = rule.get("chemistry_evidence", [])
    gating_states = {
        str(row["state"])
        for row in chemistry_rows
        if row.get("tier") == "GATING"
    }
    if not gating_states:
        return []
    return [
        (str(row["state"]), str(row["tier"]))
        for row in chemistry_rows
        if row.get("tier") != "GATING" and str(row["state"]) not in gating_states
    ]


def test_no_rule_has_dead_non_gating_chemistry_row() -> None:
    """Every rule in `rules/*.json` with a GATING chemistry row must only carry
    non-GATING chemistry rows whose state is one of its GATING chemistry states."""
    rule_files = sorted(RULES_DIR.glob("*.json"))
    assert rule_files, f"No rule JSON files found in {RULES_DIR}"

    checked_rules = 0
    offenders: list[str] = []
    for path in rule_files:
        payload = json.loads(path.read_text(encoding="utf-8"))
        for rule in payload.get("rules", []):
            checked_rules += 1
            dead = _dead_chemistry_rows(rule)
            if dead:
                offenders.append(f"{path.name}:{rule['rule_id']} dead={dead}")

    assert checked_rules > 0, "No rules loaded from registry JSON files"
    assert not offenders, (
        "Rules with unreachable non-GATING chemistry rows: " + "; ".join(offenders)
    )


def test_dead_chemistry_row_detector_guard() -> None:
    """Guard: detector catches a dead row (MW-004 shape) and allows ungated/same-state rules."""
    dead_rule = {
        "rule_id": "MW-004-MUTANT",
        "chemistry_evidence": [
            {"state": "WORN_ENGINE", "tier": "GATING"},
            {"state": "INCOMPLETE_COMBUSTION", "tier": "DEFINITIVE"},
        ],
    }
    assert _dead_chemistry_rows(dead_rule) == [("INCOMPLETE_COMBUSTION", "DEFINITIVE")]

    ungated_rule = {
        "rule_id": "UNGATED",
        "chemistry_evidence": [
            {"state": "TIMING_RETARDED", "tier": "SUGGESTIVE"},
            {"state": "RICH_MIXTURE", "tier": "DEFINITIVE"},
        ],
    }
    assert _dead_chemistry_rows(ungated_rule) == []
