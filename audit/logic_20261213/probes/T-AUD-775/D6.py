"""Probe D6 (T-AUD-775): RuleSet._solo_survivor_check counts rules per file, not per competition group."""

from __future__ import annotations

import logging
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "labs" / "comlab")]

logging.disable(logging.CRITICAL)

from registry.schema_v2 import RuleSet  # noqa: E402


def _rule(rid: str, group: str) -> dict:
    return {
        "rule_id": rid,
        "fault_family": "cam_timing",
        "description": "probe",
        "competition_group": group,
        "passes_cases": ["X"],
        "chemistry_evidence": [{"state": "VVT_FAILURE", "tier": "GATING"}],
    }


def main() -> int:
    data = {"fault_family": "cam_timing", "rules": [_rule("A-1", "group_a"), _rule("B-1", "group_b")]}
    try:
        RuleSet.model_validate(data)
    except ValueError:
        print("NOREPRO D6")
        return 1
    print("REPRO D6 two solo competition groups, no confidence_ceiling: accepted vs ValueError (schema_v2.py:298-301)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
