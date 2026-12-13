"""F-D1-7 recheck (T-AUD-665): WOT_THROTTLE_THRESHOLD 90 cites OBDLab_KG_Wiki §9, which gives no number.

Run from the repo root: C:/4DApp/.venv/Scripts/python -I -B audit/recheck_20261213/probes_D1/F-D1-7.py
Re-runs audit/scratch/D1/wiki_citations.py unchanged, with its OUT in a temp dir (its tracked out/ is not touched).
"""
import contextlib
import csv
import importlib.util
import io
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


T = run_d1_script()
rows = [r for r in T["citations"] if r["file"].endswith("obdlab/core/analytics_preconditions.py") and "90=" in r["nums"]]
for r in rows:
    print(f"{r['file']}:{r['line']} §{r['secs']} {r['class']} {r['nums']}")
bad = any("90=ABSENT" in r["nums"] for r in rows)
print("REPRODUCES: 90 absent from §9" if bad else "NOT REPRODUCED")
