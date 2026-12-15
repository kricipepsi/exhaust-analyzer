"""Probe D7: OBDLiveDataPayload.freeze_frame_pids has no reader in COMLab or the registry, though its fields name consumers."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
p = str(ROOT / "labs/comlab")
if p not in sys.path:
    sys.path.insert(0, p)

from comlab.schemas.ingestion import OBDLiveDataPayload  # noqa: E402

READ = re.compile(r"\.freeze_frame_pids\b|[\"']freeze_frame_pids[\"']")


def main() -> int:
    if "freeze_frame_pids" not in OBDLiveDataPayload.model_fields:
        print("NOREPRO D7 field removed")
        return 1
    readers = []
    for path in sorted((ROOT / "labs/comlab").rglob("*.py")):
        rel = path.relative_to(ROOT).as_posix()
        if "/tests/" in rel or "/schemas/" in rel:
            continue
        for n, line in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            if READ.search(line):
                readers.append(f"{rel}:{n}")
    if not readers:
        print(
            "REPRO D7 readers of obd_live_data.freeze_frame_pids in labs/comlab=0 vs >=1 "
            "(ingestion.py:220,223 name SF-001/002/003/007/009 and SF-006; the shim reads ff.o2_voltage_b1s1 "
            "and obd.downstream_o2_v, integration_shim.py:361,364)"
        )
        return 0
    print(f"NOREPRO D7 readers={readers}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
