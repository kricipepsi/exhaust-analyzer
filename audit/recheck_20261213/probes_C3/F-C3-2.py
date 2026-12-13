"""T-AUD-663 recheck of F-C3-2: the composition must give DTCLab its DNA view, so the HIGH-confidence catalyst and
EGR gates apply and the `de_cat` override reaches DTCLab.

New probe: the report's `test_f2_dtclab_never_receives_dna_view` now stops with a TypeError because `_run_dtclab`
takes `vin_dna` (signature change). This probe records the production `_run_dtclab` calls inside `diagnose`
without changing them, on the report's two cases.
Run from the repo root: C:/4DApp/.venv/Scripts/python.exe -I -B audit/recheck_20261213/probes_C3/F-C3-2.py
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "audit/scratch/C3"))
import test_c3_probes as P  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
C = P._composition()
orig = C._run_dtclab
seen = []


def spy(dtc_inputs, vin_dna):
    seen.append((C._build_dtc_dna_view(vin_dna), orig(dtc_inputs, vin_dna)))
    return seen[-1][1]


C._run_dtclab = spy
bad = []
try:
    for codes, ov in ((["P0401"], None), (["P0420"], {"de_cat": True})):
        p = {"vin": P.VIN_HIGH, "triage": P.TRIAGE, "gas": dict(P.GAS_STOICH, engine_state="STABILIZED_IDLE"),
             "obd": dict(P.UI_OBD_WARM),
             "dtc": {"codes_cleared": False, "raw_dtcs": {"$03": codes}, "raw_freeze_frame": dict(P.FF12)}}
        if ov:
            p["overrides"] = ov
        r = C.diagnose(p)
        view, out = seen[-1]
        tags = [t.value if hasattr(t, "value") else t for t in out.routing_tags]
        vtxt = "None" if view is None else (f"{view.confidence.value} has_catalyst={view.emissions.has_catalyst} "
                                            f"egr={view.emissions.egr_equipped}")
        print(f"{codes} overrides={ov}: DTCLab view={vtxt} tags={tags} -> {P._verdict(r)}")
        if tags:
            bad.append(codes)
finally:
    C._run_dtclab = orig
print("F-C3-2: defect reproduces" if bad else "F-C3-2: defect not reproduced (gated tags empty under the HIGH view)")
