"""T-AUD-661 F-C1-16: is the v1 path (USE_V2_REGISTRY=0) still selectable; does the only path accept no DTC output."""
import logging
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
for _p in (ROOT / "labs/comlab", ROOT / "audit/scratch/C1"):
    sys.path.insert(0, str(_p))
logging.disable(logging.CRITICAL)

import inspect  # noqa: E402

from c1_builders import request, run  # noqa: E402
from comlab.core import fault_atlas_router, lab_pipeline_aggregator  # noqa: E402

for mod in (fault_atlas_router, lab_pipeline_aggregator):
    src = inspect.getsource(mod)
    print(mod.__name__, "use_v2_registry:", "use_v2_registry" in src, "USE_V2_REGISTRY:", "USE_V2_REGISTRY" in src,
          "execute_triage_loop:", "execute_triage_loop" in src)
v = run(request(include_dtc=False)).diagnostic_verdict
print("no DTC output ->", v.fault_code, v.fault_family, v.abstain_reason)
