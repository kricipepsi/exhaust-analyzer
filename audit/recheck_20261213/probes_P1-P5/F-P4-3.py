"""T-AUD-668 F-P4-3: turn the catalyst two-speed weak-delta AND into OR (gaslab resolution.py); does the gaslab suite notice?"""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("p4_runner", HERE / "F-P4-1.py")
runner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(runner)

print(runner.mutate("F-P4-3", "labs/gaslab", "gaslab/resolution.py",
                    "has_weak_delta = idle_is_weak and high_is_working",
                    "has_weak_delta = (idle_is_weak or high_is_working)",
                    "gaslab.resolution", ["tests"], ("harness",)))
