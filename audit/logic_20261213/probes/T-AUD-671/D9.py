"""Probe D9: _P030X_RE misses 10- to 12-cylinder misfire codes P0310-P0312 in catalyst-damage override."""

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
        (ROOT / "audit/logic_20261213/traces/era1_002.json").read_text(encoding="utf-8")
    )
    raw_p0310 = copy.deepcopy(trace["stages"]["S1"]["output"]["raw_inputs"])
    raw_p0310["dtc"]["mil_flashing"] = True
    raw_p0310["dtc"]["raw_dtcs"] = {"$03": ["P0310"]}

    raw_p0301 = copy.deepcopy(raw_p0310)
    raw_p0301["dtc"]["raw_dtcs"] = {"$03": ["P0301"]}

    sev_p0310 = diagnose(raw_p0310).performance_analytics.severity_level
    sev_p0301 = diagnose(raw_p0301).performance_analytics.severity_level
    if sev_p0301 == "CRITICAL_IMMEDIATE_STOP" and sev_p0310 != "CRITICAL_IMMEDIATE_STOP":
        print(
            f"REPRO D9 P0310+mil_flashing severity={sev_p0310!r} "
            f"vs {sev_p0301!r} (same as P0301)"
        )
        return 0
    print(f"NOREPRO D9 P0310={sev_p0310!r} P0301={sev_p0301!r}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
