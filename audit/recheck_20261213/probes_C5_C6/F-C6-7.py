"""F-C6-7 recheck: the VIN check-digit bypass follows the market, not the country string."""
import contextlib
import io
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "audit/scratch/C6"))
import c6_lib as L  # noqa: E402

good = L.with_check("1FAFP34P03W123456")  # Ford USA, wmi.csv country GERMANY
bad = good[:8] + ("1" if good[8] != "1" else "2") + good[9:]
good_m = L.with_check("1FMFP34P03W123456")  # Ford USA, country USA
bad_m = good_m[:8] + ("1" if good_m[8] != "1" else "2") + good_m[9:]
honda_zero = "1HGCM82603A004352"  # true check digit is 3
res = {v: L.DEC.validate_vin_checksum(v) for v in (bad, bad_m, honda_zero)}
print("bad check digit accepted (True = defect):", res)
for v in ("XTE110216S0313054", "MAT6002719PL01425"):  # real non-NA VINs, blank country row
    with contextlib.redirect_stdout(io.StringIO()):
        s = L.summary(v)
    print("non-NA decode:", s[:90])
