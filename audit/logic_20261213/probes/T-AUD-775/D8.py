"""Probe D8 (T-AUD-775): schema_v2 DTCRoutingTag claims to mirror DTCLab (19 values); DTCLab has 17."""

from __future__ import annotations

import logging
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "labs" / "comlab"), str(ROOT / "labs" / "dtclab")]

logging.disable(logging.CRITICAL)

from dtclab.schemas.vocabulary import DTCRoutingTag as DtcLabTag  # noqa: E402
from registry.schema_v2 import DTCRoutingTag as RegistryTag  # noqa: E402


def main() -> int:
    extra = sorted({t.value for t in RegistryTag} - {t.value for t in DtcLabTag})
    missing = sorted({t.value for t in DtcLabTag} - {t.value for t in RegistryTag})
    if extra or missing:
        print(f"REPRO D8 registry={len(RegistryTag)} dtclab={len(DtcLabTag)} extra={extra} missing={missing} vs equal sets")
        return 0
    print("NOREPRO D8")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
