"""F-D1-13 recheck (T-AUD-665): VINLab era / DNA-switch year thresholds uncited; comlab wiki era years disagree at the edges.

Run from the repo root: C:/4DApp/.venv/Scripts/python -I -B audit/recheck_20261213/probes_D1/F-D1-13.py
Re-runs audit/scratch/D1/wiki_citations.py unchanged, with its OUT in a temp dir (its tracked out/ is not touched).
"""
import contextlib
import csv
import importlib.util
import io
import re
import sys
import tempfile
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
rows = year_literals(T["uncited_literals"])
show(rows, "value", "src")
hz = (ROOT / "labs/vinlab/vinlab/overlay/horizon.py").read_text(encoding="utf-8").splitlines()
for i, x in enumerate(hz, 1):
    if "<= year <=" in x:
        print(f"labs/vinlab/vinlab/overlay/horizon.py:{i} {x.strip()}")
w = (ROOT / "labs/comlab/wiki/04_horizon_eras.md").read_text(encoding="utf-8").splitlines()
yr = [f"labs/comlab/wiki/04_horizon_eras.md:{i} {x.strip()}" for i, x in enumerate(w, 1)
      if "model_year_range" in x or re.match(r"\| `HORIZON_(LEGACY|ADAPTIVE)`", x)]
print("\n".join(yr))
edge = any("1980–2001" in x for x in yr) and any("2001–2010" in x or "2001–2011" in x for x in yr)
print(f"REPRODUCES: {len(rows)} uncited year literals; wiki 2001 edge overlap={edge}" if rows or edge else "NOT REPRODUCED")
