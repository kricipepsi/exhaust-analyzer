"""Probe D3: _frame_gas_valid counts an absent HC reading as 0 ppm in vsum and rejects the frame on it."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
p = str(ROOT / "labs/comlab")
if p not in sys.path:
    sys.path.insert(0, p)

from comlab.analytics.delta_engine import DeltaEngine  # noqa: E402


def main() -> int:
    # CO+CO2+O2 = 13.9 %: vsum lands in [14, 18] for any HC >= 1000 ppm, below 14 only for HC < 1000 ppm.
    valid, reason = DeltaEngine._frame_gas_valid(None, 0.5, 13.0, 0.4, 10)
    if not valid and reason.startswith("vsum"):
        print(
            f"REPRO D3 HC=None rejected as {reason!r} vs not gas-gated on the missing channel "
            "(delta_engine.py:361-362; CHARTER class 3 `or 0`)"
        )
        return 0
    print(f"NOREPRO D3 valid={valid} reason={reason!r}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
