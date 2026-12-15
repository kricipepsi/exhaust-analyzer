"""F-C6-2 recheck: wmi.csv names the true make for WDB, KMH, JSA, JN1, SAX."""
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


cases = [("WDB1240261A102470", "MERCEDES"), ("WDB1290601F037844", "MERCEDES"), ("KMHBF31SPMU250917", "HYUNDAI"),
         ("JSAEAB35S00110744", "SUZUKI"), ("JN1BCAN1480756536", "NISSAN"), ("SAXXNNAZRWD148244", "ROVER")]
res = {v: rerun("test_f2_make_matches_wmi_owner", v, m) for v, m in cases}
print(f"test_f2_make_matches_wmi_owner: {sum(r == 'PASS' for r in res.values())}/{len(res)} PASS", res)
