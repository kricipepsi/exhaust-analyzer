"""F-C5-11 recheck: choosing Rough Idle writes no fabricated misfire counts into the OBD payload."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(ROOT / "audit/scratch/C5"))
import c5_lib as L  # noqa: E402
import test_c5_probes as T  # noqa: E402
from c5_apptest import by_label, click_run, new_app, pick_symptom, set_num  # noqa: E402

src = (ROOT / "apps/ui/app.py").read_text(encoding="utf-8")
print("st.slider in app.py:", "st.slider" in src)
for t2 in ("Surging / hunting idle", "Constant shudder / vibration"):
    p = L.build_diagnose_payload(L.base_widgets(triage_tier_1="🔧 Rough Idle / Shudder", triage_tier_2=t2,
                                                **L.GOOD_GAS, **T.OBD5))
    print(f"payload, Rough Idle / {t2}: per_cylinder_misfire_counts in obd = "
          f"{'per_cylinder_misfire_counts' in p.get('obd', {})}")

at = new_app(with_registry=False)
pick_symptom(at, "🔧 Rough Idle / Shudder", "Surging / hunting idle")
for k, v in L.GOOD_GAS.items():
    set_num(at, k, v)
at.run()
by_label(at.checkbox, "OBDLab").uncheck()
at.run()
click_run(at)
obd = at.session_state["raw_payload"].get("obd", {})
print(f"AppTest Surging idle, sliders={[s.label for s in at.slider]}: "
      f"per_cylinder_misfire_counts in obd = {'per_cylinder_misfire_counts' in obd}")
