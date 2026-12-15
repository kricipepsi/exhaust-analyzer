"""F-C6-4 recheck: a vref.db row is applied only inside its model-year window, and not graded HIGH."""
import contextlib
import io
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "audit/scratch/C6"))
import c6_lib as L  # noqa: E402
from vinlab.decoder import _EURO_MAP  # noqa: E402

con = sqlite3.connect(L.DEC.db_path)
rows = {c: (s, e, (n or "").strip().lower()) for c, s, e, n in
        con.execute("select engine_code,my_start,my_end,euro_norm from engine_ref")}
con.close()
out = applied = high = 0
for v in L.real_vins():
    try:
        d = L.decode(v)
    except L.VINDecodeError:
        continue
    eng = L.DEC._resolve_engine(d.vin, d.make, []) or {}
    code = eng.get("engine_code")
    if code in rows and d.model_year is not None:
        s, e, norm = rows[code]
        if not (int(s) <= d.model_year <= int(e)):
            out += 1
            euro = _EURO_MAP.get(norm)
            applied += euro not in (None, "EURO_1") and getattr(d.euro_emission_category, "value", None) == euro
            high += d.confidence.value == "HIGH"
print(f"real VINs whose resolved engine row is outside its window: {out}; "
      f"row euro applied: {applied}; graded HIGH: {high}")
with contextlib.redirect_stdout(io.StringIO()):
    s = L.summary("JF1BG5LJ4SG009089")
print("1995 Subaru:", s)
