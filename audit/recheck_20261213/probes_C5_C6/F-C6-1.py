"""F-C6-1 recheck: horizon and euro category when the engine has no vref.db euro norm."""
import contextlib
import io
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "audit/scratch/C6"))
import c6_lib as L  # noqa: E402
import test_c6_probes as T  # noqa: E402


def rerun(name, *args):
    """Re-run one October probe of audit/scratch/C6; PASS = the claim holds (defect absent)."""
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            getattr(T, name)(*args)
        return "PASS"
    except BaseException as e:  # AssertionError, or pytest's Failed
        return f"FAIL {type(e).__name__}: {str(e)[:160]}"


print("test_f1_horizon_follows_year_when_euro_unknown:", rerun("test_f1_horizon_follows_year_when_euro_unknown"))
print("test_f1_year_fallback_has_no_production_caller:", rerun("test_f1_year_fallback_has_no_production_caller"))
euro1 = n = 0
for v in L.real_vins():
    try:
        d = L.decode(v)
    except L.VINDecodeError:
        continue
    if d.model_year and 2001 <= d.model_year <= 2010:
        n += 1
        euro1 += getattr(d.euro_emission_category, "value", None) == "EURO_1"
print(f"decodes dated 2001-2010: {n}; euro_emission_category EURO_1: {euro1}")
