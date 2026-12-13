"""F-C5-13 recheck: a malformed DTC token or Monitor ID is rejected at the field, not by a failed diagnosis."""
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
        return f"FAIL {type(e).__name__}: {str(e)[:200]}"


print("test_f13_free_text_tokens:", rerun("test_f13_free_text_tokens"))
for over in (dict(dtc_confirmed="P0171, PXYZ"),
             dict(mode06_monitors=[{"monitor_id": "21-01", "margin_pct": 5.0}])):
    issues = validate_widgets(L.base_widgets(obd_module=False, **T.FF12, **T.SYM, **L.GOOD_GAS, **over))
    print(f"validate_widgets {over}: {[(i.field, i.message) for i in issues]}")
