"""F-D1-2 recheck (T-AUD-665): narrowband 0.51-0.59 V lambda vs OBDLab_KG_Wiki §11.1 (STOICH_RICH_SIDE -> 1.00).

Run from the repo root: C:/4DApp/.venv/Scripts/python -I -B audit/recheck_20261213/probes_D1/F-D1-2.py
"""
import sys
from pathlib import Path

from obdlab.core.o2_normalizer import O2Normalizer

ROOT = Path(__file__).resolve().parents[3]
sys.stdout.reconfigure(encoding="utf-8")
wiki = (ROOT / "labs/obdlab/wiki/OBDLab_KG_Wiki.md").read_text(encoding="utf-8")
line = next(x.strip() for x in wiki.splitlines() if "STOICH_RICH_SIDE" in x and "Voltage" in x)
got = {v: O2Normalizer().normalize({"pid_oxygen_sensor_volts": v}, None)[0] for v in (0.51, 0.55, 0.59, 0.60)}
print(f"wiki: {line!r}; code lambda: {got}")
ok = all(abs(got[v] - 1.00) < 1e-6 for v in (0.51, 0.55, 0.59)) and "= 1.00" in line
print("NOT REPRODUCED: 0.51-0.59 V -> lambda 1.00" if ok else "REPRODUCES: 0.51-0.59 V is not lambda 1.00")
