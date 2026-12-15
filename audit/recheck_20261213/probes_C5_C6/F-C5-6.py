"""F-C5-6 recheck: the "Confidence Rating" label shows processing_confidence_rating, not the verdict's band."""
import contextlib
import io
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(ROOT / "audit/scratch/C5"))
import test_c5_probes as T  # noqa: E402


def rerun(name, *args):
    """Re-run one October probe of audit/scratch/C5; PASS = the claim holds (defect absent)."""
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            getattr(T, name)(*args)
        return "PASS"
    except BaseException as e:  # AssertionError, or pytest's Failed
        return f"FAIL {type(e).__name__}: {str(e)[:200]}"


src = (ROOT / "apps/ui/app.py").read_text(encoding="utf-8").splitlines()
for i, ln in enumerate(src, 1):
    if "processing_confidence_rating" in ln or "**Confidence Rating:**" in ln:
        print(f"apps/ui/app.py:{i}: {ln.strip()}")
print("test_f6_confidence_band_vs_score:", rerun("test_f6_confidence_band_vs_score"))
print("test_f6_render_low_certainty_score_one:", rerun("test_f6_render_low_certainty_score_one"))
