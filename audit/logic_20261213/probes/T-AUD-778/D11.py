"""Probe D11: the DTCRoutingTag docstring calls it a 19-value enum; it has 17 members (= DTCLab)."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
p = str(ROOT / "labs/comlab")
if p not in sys.path:
    sys.path.insert(0, p)

from comlab.schemas.vocabulary import DTCRoutingTag  # noqa: E402


def main() -> int:
    m = re.search(r"this (\d+)-value enum", DTCRoutingTag.__doc__ or "")
    actual = len(DTCRoutingTag)
    if m and int(m.group(1)) != actual:
        print(f"REPRO D11 docstring {m.group(1)}-value vs len(DTCRoutingTag)={actual}")
        return 0
    print(f"NOREPRO D11 docstring count matches {actual} or is gone")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
