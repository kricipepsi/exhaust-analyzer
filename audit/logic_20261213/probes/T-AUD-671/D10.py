"""Probe D10: apply_catalyst_damage_override ignores request.has_catalyst=False (de-cat vehicle)."""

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
    raw["overrides"] = {"de_cat": True}
    raw["dtc"]["mil_flashing"] = True
    raw["dtc"]["raw_dtcs"] = {"$03": ["P0301"]}

    sev = diagnose(raw).performance_analytics.severity_level
    if sev == "CRITICAL_IMMEDIATE_STOP":
        print(
            f"REPRO D10 de_cat=True+mil_flashing+P0301 severity={sev!r} "
            "vs non-override severity when has_catalyst=False"
        )
        return 0
    print(f"NOREPRO D10 de_cat=True severity={sev!r}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
