"""F-D1-17 recheck (T-AUD-665): enum strings cite sections that do not define them.

Run from the repo root: C:/4DApp/.venv/Scripts/python -I -B audit/recheck_20261213/probes_D1/F-D1-17.py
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
groups = ("obdlab/obdlab/schemas/vocabulary.py", "dtclab/dtclab/family_map.py", "dtclab/dtclab/ranking.py")
rows = [r for r in T["citations"] if r["test"] == "False" and "ABSENT" in r["strs"] and r["file"].endswith(groups)]
show(rows, "secs", "strs")
per = {g: sum(r["file"].endswith(g) for r in rows) for g in groups}
print(f"rows per group: {per}")
print(f"REPRODUCES: {len(rows)} rows with str=ABSENT" if rows else "NOT REPRODUCED")
