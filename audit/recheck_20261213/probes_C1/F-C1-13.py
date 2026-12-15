"""T-AUD-661 F-C1-13: an INVALID gas sample on the production path (fatal gates off)."""
import logging
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
for _p in (ROOT / "labs/comlab", ROOT / "audit/scratch/C1"):
    sys.path.insert(0, str(_p))
logging.disable(logging.CRITICAL)

from c1_builders import request, run  # noqa: E402

out = run(request(chem="NORMAL_OPERATION", gas_kw={"sample_validity": "INVALID"}))
v, m = out.diagnostic_verdict, out.execution_meta
print("INVALID ->", v.fault_code, v.fault_family, "is_fault:", v.is_fault_detected, "abstain:", v.abstain_reason,
      "rating:", m.processing_confidence_rating, "reasons:", [str(r) for r in m.lab_routing_directive.reasons])
