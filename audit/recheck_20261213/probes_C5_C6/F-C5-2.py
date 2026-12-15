"""F-C5-2 recheck: the default OBDLab/DTCLab boxes do not make OBD and freeze-frame fields mandatory."""
import contextlib
import io
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(ROOT / "audit/scratch/C5"))
import c5_lib as L  # noqa: E402
import test_c5_probes as T  # noqa: E402
from c5_apptest import by_label, click_run, new_app, pick_symptom, set_num  # noqa: E402
from ui_payload import validate_widgets  # noqa: E402


def rerun(name, *args):
    """Re-run one October probe of audit/scratch/C5; PASS = the claim holds (defect absent)."""
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            getattr(T, name)(*args)
        return "PASS"
    except BaseException as e:  # AssertionError, or pytest's Failed
        return f"FAIL {type(e).__name__}: {str(e)[:160]}"


print("test_f2_default_modules_minimum_form:", rerun("test_f2_default_modules_minimum_form"))
issues = validate_widgets(L.base_widgets(**T.SYM, **L.GOOD_GAS))  # OBD + DTC ticked (default), no code
print("validate_widgets, defaults ticked, symptom + 5 gas:", [i.field for i in issues])

# The real app, deployed sys.path: defaults ticked, symptom + 5 gas, no OBD value, no code.
at = new_app(with_registry=False)
pick_symptom(at, *T.SYM.values())
for k, v in L.GOOD_GAS.items():
    set_num(at, k, v)
at.run()
boxes = {b: by_label(at.checkbox, b).value for b in ("OBDLab", "DTCLab")}
click_run(at)
res = at.session_state["diagnose_result"]
print(f"AppTest boxes={boxes}: warnings={[w.value for w in at.warning]} "
      f"errors={[e.value for e in at.error]} result={'None' if res is None else L.verdict_str(res)}")
