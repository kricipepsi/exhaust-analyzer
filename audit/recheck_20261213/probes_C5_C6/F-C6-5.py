"""F-C6-5 recheck: the H1 petrol-only guard rejects diesel engines."""
import contextlib
import csv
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


cases = [("WBA3E11009E123456", "N47D20C"), ("KNAJE55107K123456", "D4EA-V"), ("VF1BB07C08A123456", "K9K A7")]
for v, c in cases:
    print(f"test_f5_diesel_engine_rejected[{c}]:", rerun("test_f5_diesel_engine_rejected", v, c)[:60])
print("test_f5_fuel_population:", rerun("test_f5_fuel_population"))
rows = list(csv.DictReader(open(L.ROOT / "labs/vinlab/vinlab/data/vds_engine_map.csv", encoding="utf-8")))
cols = [k for k in rows[0] if "fuel" in k.lower()]
for code in ("D4EA", "K9K"):
    fuels = sorted({tuple(r[c] for c in cols) for r in rows if code in (r.get("engine_code") or "")})
    print(f"engine-map rows with {code}: {cols} {fuels}")
