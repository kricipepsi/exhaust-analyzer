"""T-AUD-668 F-P4-5: invert the UI "DTC Memory Status" -> codes_cleared mapping (apps/ui/ui_payload.py);
does the UI suite notice?"""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("p4_runner", HERE / "F-P4-1.py")
runner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(runner)

print(runner.mutate("F-P4-5", "apps/ui", "ui_payload.py",
                    'if dtc_mem_status == "Recently cleared (<50 mi)":',
                    'if dtc_mem_status != "Recently cleared (<50 mi)":',
                    "ui_payload", ["tests"]))
