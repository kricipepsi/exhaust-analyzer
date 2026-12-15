"""Probe D8: the GasLabPayload docstring counts ChemicalSignature as 34 values; the enum has 35."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
p = str(ROOT / "labs/comlab")
if p not in sys.path:
    sys.path.insert(0, p)

from comlab.schemas.ingestion import GasLabPayload  # noqa: E402
from comlab.schemas.vocabulary import ChemicalSignature  # noqa: E402


def main() -> int:
    m = re.search(r"(\d+)-value canonical fault label", GasLabPayload.__doc__ or "")
    actual = len(ChemicalSignature)
    if m and int(m.group(1)) != actual:
        print(f"REPRO D8 docstring {m.group(1)}-value vs len(ChemicalSignature)={actual}")
        return 0
    print(f"NOREPRO D8 docstring count matches {actual} or is gone")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
