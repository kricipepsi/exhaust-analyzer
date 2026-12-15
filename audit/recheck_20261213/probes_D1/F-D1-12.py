"""F-D1-12 recheck (T-AUD-665): COMLab ABSTAIN_FLOOR / ABSTAIN_MARGIN carry no wiki citation.

Run from the repo root: C:/4DApp/.venv/Scripts/python -I -B audit/recheck_20261213/probes_D1/F-D1-12.py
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
src = (ROOT / "labs/comlab/comlab/core/fault_atlas_router.py").read_text(encoding="utf-8").splitlines()
for i, x in enumerate(src, 1):
    if re.match(r"ABSTAIN_(FLOOR|MARGIN)\s*:", x):
        print(f"labs/comlab/comlab/core/fault_atlas_router.py:{i} {x.strip()}")
unc = [r for r in T["uncited_literals"] if r["file"].endswith("fault_atlas_router.py") and "ABSTAIN_" in r["src"]]
wiki = (ROOT / "labs/comlab/wiki/09_calibration_confidence.md").read_text(encoding="utf-8")
sec = wiki.split("{#CONCEPT_ABSTAIN}", 1)[1].split("\n## ", 1)[0]
held = {v: v in sec for v in ("0.80", "0.02")}
print(f"uncited ABSTAIN rows: {len(unc)}; wiki 09 §CONCEPT_ABSTAIN holds {held}")
ok = not unc and all(held.values())
print("NOT REPRODUCED: both cite 09 §CONCEPT_ABSTAIN, which holds the values" if ok else "REPRODUCES")
