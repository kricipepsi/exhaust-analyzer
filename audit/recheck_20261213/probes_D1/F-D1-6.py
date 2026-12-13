"""F-D1-6 recheck (T-AUD-665): trim safety rails in code vs OBDLab_KG_Wiki §3.1 / §4 Physics_Gate_4 (-100 / +99.22).

Run from the repo root: C:/4DApp/.venv/Scripts/python -I -B audit/recheck_20261213/probes_D1/F-D1-6.py
"""
import json
import sys
from pathlib import Path

from obdlab.core import semantic_consistency_checker as scc

ROOT = Path(__file__).resolve().parents[3]
sys.stdout.reconfigure(encoding="utf-8")
wiki = (ROOT / "labs/obdlab/wiki/OBDLab_KG_Wiki.md").read_text(encoding="utf-8")
row = next(x for x in wiki.splitlines() if x.startswith("| `shrtft1` |"))
wmin, wmax = (float(c.strip().replace("−", "-").replace("+", "")) for c in row.split("|")[2:4])
bounds = json.loads((ROOT / "labs/obdlab/obdlab/config/physical_sensor_bounds.json").read_text(encoding="utf-8"))["bounds"]
jb = {k: (bounds[k]["min"], bounds[k]["max"]) for k in ("shrtft1", "longft1", "shrtft2", "longft2")}
try:
    scc.SemanticConsistencyChecker()._physics_gate_4({"shrtft1": 110.0, "longft1": 0.0})
    gate = "shrtft1 110 accepted"
except Exception as e:  # the wiki says ValueError; the checker raises its own subclass
    gate = f"shrtft1 110 rejected ({type(e).__name__})"
print(f"wiki §3.1 {wmin}/{wmax}; checker {scc._TRIM_MIN}/{scc._TRIM_MAX}; json {set(jb.values())}; {gate}")
same = (wmin, wmax) == (scc._TRIM_MIN, scc._TRIM_MAX) and set(jb.values()) == {(wmin, wmax)} and "rejected" in gate
print("NOT REPRODUCED: rails equal §3.1 and gate 4 rejects" if same else "REPRODUCES: rails differ from §3.1")
