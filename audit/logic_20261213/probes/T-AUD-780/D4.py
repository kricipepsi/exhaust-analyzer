"""T-AUD-780 D4: deleting Mode $06 row #1 keeps row #1 and drops row #2 (widget keys follow the list index)."""
import sys
from pathlib import Path

ROOT = Path.cwd()
sys.path.insert(0, str(ROOT / "apps/ui"))
from streamlit.testing.v1 import AppTest  # noqa: E402

at = AppTest.from_file(str(ROOT / "apps/ui/app.py"), default_timeout=120)
at.run()
for _ in range(2):
    [b for b in at.button if b.label.startswith("➕")][0].click()
    at.run()
at.text_input(key="mon_id_0").input("MID_01_TID_01")
at.number_input(key="mon_margin_0").set_value(-20.0)
at.text_input(key="mon_id_1").input("MID_21_TID_01")
at.number_input(key="mon_margin_1").set_value(30.0)
at.run()
at.button(key="mon_del_0").click()
at.run()
at.run()
assert not at.exception, at.exception
left = list(at.session_state["monitors"])
expected = [{"monitor_id": "MID_21_TID_01", "margin_pct": 30.0}]
if left != expected:
    print(f"REPRO D4 after deleting row #1 the rows are {left} vs {expected}")
    sys.exit(0)
print("NOREPRO D4")
sys.exit(1)
