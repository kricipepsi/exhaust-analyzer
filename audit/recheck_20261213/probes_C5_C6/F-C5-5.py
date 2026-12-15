"""F-C5-5 recheck: the picked symptom reaches COMLab when the VIN does not decode.

test_f5_symptom_dna_routing_weight is an impact model (it strips symptom_dna itself), not a
reproduction; it is not re-run here.
"""
import contextlib
import io
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(ROOT / "audit/scratch/C5"))
import c5_lib as L  # noqa: E402
import test_c5_probes as T  # noqa: E402
import wired.composition as wc  # noqa: E402


def rerun(name, *args):
    """Re-run one October probe of audit/scratch/C5; PASS = the claim holds (defect absent)."""
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            getattr(T, name)(*args)
        return "PASS"
    except BaseException as e:  # AssertionError, or pytest's Failed
        return f"FAIL {type(e).__name__}: {str(e)[:160]}"


print("test_f5_symptom_dropped_without_vin:", rerun("test_f5_symptom_dropped_without_vin"))
seen = {}
orig = wc.LabPipelineAggregator.process


def spy(self, request):
    seen["symptom_dna"] = request.symptom_dna
    return orig(self, request)


wc.LabPipelineAggregator.process = spy
try:
    ns = dict(triage_tier_1="🚫 Vehicle Won't Start", triage_tier_2="Normal crank / zero RPM (prolonged crank)",
              triage_engine_state="Won't start", triage_occurs_during="Cold only")
    for vin in ("", "WBA4W9C5ZLYYYYYYY"):  # no VIN; an out-of-scope VIN
        w = L.base_widgets(vin=vin, obd_module=False, dtc_module=False, **ns, **L.GOOD_GAS)
        p, r, e = L.run(w)
        d = r.execution_meta.lab_routing_directive if r else None
        print(f"vin={vin!r}: symptom_dna keys={sorted(seen.get('symptom_dna') or {})} "
              f"suppress_gaslab={d and d.suppress_gaslab} cold_start={d and d.cold_start_mode} {e or ''}")
finally:
    wc.LabPipelineAggregator.process = orig
