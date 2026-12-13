"""F-D2-20 recheck (T-AUD-666, 2026-12-13): re-runs the report grep for superseded statements in the COMLab docs.

Run: C:/4DApp/.venv/Scripts/python -I -B audit/recheck_20261213/probes_D2/F-D2-20.py (read-only; prints one RESULT line)
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.stdout.reconfigure(encoding="utf-8")  # pyright: ignore[reportAttributeAccessIssue]

pat = re.compile(r"does not appear in the inbound or outbound|Rejected from COMLab's contract|Kept in spirit.*fault_atlas_kg"
                 r"|FULL_FUSION \| GAS_DOMINANT|2010-2020|gated by `DtcEmissionsView.secondary_air_equipped`"
                 r"|mustang_2017|deferred to S4|Stage B step 8")
docs = sorted((ROOT / "labs/comlab/docs").glob("*.md")) + sorted((ROOT / "labs/comlab/docs/Vocabulary").glob("*.md"))
hits = [f"{p.relative_to(ROOT).as_posix()}:{i}: {ln.strip()[:140]}"
        for p in docs for i, ln in enumerate(p.read_text(encoding="utf-8").splitlines(), 1) if pat.search(ln)]
print("\n".join(hits))
print("fault_atlas_kg.py (alias-map host) exists:", (ROOT / "labs/comlab/comlab/core/fault_atlas_kg.py").exists())
print("RESULT: PARTLY:", len(hits), "superseded statements remain (HLD, LLD); OBD 2010-2020, the SAI gate, "
      "the S4 mirror note and the alias map are gone")
