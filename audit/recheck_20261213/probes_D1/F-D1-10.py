"""F-D1-10 recheck (T-AUD-665): COMLab O2FailureMode cites §6.7, which exists in no COMLab wiki file.

Run from the repo root: C:/4DApp/.venv/Scripts/python -I -B audit/recheck_20261213/probes_D1/F-D1-10.py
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
rows = [r for r in T["citations"] if r["file"].endswith("comlab/comlab/schemas/vocabulary.py") and r["secs"] == "6.7"]
show(rows, "secs", "class")
heads = [f"{p.name}:{i}" for p in sorted((ROOT / "labs/comlab/wiki").glob("*.md"))
         for i, x in enumerate(p.read_text(encoding="utf-8").splitlines(), 1) if re.match(r"#+\s+6\.7\b", x)]
print(f"comlab wiki headings numbered 6.7: {heads or 'none'}")
bad = sum(r["class"] == "UNRESOLVED_SECTION" for r in rows)
print(f"REPRODUCES: {bad} x UNRESOLVED_SECTION" if bad and not heads else "NOT REPRODUCED")
