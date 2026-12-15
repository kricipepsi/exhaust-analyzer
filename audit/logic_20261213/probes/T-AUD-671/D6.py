"""Probe D6: cold-engine frozen normalized_obd_lambda=None falls back to gas.lambda_measured."""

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
    raw_with_lm = copy.deepcopy(trace["stages"]["S1"]["output"]["raw_inputs"])
    raw_with_lm["dtc"] = None
    raw_with_lm["obd"]["coolant_temp_c"] = 40.0  # < 75 C -> OBDLab freezes normalized_obd_lambda=None
    raw_with_lm["gas"] = {
        "hc": 120,
        "co": 0.4,
        "co2": 13.8,
        "o2": 1.0,
        "nox": 100,
        "lambda_measured": 1.25,
        "engine_state": "STABILIZED_IDLE",
    }
    raw_no_lm = copy.deepcopy(raw_with_lm)
    raw_no_lm["gas"].pop("lambda_measured")

    res_lm = diagnose(raw_with_lm)
    res_no = diagnose(raw_no_lm)
    bias = res_lm.performance_analytics.o2_sensor_bias_verdict
    if bias is not None and res_lm.diagnostic_verdict.fault_code != res_no.diagnostic_verdict.fault_code:
        print(
            f"REPRO D6 cold_obd+lambda_measured bias={bias!r} "
            f"verdict={res_lm.diagnostic_verdict.fault_code}({res_lm.diagnostic_verdict.confidence_score:.2f}) "
            f"vs bias=None verdict={res_no.diagnostic_verdict.fault_code}({res_no.diagnostic_verdict.confidence_score:.3f})"
        )
        return 0
    print(
        f"NOREPRO D6 bias={bias!r} "
        f"verdict_lm={res_lm.diagnostic_verdict.fault_code} "
        f"verdict_no={res_no.diagnostic_verdict.fault_code}"
    )
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
