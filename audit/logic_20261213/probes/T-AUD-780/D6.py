"""T-AUD-780 D6: the freeze-frame upstream O2 B1S1 widget is gated on the downstream sensor."""
import sys
from pathlib import Path

ROOT = Path.cwd()
sys.path.insert(0, str(ROOT / "apps/ui"))
from streamlit.testing.v1 import AppTest  # noqa: E402

at = AppTest.from_file(str(ROOT / "apps/ui/app.py"), default_timeout=120)
at.run()
at.checkbox(key="pid13_b1s1").check()
at.run()
for box in at.checkbox:
    if box.label == "Add extended freeze-frame PIDs":
        box.check()
at.run()
assert not at.exception, at.exception
keys = [n.key for n in at.number_input]
if "ff_baro" in keys and "ff_o2_voltage_b1s1" not in keys:
    print("REPRO D6 PID $13 B1S1 (upstream) ticked, extended FF open: no 'Upstream O2 B1S1 (V)' widget "
          "vs shown when the upstream sensor is fitted (ui_payload.py FIELD_HELP ff_o2_voltage_b1s1, PID $13 help)")
    sys.exit(0)
print("NOREPRO D6")
sys.exit(1)
