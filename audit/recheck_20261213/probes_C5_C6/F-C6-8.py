"""F-C6-8 recheck: VINLab scope matches the project scope (1990-2010, Euro 1-5)."""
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


for v in ("WBA4W9C5ZLYYYYYYY", "VF3WB5FR8CE025644", "JF1BJ4DL0EB023564"):
    print(f"test_f8_out_of_project_scope_rejected[{v}]:", rerun("test_f8_out_of_project_scope_rejected", v))
app = (ROOT / "apps/ui/app.py").read_text(encoding="utf-8").splitlines()
print("app.py placeholder lines:", [f"{i}: {ln.strip()[:90]}" for i, ln in enumerate(app, 1) if "placeholder" in ln][:3])
