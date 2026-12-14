"""Probe D14 (T-AUD-672): _translate_to_output emits HIGH_ASSURANCE with confidence_score=0.0 on no-fire."""

from __future__ import annotations

import logging
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "labs" / "comlab")]

logging.disable(logging.CRITICAL)

from registry.integration_shim import route_case  # noqa: E402


def main() -> int:
    out = route_case({})
    score = out["diagnostic_verdict"]["confidence_score"]
    rating = out["execution_meta"]["processing_confidence_rating"]
    if score == 0.0 and rating == "HIGH_ASSURANCE":
        print(f"REPRO D14 confidence_score={score} processing_confidence_rating={rating} vs LOW_CERTAINTY/DEGRADED_ASSURANCE")
        return 0
    print("NOREPRO D14")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
