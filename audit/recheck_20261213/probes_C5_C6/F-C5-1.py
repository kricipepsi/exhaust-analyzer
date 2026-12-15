"""F-C5-1 recheck: a blank low-idle gas field or an unticked GASLab box no longer crashes the run."""
import contextlib
import io
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(ROOT / "audit/scratch/C5"))
import c5_lib as L  # noqa: E402
import test_c5_probes as T  # noqa: E402
from ui_payload import validate_widgets  # noqa: E402


def rerun(name, *args):
    """Re-run one October probe of audit/scratch/C5; PASS = the claim holds (defect absent)."""
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            getattr(T, name)(*args)
        return "PASS"
    except BaseException as e:  # AssertionError, or pytest's Failed
        return f"FAIL {type(e).__name__}: {str(e)[:160]}"


for name in ("test_f1_live_co2_message_apptest", "test_f1_blank_gas_matrix",
             "test_f1_gaslab_untick_wipes_values", "test_f1_non_starter_needs_gas"):
    print(f"{name}:", rerun(name))
g = dict(L.GOOD_GAS, gas_co2=None)
issues = validate_widgets(L.base_widgets(obd_module=False, dtc_module=False, **T.SYM, **g))
print("validate_widgets, CO2 blank:", [(i.field, i.message) for i in issues])
