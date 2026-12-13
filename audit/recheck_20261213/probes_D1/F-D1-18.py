"""F-D1-18 recheck (T-AUD-665): non-diagnostic threshold-shaped production literals carry no wiki citation (report: 80).

Run from the repo root: C:/4DApp/.venv/Scripts/python -I -B audit/recheck_20261213/probes_D1/F-D1-18.py
Re-runs audit/scratch/D1/wiki_citations.py unchanged, with its OUT in a temp dir (its tracked out/ is not touched).
"""
import contextlib
import csv
import importlib.util
import io
import re
import sys
import tempfile
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.stdout.reconfigure(encoding="utf-8")


def run_d1_script() -> dict[str, list[dict]]:
    spec = importlib.util.spec_from_file_location("wiki_citations", ROOT / "audit/scratch/D1/wiki_citations.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    with tempfile.TemporaryDirectory(prefix="d1_recheck_") as tmp:
        mod.OUT = Path(tmp)
        with contextlib.redirect_stdout(io.StringIO()):
            mod.main()
        out = {}
        for name in ("citations", "citations_named", "uncited_literals"):
            with open(Path(tmp) / f"{name}.tsv", encoding="utf-8", newline="") as fh:
                rows = list(csv.DictReader(fh, delimiter="\t", quoting=csv.QUOTE_NONE))
            for r in rows:
                r["file"] = r["file"].replace("\\", "/")  # the script writes Windows separators on Windows
            out[name] = rows
    return out




def show(rows: list[dict], *cols: str) -> None:
    for r in rows:
        print(f"{r['file']}:{r['line']} " + " ".join(r[c] for c in cols))


def year_literals(unc: list[dict]) -> list[dict]:
    """F-D1-13 population: uncited year comparisons in vinlab horizon / switches / decoder."""
    return [r for r in unc if re.search(r"vinlab/(overlay/(horizon|switches)|decoder)\.py$", r["file"])
            and r["kind"] == "compare" and 1900 <= float(r["value"]) <= 2100]


T = run_d1_script()
unc = T["uncited_literals"]
iso = [r for r in unc if r["file"].endswith("vinlab/decoder.py") and r["kind"] == "table-value"
       and re.search(r"\"[A-Z]\": \d", r["src"])]
d13 = year_literals(unc)
d12 = [r for r in unc if r["file"].endswith("fault_atlas_router.py") and "ABSTAIN_" in r["src"]]
d6 = [r for r in unc if r["file"].endswith("semantic_consistency_checker.py") and "_TRIM_" in r["src"]]
skip = {id(r) for r in iso + d13 + d12 + d6}
rest = [r for r in unc if id(r) not in skip]
print(f"uncited {len(unc)}: ISO table {len(iso)}, F-D1-12 {len(d12)}, F-D1-13 {len(d13)}, F-D1-6 {len(d6)}, rest {len(rest)}")
print(f"rest by file: {dict(Counter(r['file'] for r in rest))}")
show([r for r in rest if r["file"].endswith("comlab/schemas/ingestion.py") and r["src"].startswith("gas_co: float")],
     "value", "src")
yr = [r for r in rest if r["file"].endswith("vinlab/decoder.py") and r["value"] in ("1990.0", "2020.0")]
trims = [r for r in rest if r["file"].endswith("obdlab/schemas/payload.py")]
print(f"report groups: decoder 1990/2020 rows={len(yr)}, obdlab payload trim rows={len(trims)}")
print(f"REPRODUCES: {len(rest)} uncited" if rest else "NOT REPRODUCED")
