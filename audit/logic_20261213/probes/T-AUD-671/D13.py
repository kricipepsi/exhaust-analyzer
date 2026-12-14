"""Probe D13: detect_compensated_rich result placed in sanitized payload is never consumed."""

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

from comlab.core import lab_pipeline_aggregator as lpa  # noqa: E402
from comlab.core.perception_contradiction import (  # noqa: E402
    CompensatedRichResult,
    detect_compensated_rich,
)
from wired.composition import diagnose  # noqa: E402


def main() -> int:
    # Confirm detector fires on stoich chemistry + railed negative trim + P0172
    cr_check = detect_compensated_rich(
        lambda_chem=1.00,
        total_trim_correction_delta=-22.0,
        obd_lambda=0.90,
        era_lambda_tolerance=0.05,
        rich_dtc_present=True,
    )
    if not cr_check.is_compensated_rich:
        print("NOREPRO D13 detector did not fire on reference compensated-rich inputs")
        return 1

    # Check live reader of sanitized["compensated_rich_result"] across router and shim
    router_src = (ROOT / "labs/comlab/comlab/core/fault_atlas_router.py").read_text(encoding="utf-8")
    shim_src = (ROOT / "labs/comlab/registry/integration_shim.py").read_text(encoding="utf-8")
    has_reader = (
        "compensated_rich_result" in router_src
        or "compensated_rich_result" in shim_src
    )

    trace = json.loads(
        (ROOT / "audit/logic_20261213/traces/era1_005.json").read_text(encoding="utf-8")
    )
    raw = copy.deepcopy(trace["stages"]["S1"]["output"]["raw_inputs"])
    raw["gas"] = {
        "hc": 120,
        "co": 0.4,
        "co2": 14.2,
        "o2": 0.4,
        "nox": 80,
        "engine_state": "STABILIZED_IDLE",
    }
    raw["obd"]["shrtft1"] = -10.0
    raw["obd"]["longft1"] = -12.0
    raw["dtc"]["raw_dtcs"] = {"$03": ["P0172"]}

    res_on = diagnose(raw)
    orig = lpa.detect_compensated_rich
    try:
        lpa.detect_compensated_rich = lambda *a, **kw: CompensatedRichResult(
            is_compensated_rich=False, confidence=0.0
        )
        res_off = diagnose(raw)
    finally:
        lpa.detect_compensated_rich = orig

    if not has_reader and res_on.diagnostic_verdict == res_off.diagnostic_verdict:
        print(
            f"REPRO D13 compensated_rich_result reader_present={has_reader} "
            f"verdict_identical={res_on.diagnostic_verdict.fault_code} "
            "vs consumed bypass gate in router/shim (or dead detector removed)"
        )
        return 0
    print(f"NOREPRO D13 reader_present={has_reader}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
