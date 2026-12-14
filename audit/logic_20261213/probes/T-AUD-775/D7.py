"""Probe D7 (T-AUD-775): Rule admits base_weight above confidence_ceiling ("Max confidence"); VL-003 ships so."""

from __future__ import annotations

import logging
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "labs" / "comlab")]

logging.disable(logging.CRITICAL)

from registry.integration_shim import RegistryV2Router  # noqa: E402
from registry.schema_v2 import Rule  # noqa: E402


def main() -> int:
    try:
        Rule.model_validate(
            {
                "rule_id": "P-1",
                "fault_family": "vacuum_leak",
                "description": "probe",
                "competition_group": "vacuum_leak",
                "passes_cases": ["X"],
                "base_weight": 0.85,
                "confidence_ceiling": 0.8,
            }
        )
    except ValueError:
        print("NOREPRO D7")
        return 1
    loaded = [
        (r.rule_id, r.base_weight, r.confidence_ceiling)
        for r in RegistryV2Router().rules
        if r.confidence_ceiling is not None and r.base_weight > r.confidence_ceiling
    ]
    print(f"REPRO D7 base_weight 0.85 > ceiling 0.8 accepted; loaded rules so: {loaded} vs ValueError")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
