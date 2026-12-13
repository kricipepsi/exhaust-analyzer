"""T-AUD-661 F-C1-8: open-loop trims on stoich gas; which Phase-5 gate flags remain and whether production sets them."""
import logging
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
for _p in (ROOT / "labs/comlab", ROOT / "audit/scratch/C1"):
    sys.path.insert(0, str(_p))
logging.disable(logging.CRITICAL)

import inspect  # noqa: E402

from c1_builders import ff, request, run  # noqa: E402
from comlab.core.fault_atlas_router import FaultAtlasRouter  # noqa: E402
from comlab.core.lab_pipeline_aggregator import LabPipelineAggregator  # noqa: E402

for st in ("CL", "OL_FAULT"):
    req = request(chem="NORMAL_OPERATION", obd_kw={"total_trim_correction_delta": 30.0},
                  dtc_kw={"freeze": ff(long_term_ft1=20.0, short_term_ft1=10.0, fuel_system_status=st)})
    v = run(req).diagnostic_verdict
    print(st, "->", v.fault_code, v.fault_family, round(v.confidence_score, 3))
flags = [p for p in inspect.signature(FaultAtlasRouter.__init__).parameters if p.startswith("enable_")]
agg = LabPipelineAggregator()
print("router enable_* params:", flags)
print("production aggregator router flags:", {f: getattr(agg._router, "_" + f) for f in flags})
