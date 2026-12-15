"""T-AUD-780 D3: the C4 downstream_o2_v widget bypasses the downstream-O2 gate that hides the basic widget."""
import sys
from pathlib import Path

ROOT = Path.cwd()
sys.path.insert(0, str(ROOT / "apps/ui"))
from streamlit.testing.v1 import AppTest  # noqa: E402

at = AppTest.from_file(str(ROOT / "apps/ui/app.py"), default_timeout=120)
at.run()
for box in at.checkbox:
    if box.label in ("GASLab", "DTCLab"):
        box.uncheck()
at.run()
for key, value in (("obd_rpm", 800), ("obd_ect", 90.0), ("obd_load", 25.0), ("obd_stft1", 2.0),
                   ("obd_ltft1", 3.0), ("obd_o2_up", 0.45), ("adv_downstream_o2_v", 0.7)):
    # T-AUD-857 gates the C4 widget too: with no downstream sensor it is not rendered, so it cannot bypass the gate.
    if key == "adv_downstream_o2_v" and not any(n.key == key for n in at.number_input):
        continue
    at.number_input(key=key).set_value(value)
[b for b in at.button if b.label.startswith("\U0001f52c")][0].click()
at.run()
assert not at.exception, at.exception
gated_widget = any(n.key == "obd_o2_dn" for n in at.number_input)
sent = at.session_state["raw_payload"].get("obd", {}).get("downstream_o2_v")
if not gated_widget and sent is not None:
    print(f"REPRO D3 basic mode, no downstream sensor: gated widget hidden, payload obd.downstream_o2_v={sent} "
          "vs absent (FieldMap sections 1.6 and 12: downstream O2 only when downstream_o2_present)")
    sys.exit(0)
print("NOREPRO D3")
sys.exit(1)
