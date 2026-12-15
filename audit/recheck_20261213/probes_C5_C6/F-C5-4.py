"""F-C5-4 recheck: the Rough Idle symptom tag is a symptom-prior key, and the corpus verdicts do not move."""
import contextlib
import io
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(ROOT / "audit/scratch/C5"))
import c5_lib as L  # noqa: E402
import test_c5_probes as T  # noqa: E402


def rerun(name, *args):
    """Re-run one October probe of audit/scratch/C5; PASS = the claim holds (defect absent)."""
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            getattr(T, name)(*args)
        return "PASS"
    except BaseException as e:  # AssertionError, or pytest's Failed
        return f"FAIL {type(e).__name__}: {str(e)[:160]}"


p = L.build_diagnose_payload(L.base_widgets(triage_tier_1="🔧 Rough Idle / Shudder",
                                            triage_tier_2="Constant shudder / vibration"))
print("UI csv_primary_symptom for Rough Idle / Constant shudder:", p["triage"].get("csv_primary_symptom"))
print("test_f4_symptom_tag_vs_corpus:", rerun("test_f4_symptom_tag_vs_corpus"))
