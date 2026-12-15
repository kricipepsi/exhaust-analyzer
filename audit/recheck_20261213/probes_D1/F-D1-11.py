"""F-D1-11 recheck (T-AUD-665): explicit-file wiki citations name files that do not exist (report: 32 rows, 8 files).

Run from the repo root: C:/4DApp/.venv/Scripts/python -I -B audit/recheck_20261213/probes_D1/F-D1-11.py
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
rows = [r for r in T["citations_named"] if r["class"].startswith("UNRESOLVED_FILE")]
by_file = Counter(r["explicit"] for r in rows)
print(f"{len(rows)} UNRESOLVED_FILE rows over {len(by_file)} files: {dict(sorted(by_file.items()))}")
report = ("O2_MODEL_STRATEGY.md", "Sensor_Fault_Family.md", "OilburnCases.md", "COMLab_Lab_Input_Reference.md",
          "COMLab_Horizon_Eras.md", "DTC_WIKI.md", "ERR-SF-002_O2_Sensor_Fixed_Voltage.md",
          "ERR-RM-003_Leaking_Fuel_Injector.md")
print(f"report files no longer cited: {[f for f in report if f not in by_file] or 'none'}")
print(f"REPRODUCES: {len(rows)} rows" if rows else "NOT REPRODUCED")
