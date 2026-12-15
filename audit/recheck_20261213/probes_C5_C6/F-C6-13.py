"""F-C6-13 recheck: a non-string tier raises SymptomValidationError, not TypeError."""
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


for t in (["rough_idle_shudder"], {"x": 1}):
    print(f"test_f13_unhashable_tier_is_validation_error[{type(t).__name__}]:",
          rerun("test_f13_unhashable_tier_is_validation_error", t))
