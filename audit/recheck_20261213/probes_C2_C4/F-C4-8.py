"""F-C4-8: every OBD mirror channel the composition fills from raw input (not from OBDLab) is range-checked."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT / "labs/comlab"), str(ROOT / "apps/wired")]  # the apps/wired pytest pythonpath


import wired.composition as wc  # noqa: E402
from comlab.schemas.ingestion import OBDLiveDataPayload  # noqa: E402
from obdlab.schemas.payload import OBDLivePayload  # noqa: E402

consumer_only = sorted(set(OBDLiveDataPayload.model_fields) - set(OBDLivePayload.model_fields))
ann = {k: str(OBDLiveDataPayload.model_fields[k].annotation) for k in consumer_only}
unchecked = [k for k in consumer_only if k not in wc._OBD_RAW_RANGES]
print(f"consumer-only {len(consumer_only)}; in _OBD_RAW_RANGES {len(consumer_only) - len(unchecked)}; unchecked:",
      {k: ann[k] for k in unchecked})
print("report probe values:", [wc._out_of_range_input(o) is not None for o in
      ({"downstream_o2_v": 5.0}, {"downstream_o2_v": "nan"}, {"co2_idle_pct": -40.0})])
