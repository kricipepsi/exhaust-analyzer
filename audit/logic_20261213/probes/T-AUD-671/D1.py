"""Probe D1: abort_incomplete emits severity_level='OPTIMAL_HEALTH' on FATAL_INCOMPLETE (L2)."""

from __future__ import annotations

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
    raw_inputs = {
        "vin": "WVWZZZ1JZ3W000001",
        "gas": {"hc": 100},  # incomplete 5-gas triggers S3 abort_incomplete
    }
    res = diagnose(raw_inputs)
    mode = res.execution_meta.degradation_mode
    sev = res.performance_analytics.severity_level
    if mode == "FATAL_INCOMPLETE" and sev == "OPTIMAL_HEALTH":
        print(
            f"REPRO D1 degradation_mode={mode!r}, severity_level={sev!r} "
            "vs non-OPTIMAL_HEALTH severity on aborted session"
        )
        return 0
    print(f"NOREPRO D1 degradation_mode={mode!r}, severity_level={sev!r}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
