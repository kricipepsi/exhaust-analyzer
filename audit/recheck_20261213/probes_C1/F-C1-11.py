"""T-AUD-661 F-C1-11: degradation_mode for suppressed/absent OBD and for a session with no second frame."""
import logging
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
for _p in (ROOT / "labs/comlab", ROOT / "audit/scratch/C1"):
    sys.path.insert(0, str(_p))
logging.disable(logging.CRITICAL)

from c1_builders import request, run  # noqa: E402

cranking = {"environmental_conditions": {"engine_state": "cranking", "occurs_during": "always"}}
print("cranking ->", run(request(symptom=cranking)).execution_meta.degradation_mode)
print("LEGACY no OBD ->", run(request(horizon="HORIZON_LEGACY", include_obd=False)).execution_meta.degradation_mode)
req = request()
print("second_operating_point:", getattr(req, "second_operating_point", "ABSENT-FIELD"),
      "-> mode:", run(req).execution_meta.degradation_mode)
