"""F-D1-19 recheck (T-AUD-665): bare § citations in DTCLab resolve outside wiki/ and collide with a section of a different wiki file.

Run from the repo root: C:/4DApp/.venv/Scripts/python -I -B audit/recheck_20261213/probes_D1/F-D1-19.py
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
rows = [r for r in T["citations"] if r["wiki_shadow"]]
print(f"rows with wiki_shadow: {len(rows)} (dtclab {sum(r['lab'] == 'dtclab' for r in rows)})")
show([r for r in rows if r["file"].endswith("dtclab/schemas/freeze_frame.py") and r["secs"] == "12.1"][:1], "wiki_shadow")
doc = (ROOT / "labs/dtclab/dtclab/schemas/vocabulary.py").read_text(encoding="utf-8").splitlines()[2].strip()
exists = (ROOT / "labs/dtclab/docs/wiki/DTC_VOCABULARY.md").exists()
print(f"labs/dtclab/dtclab/schemas/vocabulary.py:3 {doc!r}; labs/dtclab/docs/wiki/DTC_VOCABULARY.md exists={exists}")
print(f"REPRODUCES: {len(rows)} shadowed bare-§ citations" if rows else "NOT REPRODUCED")
