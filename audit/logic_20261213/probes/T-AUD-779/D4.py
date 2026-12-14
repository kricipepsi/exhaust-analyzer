"""Probe D4 (T-AUD-779): DtcLabDnaView.make/model have no DTCLab reader, and model is always ''."""

from __future__ import annotations

import logging
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "apps" / "wired")]

logging.disable(logging.CRITICAL)

from wired.composition import _build_dtc_dna_view, decode_vin  # noqa: E402

READ = re.compile(r"\.(make|model)\b(?!_)")


def readers() -> list[str]:
    hits = []
    for p in sorted((ROOT / "labs" / "dtclab" / "dtclab").rglob("*.py")):
        if "schemas" in p.parts or "tests" in p.parts or p.name.startswith("test_"):
            continue
        for n, line in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            if READ.search(line):
                hits.append(f"{p.relative_to(ROOT).as_posix()}:{n}")
    return hits


def main() -> int:
    vin_dna = decode_vin("1C3ANE9L34X009518").to_json_payload()
    view = _build_dtc_dna_view(vin_dna)
    hits = readers()
    if view is not None and view.model == "" and "model" not in vin_dna and not hits:
        print(
            f"REPRO D4 DtcLabDnaView(make={view.make!r}, model={view.model!r}); VinDNA has no 'model' key; "
            "0 readers of .make/.model in labs/dtclab/dtclab vs each DNA-view field read by DTCLab "
            "(dtclab/schemas/dna_view.py docstring: 'Slim VehicleDNA projection consumed by DTCLab')"
        )
        return 0
    print(f"NOREPRO D4 view={view!r} readers={hits}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
