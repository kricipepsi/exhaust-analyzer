"""T-AUD-668 F-P4-8: drop the low-idle HC/NOx gas fields from the UI payload (`val is not None` -> `val is None`, the
P4 #0011 shape); do the UI tests fail on an assertion or by a crash (KeyError)?"""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("p4_runner", HERE / "F-P4-1.py")
runner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(runner)

OLD = ('        for field in ("hc", "nox"):\n'
       '            val = widgets.get(f"gas_{field}")\n'
       '            if val is not None and str(val).strip() != "":')
print(runner.mutate("F-P4-8", "apps/ui", "ui_payload.py", OLD, OLD.replace("val is not None", "val is None"),
                    "ui_payload", ["tests"]))
