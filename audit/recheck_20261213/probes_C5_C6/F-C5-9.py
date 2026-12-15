"""F-C5-9 recheck: a PARTIAL decode does not switch gating on; unticking "Use this decoded DNA" does not crash."""
import contextlib
import io
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(ROOT / "audit/scratch/C5"))
import c5_lib as L  # noqa: E402
import test_c5_probes as T  # noqa: E402


def rerun(name, *args):
    """Re-run one October probe of audit/scratch/C5; PASS = the claim holds (defect absent)."""
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            getattr(T, name)(*args)
        return "PASS"
    except BaseException as e:  # AssertionError, or pytest's Failed
        return f"FAIL {type(e).__name__}: {str(e)[:200]}"


print("test_f9_partial_decode_gates_and_untick_crashes:", rerun("test_f9_partial_decode_gates_and_untick_crashes"))
w = L.base_widgets(vin="WDD1690321J749046", use_decoded_dna=False, dtc_module=False, obd_fuel_sys_status="CL",
                   **T.SYM, **L.GOOD_GAS, **T.OBD5)
p, r, e = L.run(w)
print(f"'Use this decoded DNA' unticked: obd O2 keys={[k for k in p['obd'] if 'pid_' in k]} -> {e or L.verdict_str(r)}")
