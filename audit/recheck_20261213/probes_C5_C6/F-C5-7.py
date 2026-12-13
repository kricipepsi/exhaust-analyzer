"""F-C5-7 recheck: the results pane renders horizon, routing directive, input echo, impacted subsystems, severity.

The October probe also lists `is_fault_detected`, which the finding does not name; the five
items of the finding are checked here by name.
"""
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
        return f"FAIL {type(e).__name__}: {str(e)[:300]}"


src = (ROOT / "apps/ui/app.py").read_text(encoding="utf-8").splitlines()
for needle in ("meta.resolved_horizon", "meta.lab_routing_directive", "res.user_input_echo_audit",
               "enrichment.impacted_subsystems", "severity_banner(analytics.severity_level)"):
    print(f"{needle}: app.py lines {[i for i, ln in enumerate(src, 1) if needle in ln]}")
print("test_f7_results_pane_fields:", rerun("test_f7_results_pane_fields"))
