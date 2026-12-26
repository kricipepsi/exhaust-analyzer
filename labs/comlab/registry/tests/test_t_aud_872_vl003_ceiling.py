"""T-AUD-872 (T-AUD-776 D8): every vacuum_leak confidence_ceiling is at or above its base_weight."""

from __future__ import annotations

import json
import pathlib

from registry.schema_v2 import RuleSet

VACUUM_LEAK_FILE = pathlib.Path(__file__).resolve().parent.parent / "rules" / "vacuum_leak.json"


def test_every_vacuum_leak_rule_ceiling_at_least_base_weight() -> None:
    """Every rule in vacuum_leak.json has confidence_ceiling >= base_weight."""
    ruleset = RuleSet.model_validate(json.loads(VACUUM_LEAK_FILE.read_text(encoding="utf-8")))
    for rule in ruleset.rules:
        assert rule.confidence_ceiling is not None, f"{rule.rule_id}: missing confidence_ceiling"
        assert rule.confidence_ceiling >= rule.base_weight, (
            f"{rule.rule_id}: confidence_ceiling {rule.confidence_ceiling} < base_weight {rule.base_weight}"
        )
