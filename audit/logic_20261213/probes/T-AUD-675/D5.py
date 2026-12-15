"""Probe D5: a NaN Mode $06 margin classifies as PASSED."""

from __future__ import annotations

import logging
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
for rel in ("labs/dtclab", "labs/comlab", "apps/wired", "apps/ui"):
    p = str(ROOT / rel)
    if p not in sys.path:
        sys.path.insert(0, p)

logging.disable(logging.CRITICAL)

from dtclab.core.data_fusion_sanitizer import _MODE06_DICTIONARY_PATH  # noqa: E402
from dtclab.core.mode06_evaluator import evaluate_monitor  # noqa: E402


def main() -> int:
    r = evaluate_monitor("MID_01_TID_01", float("nan"), _MODE06_DICTIONARY_PATH)
    if r.state.value == "PASSED":
        print("REPRO D5 margin_pct=nan -> state=PASSED vs a rejected or non-PASSED state "
              "(classify_margin docstring: margin is 0-100 within limit or negative past limit)")
        return 0
    print(f"NOREPRO D5 state={r.state.value}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
