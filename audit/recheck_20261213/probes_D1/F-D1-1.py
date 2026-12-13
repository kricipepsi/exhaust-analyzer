"""F-D1-1 recheck (T-AUD-665): VE sensor-skew trigger in code vs OBDLab_KG_Wiki §6.4 / §10.3 (85 %).

Run from the repo root: C:/4DApp/.venv/Scripts/python -I -B audit/recheck_20261213/probes_D1/F-D1-1.py
"""
import re
import sys
from pathlib import Path

from obdlab.core.ve_engine import VEEngine
from obdlab.schemas.vocabulary import VEValidity

ROOT = Path(__file__).resolve().parents[3]
sys.stdout.reconfigure(encoding="utf-8")
wiki = (ROOT / "labs/obdlab/wiki/OBDLab_KG_Wiki.md").read_text(encoding="utf-8")
wiki_vals = sorted(set(re.findall(r"VE > (\d+)% at idle on NA engine|`> (\d+)%` on NA engine", wiki)))
pids = {"rpm_state_bucket": "STABILIZED_IDLE", "induction_type": "NATURALLY_ASPIRATED", "manifold_vacuum_kpa": 35.0}
got = {ve: VEEngine()._classify_validity(ve, pids).value for ve in (86.0, 88.0, 90.0)}
ok = all(v == VEValidity.FAULT_VE_SENSOR_SKEW.value for v in got.values())
print(f"wiki skew thresholds {wiki_vals}; code at VE 86/88/90 -> {got}")
print("NOT REPRODUCED: code triggers skew above 85 %" if ok else "REPRODUCES: code does not trigger skew in (85, 90]")
