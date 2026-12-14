"""Probe D10: the RpmStateBucket alias comment says EngineStateBucket has 4 members; it has 5."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
p = str(ROOT / "labs/comlab")
if p not in sys.path:
    sys.path.insert(0, p)

from comlab.schemas.vocabulary import EngineStateBucket  # noqa: E402


def main() -> int:
    text = (ROOT / "labs/comlab/comlab/schemas/vocabulary.py").read_text(encoding="utf-8")
    m = re.search(r"identical values \(same (\d+) members\)", text)
    actual = len(EngineStateBucket)
    if m and int(m.group(1)) != actual:
        print(f"REPRO D10 alias comment 'same {m.group(1)} members' vs len(EngineStateBucket)={actual}")
        return 0
    print(f"NOREPRO D10 comment matches {actual} or is gone")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
