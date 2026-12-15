"""F-C5-8 recheck: the rendered sibling cards are the first 2 distinct families.

The October probe (test_f8_sibling_families) still slices differential_siblings[:2]; app.py now
renders distinct_family_siblings(verdict) (app.py:997, :1036). This probe counts what is rendered.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(ROOT / "audit/scratch/C5"))
import c5_lib as L  # noqa: E402
import test_c5_probes as T  # noqa: E402
from ui_payload import distinct_family_siblings  # noqa: E402

src = (ROOT / "apps/ui/app.py").read_text(encoding="utf-8").splitlines()
print("app.py sibling loops:", [f"{i}: {ln.strip()}" for i, ln in enumerate(src, 1) if "_siblings" in ln])
rep_winner = rep_pair = n = raw_rep = 0
skipped = []
for cid, raw, *_ in T._corpus():
    try:
        r = L.diagnose(raw)
    except Exception as e:  # same population as the October probe: undiagnosable cases are counted, not scored
        skipped.append(f"{cid}:{type(e).__name__}")
        continue
    n += 1
    v = r.diagnostic_verdict
    fams = [s.fault_family for s in distinct_family_siblings(v)]
    rep_winner += v.fault_family in fams
    rep_pair += len(set(fams)) < len(fams)
    raw_rep += v.fault_family in [s.fault_family for s in v.differential_siblings[:2]]
print(f"of {n} corpus results: rendered siblings repeating the winner family {rep_winner}, "
      f"same-family pair {rep_pair} (raw [:2] would repeat in {raw_rep}); skipped {len(skipped)} {skipped[:5]}")
