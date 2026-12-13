"""F-C5-12 recheck: apps/ui/app.py imports no lab directly."""
import contextlib
import io
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(ROOT / "audit/scratch/C5"))
import test_c5_probes as T  # noqa: E402


def rerun(name, *args):
    """Re-run one October probe of audit/scratch/C5; PASS = the claim holds (defect absent)."""
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            getattr(T, name)(*args)
        return "PASS"
    except BaseException as e:  # AssertionError, or pytest's Failed
        return f"FAIL {type(e).__name__}: {str(e)[:200]}"


print("test_f12_ui_lab_import:", rerun("test_f12_ui_lab_import"))
src = (ROOT / "apps/ui/app.py").read_text(encoding="utf-8").splitlines()
print("decode_vehicle in app.py:", [i for i, ln in enumerate(src, 1) if "decode_vehicle" in ln])
