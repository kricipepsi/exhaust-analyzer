"""F-D1-4 recheck (T-AUD-665): STUCK_LEAN / STUCK_RICH code thresholds vs the cited OBDLab_KG_Wiki §6.7.

Run from the repo root: C:/4DApp/.venv/Scripts/python -I -B audit/recheck_20261213/probes_D1/F-D1-4.py
"""
import re
import sys
from pathlib import Path

from obdlab.core import o2_normalizer as o2

ROOT = Path(__file__).resolve().parents[3]
sys.stdout.reconfigure(encoding="utf-8")
wiki = (ROOT / "labs/obdlab/wiki/OBDLab_KG_Wiki.md").read_text(encoding="utf-8")
sec = wiki.split("### 6.7 ", 1)[1].split("\n### ", 1)[0]
lean = float(re.search(r"STUCK_LEAN.*pinned < ([\d.]+) V", sec)[1])
rich = float(re.search(r"STUCK_RICH.*pinned > ([\d.]+) V", sec)[1])
fm = {v: o2.O2Normalizer().normalize({"pid_oxygen_sensor_volts": v}, None)[2].value for v in (0.09, 0.15, 0.88, 0.91)}
print(f"wiki §6.7 STUCK_LEAN < {lean} V, STUCK_RICH > {rich} V; code _ZONE_MIN/MAX = "
      f"{o2._ZONE_MIN_VOLTAGE}/{o2._ZONE_MAX_VOLTAGE}; failure mode {fm}")
same = (lean, rich) == (o2._ZONE_MIN_VOLTAGE, o2._ZONE_MAX_VOLTAGE)
print("NOT REPRODUCED: code and §6.7 agree" if same else "REPRODUCES: code and §6.7 thresholds differ")
