"""Probe D9: the FreezeFrameRecord docstring counts 6 derived symptom flags; the model has 7 ff_* fields."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
p = str(ROOT / "labs/comlab")
if p not in sys.path:
    sys.path.insert(0, p)

from comlab.schemas.ingestion import FreezeFrameRecord  # noqa: E402


def main() -> int:
    m = re.search(r"(\d+) derived symptom flags", FreezeFrameRecord.__doc__ or "")
    actual = sum(1 for name in FreezeFrameRecord.model_fields if name.startswith("ff_"))
    if m and int(m.group(1)) != actual:
        print(f"REPRO D9 docstring {m.group(1)} derived flags vs {actual} ff_* fields (CHARTER B6: 7)")
        return 0
    print(f"NOREPRO D9 docstring count matches {actual} or is gone")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
