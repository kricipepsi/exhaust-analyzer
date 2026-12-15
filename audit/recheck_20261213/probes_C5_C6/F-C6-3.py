"""F-C6-3 recheck: the model year is read inside the 1990-2010 scope."""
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


cases = [("WVWZZZ1GZLW000001", range(1990, 1991)), ("WVWZZZ1GZJW000001", range(1988, 1989)),
         ("SAXXNNAMMBD029559", range(1981, 2006)), ("WDB1240261A102470", range(1985, 1998)),
         ("WDD1770441J098476", range(2018, 2030))]
res = {v: rerun("test_f3_model_year_plausible", v, y) for v, y in cases}
print(f"test_f3_model_year_plausible: {sum(r == 'PASS' for r in res.values())}/{len(res)} PASS")
for v, _ in cases:
    with contextlib.redirect_stdout(io.StringIO()):
        s = L.summary(v)
    print("  ", s[:90])
