"""Probe D12: the OBDLiveDataPayload docstring says raw STFT/LTFT are replaced; the model mirrors them."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
p = str(ROOT / "labs/comlab")
if p not in sys.path:
    sys.path.insert(0, p)

from comlab.schemas.ingestion import OBDLiveDataPayload  # noqa: E402

RAW = ("shrtft1", "longft1", "shrtft2", "longft2")


def main() -> int:
    doc = " ".join((OBDLiveDataPayload.__doc__ or "").split())
    mirrored = [name for name in RAW if name in OBDLiveDataPayload.model_fields]
    if "Raw STFT/LTFT are replaced" in doc and mirrored:
        print(f"REPRO D12 docstring 'Raw STFT/LTFT are replaced' vs mirrored raw trims {mirrored}")
        return 0
    print("NOREPRO D12 docstring and fields agree")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
