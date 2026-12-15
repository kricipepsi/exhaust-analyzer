"""F-D1-3 recheck (T-AUD-665): FAULT_MAF_CONTAMINATION at REGULATORY_HIGH_IDLE vs OBDLab_KG_Wiki §6.4 / §10.3.

Run from the repo root: C:/4DApp/.venv/Scripts/python -I -B audit/recheck_20261213/probes_D1/F-D1-3.py
"""
import sys
from pathlib import Path

from obdlab.core.ve_engine import VEEngine

ROOT = Path(__file__).resolve().parents[3]
sys.stdout.reconfigure(encoding="utf-8")
wiki = (ROOT / "labs/obdlab/wiki/OBDLab_KG_Wiki.md").read_text(encoding="utf-8")
sec = wiki.split("### 10.3 VE validation triggers", 1)[1].split("\n### ", 1)[0]
maf_rows = [r.split("|")[1].strip() for r in sec.splitlines() if "FAULT_MAF_CONTAMINATION" in r]
s64 = next(x.strip() for x in wiki.splitlines() if "FAULT_MAF_CONTAMINATION  =" in x)
pids = {"rpm_state_bucket": "REGULATORY_HIGH_IDLE", "total_trim_correction_delta": 20.0,
        "induction_type": "NATURALLY_ASPIRATED"}
got = VEEngine()._classify_validity(60.0, pids).value
print(f"wiki §10.3 MAF-contamination rows: {maf_rows}; §6.4: {s64!r}")
print(f"code at REGULATORY_HIGH_IDLE, VE 60, TFT 20 -> {got}")
bad = got == "FAULT_MAF_CONTAMINATION" and "`REGULATORY_HIGH_IDLE`" not in maf_rows
print("REPRODUCES: fault fires outside the wiki's STRESS_IDLE row" if bad else "NOT REPRODUCED")
