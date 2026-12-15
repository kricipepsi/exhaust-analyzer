"""F-C6-9 recheck: a blank-brand WMI grades NONE; the grade flags are documented."""
import contextlib
import io
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "audit/scratch/C6"))
import test_c6_probes as T  # noqa: E402


def rerun(name, *args):
    """Re-run one October probe of audit/scratch/C6; PASS = the claim holds (defect absent)."""
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            getattr(T, name)(*args)
        return "PASS"
    except BaseException as e:  # AssertionError, or pytest's Failed
        return f"FAIL {type(e).__name__}: {str(e)[:160]}"


print("test_f9_unknown_brand_and_engine_is_none:", rerun("test_f9_unknown_brand_and_engine_is_none"))
print("test_f9_flags_documented:", rerun("test_f9_flags_documented"))
