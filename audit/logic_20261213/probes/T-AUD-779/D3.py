"""Probe D3 (T-AUD-779): the OBDLivePayload module docstring says the COMLab mirror has no shrtft2/longft2."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]

from comlab.schemas.ingestion import OBDLiveDataPayload  # noqa: E402
import obdlab.schemas.payload as payload  # noqa: E402

CLAIM = "calculated_engine_load_pct, engine_rpm, longft2, maf_status, map_status or shrtft2"


def main() -> int:
    doc = " ".join((payload.__doc__ or "").split())
    present = [f for f in ("shrtft2", "longft2") if f in OBDLiveDataPayload.model_fields]
    if CLAIM in doc and present:
        print(
            f"REPRO D3 docstring says the mirror has no field named {CLAIM!r}, but the mirror has {present} "
            "vs a docstring that matches comlab ingestion.py:355-360 (T-AUD-569)"
        )
        return 0
    print(f"NOREPRO D3 claim_in_doc={CLAIM in doc} present={present}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
