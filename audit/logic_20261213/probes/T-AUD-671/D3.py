"""Probe D3: symptom prior boosts runner-up strictly above winner without re-choosing verdict."""

from __future__ import annotations

import copy
import json
import logging
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
for rel in ("labs/comlab", "apps/wired", "apps/ui"):
    p = str(ROOT / rel)
    if p not in sys.path:
        sys.path.insert(0, p)

logging.disable(logging.CRITICAL)

from wired.composition import diagnose  # noqa: E402


def main() -> int:
    trace = json.loads(
        (ROOT / "audit/logic_20261213/traces/era1_005.json").read_text(encoding="utf-8")
    )
    raw = copy.deepcopy(trace["stages"]["S1"]["output"]["raw_inputs"])
    raw["dtc"] = None
    raw["gas"]["hc"] = 180
    raw["gas"]["o2"] = 1.8
    raw["triage"]["csv_primary_symptom"] = "running_rough"

    res = diagnose(raw)
    verdict = res.diagnostic_verdict
    top_sib = verdict.differential_siblings[0] if verdict.differential_siblings else None
    if (
        top_sib is not None
        and top_sib.confidence_score is not None
        and top_sib.confidence_score > verdict.confidence_score
    ):
        print(
            f"REPRO D3 verdict={verdict.fault_code}({verdict.confidence_score:.3f}) "
            f"outscored by sibling={top_sib.fault_id}({top_sib.confidence_score:.3f}) "
            "vs boosted runner-up promoted to verdict"
        )
        return 0
    print(
        f"NOREPRO D3 verdict={verdict.fault_code}({verdict.confidence_score:.3f}) "
        f"top_sib={top_sib}"
    )
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
