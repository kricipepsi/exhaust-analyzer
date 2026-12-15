"""Probe D5: OBDLiveDataPayload coerces a bool into the whole-number C9 counters (True -> 1)."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
p = str(ROOT / "labs/comlab")
if p not in sys.path:
    sys.path.insert(0, p)

from pydantic import ValidationError  # noqa: E402

from comlab.schemas.ingestion import OBDLiveDataPayload  # noqa: E402

COUNTERS = ("stored_dtc_count", "pending_dtc_count", "permanent_dtc_count", "warmup_cycles_since_clear",
            "miles_since_clear")


def main() -> int:
    accepted = {}
    for key in COUNTERS:
        try:
            payload = OBDLiveDataPayload.model_validate({
                "engine_warmed": True, "total_trim_correction_delta": 0.0, "rpm_state_bucket": "STABILIZED_IDLE",
                "trim_analytics_gate": "VALID", key: True,
            })
        except ValidationError:
            continue
        accepted[key] = getattr(payload, key)
    if accepted:
        print(
            f"REPRO D5 {accepted} from True vs ValidationError "
            "(composition.py::_parse_bounded_number rejects a bool as 'not a number'; CHARTER B1 whole-number counts)"
        )
        return 0
    print("NOREPRO D5 every counter rejects True")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
