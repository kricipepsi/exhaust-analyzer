"""Probe D4: NF-001 skips margin abstention and differential_siblings when competing fault scores 1.0."""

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
        (ROOT / "audit/logic_20261213/traces/era3_014.json").read_text(encoding="utf-8")
    )
    raw = copy.deepcopy(trace["stages"]["S1"]["output"]["raw_inputs"])
    raw["triage"]["csv_primary_symptom"] = "poor_acceleration"
    raw["dtc"]["raw_dtcs"] = {"$03": ["P0011"]}

    res = diagnose(raw)
    v = res.diagnostic_verdict
    if (
        v.fault_code == "NF-001"
        and v.is_fault_detected is False
        and v.abstained is False
        and len(v.differential_siblings) == 0
    ):
        print(
            f"REPRO D4 fault_code={v.fault_code}({v.confidence_score:.2f}), "
            f"abstained={v.abstained}, siblings={len(v.differential_siblings)}, "
            f"rating={res.execution_meta.processing_confidence_rating} "
            "vs margin abstention and surfaced cam_timing siblings (CT-007/CT-002 at 1.0)"
        )
        return 0
    print(
        f"NOREPRO D4 fault_code={v.fault_code}({v.confidence_score:.2f}), "
        f"abstained={v.abstained}, siblings={len(v.differential_siblings)}"
    )
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
