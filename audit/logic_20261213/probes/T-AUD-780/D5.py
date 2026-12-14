"""T-AUD-780 D5: with the DNA / VIN box unticked the Primary Symptom widgets are not rendered."""
import sys
from pathlib import Path

ROOT = Path.cwd()
sys.path.insert(0, str(ROOT / "apps/ui"))
from streamlit.testing.v1 import AppTest  # noqa: E402

at = AppTest.from_file(str(ROOT / "apps/ui/app.py"), default_timeout=120)
at.run()
for box in at.checkbox:
    if box.label == "DNA / VIN":
        box.uncheck()
at.run()
assert not at.exception, at.exception
labels = [s.label for s in at.selectbox]
if "Primary symptom (Tier 1)" not in labels:
    print("REPRO D5 DNA / VIN unticked: no 'Primary symptom (Tier 1)' widget vs shown always "
          "(FieldMap section 4.4 'always'; CHARTER B1)")
    sys.exit(0)
print("NOREPRO D5")
sys.exit(1)
