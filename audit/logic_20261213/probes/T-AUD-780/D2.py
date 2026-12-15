"""T-AUD-780 D2: with GASLab ticked and OBDLab unticked, the Advanced expander still takes OBD-channel values
that build_diagnose_payload then drops."""
import sys
from pathlib import Path

ROOT = Path.cwd()
sys.path.insert(0, str(ROOT / "apps/ui"))
from streamlit.testing.v1 import AppTest  # noqa: E402

at = AppTest.from_file(str(ROOT / "apps/ui/app.py"), default_timeout=120)
at.run()
for box in at.checkbox:
    if box.label in ("OBDLab", "DTCLab"):
        box.uncheck()
at.run()
for key, value in (("gas_co", 0.5), ("gas_hc", 100), ("gas_co2", 14.5), ("gas_o2", 0.5), ("gas_nox", 50),
                   ("gas_lambda", 1.0), ("adv_stft_idle_pct", 15.0)):
    if key == "adv_stft_idle_pct" and not any(n.key == key for n in at.number_input):
        continue  # B89: after the fix the OBD widget is absent with OBDLab unticked; absent is the NOREPRO state
    at.number_input(key=key).set_value(value)
[b for b in at.button if b.label.startswith("\U0001f52c")][0].click()
at.run()
assert not at.exception, at.exception
payload = at.session_state["raw_payload"]
shown = any(n.key == "adv_stft_idle_pct" for n in at.number_input)
sent = "stft_idle_pct" in payload.get("obd", {})
if shown and not sent:
    print(f"REPRO D2 widget adv_stft_idle_pct shown and set to 15.0, payload keys {sorted(payload)} carry no "
          "stft_idle_pct vs a field shown only when its channel is sent (FieldMap section 1.2)")
    sys.exit(0)
print("NOREPRO D2")
sys.exit(1)
