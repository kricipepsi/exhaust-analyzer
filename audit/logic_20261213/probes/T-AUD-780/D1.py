"""T-AUD-780 D1: the GASLab High Idle grid has no measured-lambda widget (FieldMap section 6 lists 6 fields)."""
import sys
from pathlib import Path

ROOT = Path.cwd()
sys.path.insert(0, str(ROOT / "apps/ui"))
from streamlit.testing.v1 import AppTest  # noqa: E402

at = AppTest.from_file(str(ROOT / "apps/ui/app.py"), default_timeout=120)
at.run()
assert not at.exception, at.exception
high = sorted(n.key for n in at.number_input if n.key and n.key.startswith("gas_") and n.key.endswith("_high"))
if len(high) < 6 and "gas_lambda_high" not in high:
    print(f"REPRO D1 high-idle gas widgets {len(high)} {high}, no 'gas_lambda_high' widget although "
          f"GAS_WIDGET_KEYS (app.py:297) keeps it vs 6 fields incl. measured lambda (FieldMap section 6)")
    sys.exit(0)
print("NOREPRO D1")
sys.exit(1)
