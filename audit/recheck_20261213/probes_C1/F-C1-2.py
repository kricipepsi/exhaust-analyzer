"""T-AUD-661 F-C1-2: chemical states with no REG-V2 rule today, and where each lands (sink or not)."""
import logging
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
for _p in (ROOT / "labs/comlab", ROOT / "audit/scratch/C1"):
    sys.path.insert(0, str(_p))
logging.disable(logging.CRITICAL)

import json  # noqa: E402

from c1_builders import request, run  # noqa: E402
from comlab.schemas.vocabulary import ChemicalSignature  # noqa: E402

refs = set()
for f in sorted((ROOT / "labs/comlab/registry/rules").glob("*.json")):
    for r in json.loads(f.read_text(encoding="utf-8"))["rules"]:
        refs.update(e["state"] for e in r.get("chemistry_evidence", []))
unrouted = sorted(c.value for c in ChemicalSignature if c.value not in refs)
print("states:", len(list(ChemicalSignature)), "unrouted:", len(unrouted), unrouted)
for chem in unrouted:
    for kw in ({}, {"include_obd": False, "include_dtc": False}):
        v = run(request(chem=chem, **kw)).diagnostic_verdict
        print(chem, "no-obd/dtc" if kw else "full", "->", v.fault_code, v.fault_family, v.is_fault_detected,
              round(v.confidence_score, 3), v.abstain_reason, "SINK" if v.fault_code in {"LC-002", "MF-005"} else "")
