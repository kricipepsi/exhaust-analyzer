"""F-C4-3: overrides.upstream_o2_type must reach GASLab and OBDLab (v7 era2_003, decoded WIDEBAND_AFR)."""
from __future__ import annotations

import csv

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT / "labs/comlab"), str(ROOT / "apps/wired")]  # the apps/wired pytest pythonpath


import wired.composition as wc  # noqa: E402

seen: dict[str, object] = {}
orig_gas, orig_obd = wc._run_gaslab, wc._run_obdlab


def spy_gas(gi, vd, *a, **k):
    seen["gaslab"] = vd["emissions"].get("upstream_o2_type")
    return orig_gas(gi, vd, *a, **k)


def spy_obd(oi, vd):
    seen["obdlab"] = wc._build_obd_dna_view(vd).upstream_o2_type
    return orig_obd(oi, vd)


wc._run_gaslab, wc._run_obdlab = spy_gas, spy_obd
from v7.load_corpus import row_to_raw_inputs  # noqa: E402

with open(ROOT / "apps/wired/v7/data/cases_petrol_v7.csv", newline="", encoding="utf-8") as fh:
    ri = row_to_raw_inputs(next(r for r in csv.DictReader(fh) if r["case_id"] == "era2_003"))
base = dict(ri)
ri["overrides"] = {"upstream_o2_type": "WIDEBAND_AFR"}
ri["obd"] = dict(ri["obd"])
ri["obd"].pop("pid_oxygen_sensor_volts", None)
ri["obd"]["pid_wideband_equivalence_ratio"] = 1.0
out = wc.diagnose(ri)
print("override WIDEBAND_AFR -> GASLab vin_dna.emissions.upstream_o2_type =", seen["gaslab"],
      "| OBDLab O2SensorType =", seen["obdlab"], "| verdict", out.diagnostic_verdict.fault_code)
seen.clear()
wc.diagnose(base)
print("no override -> GASLab", seen.get("gaslab"), "| OBDLab", seen.get("obdlab"))
