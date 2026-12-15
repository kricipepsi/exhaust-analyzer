"""F-D1-5 recheck (T-AUD-665): intake_air_temp_c upper bound in code vs the cited OBDLab_KG_Wiki §3.1 row.

Run from the repo root: C:/4DApp/.venv/Scripts/python -I -B audit/recheck_20261213/probes_D1/F-D1-5.py
"""
import json
import sys
from pathlib import Path

from obdlab.core.pid_ingestion_validator import PIDIngestionValidator
from obdlab.schemas.payload import OBDLivePayload

ROOT = Path(__file__).resolve().parents[3]
sys.stdout.reconfigure(encoding="utf-8")
wiki = (ROOT / "labs/obdlab/wiki/OBDLab_KG_Wiki.md").read_text(encoding="utf-8")
row = next(x for x in wiki.splitlines() if x.startswith("| `intake_air_temp_c` |"))
wiki_max = float(row.split("|")[3].strip())
bounds = ROOT / "labs/obdlab/obdlab/config/physical_sensor_bounds.json"
json_max = json.loads(bounds.read_text(encoding="utf-8"))["bounds"]["intake_air_temp_c"]["max"]
le = [m.le for m in OBDLivePayload.model_fields["intake_air_temp_c"].metadata if hasattr(m, "le")]
PIDIngestionValidator(bounds).validate_and_convert({"engine_rpm": 800, "coolant_temp_c": 90, "intake_air_temp_c": 110.0})
print(f"wiki §3.1 row max {wiki_max}; bounds json max {json_max}; payload le {le}; IAT 110 accepted")
same = wiki_max == json_max == le[0]
print("NOT REPRODUCED: code bound equals the §3.1 row" if same else "REPRODUCES: code bound differs from §3.1")
