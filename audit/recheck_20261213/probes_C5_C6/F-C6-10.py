"""F-C6-10 recheck: Path B (pos_8_only) has data, or the docs stop claiming it."""
import contextlib
import io
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "audit/scratch/C6"))
import test_c6_probes as T  # noqa: E402


def rerun(name, *args):
    """Re-run one October probe of audit/scratch/C6; PASS = the claim holds (defect absent)."""
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            getattr(T, name)(*args)
        return "PASS"
    except BaseException as e:  # AssertionError, or pytest's Failed
        return f"FAIL {type(e).__name__}: {str(e)[:160]}"


print("test_f10_pos8_path_has_rows:", rerun("test_f10_pos8_path_has_rows"))
for rel, needle in (("labs/vinlab/docs/PRD_VINLab.md", "Path B ships with no map rows"),
                    ("labs/vinlab/wiki/11_engine_resolution.md", "0 of 12,987 rows; F-C6-10")):
    lines = (ROOT / rel).read_text(encoding="utf-8").splitlines()
    print(f"{rel}: {needle!r} at lines {[i for i, ln in enumerate(lines, 1) if needle in ln]}")
