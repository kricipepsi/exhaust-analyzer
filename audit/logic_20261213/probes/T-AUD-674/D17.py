"""Probe D17 (T-AUD-674): state_bucketing logs bucket_load_out_of_band when load is absent."""
from __future__ import annotations

import logging
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
_p = str(ROOT / "labs/obdlab")
if _p not in sys.path:
    sys.path.insert(0, _p)

from obdlab.core.state_bucketing import compute_bucket  # noqa: E402
from obdlab.schemas.vocabulary import RpmStateBucket  # noqa: E402


class _ListHandler(logging.Handler):
    def __init__(self) -> None:
        super().__init__()
        self.messages: list[str] = []

    def emit(self, record: logging.LogRecord) -> None:
        self.messages.append(record.getMessage())


def main() -> int:
    logger = logging.getLogger("obdlab.core.state_bucketing")
    handler = _ListHandler()
    old_level = logger.level
    logger.setLevel(logging.INFO)
    logger.addHandler(handler)
    try:
        bucket = compute_bucket({"engine_rpm": 800, "coolant_temp_c": 90.0}, None)
    finally:
        logger.removeHandler(handler)
        logger.setLevel(old_level)

    misleading = any("bucket_load_out_of_band" in msg for msg in handler.messages)
    if bucket == RpmStateBucket.STABILIZED_IDLE and misleading:
        print(
            f"REPRO D17 absent_load->bucket={bucket.value},log={handler.messages!r} "
            "vs no bucket_load_out_of_band log when load is absent"
        )
        return 0
    print("NOREPRO D17")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
