"""T-AUD-668 F-P4-4: delete the collision rule's 14-16 % triangle arm (RICH_MISFIRE) in gaslab rule_engine.py;
does the gaslab suite notice?"""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("p4_runner", HERE / "F-P4-1.py")
runner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(runner)

ARM = ('        if volumetric_sum <= collision.get("triangle_sum_threshold", 16.0):  # wiki: GAS_WIKI §8.5 — CO dominates\n'
       "            return ChemicalSignature.RICH_MISFIRE, validity")
print(runner.mutate("F-P4-4", "labs/gaslab", "gaslab/rule_engine.py", ARM, "        pass  # mutant: arm deleted",
                    "gaslab.rule_engine", ["tests"], ("harness",)))
