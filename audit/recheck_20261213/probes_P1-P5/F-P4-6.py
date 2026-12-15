"""T-AUD-668 F-P4-6: raise the REG-V2 discriminator lift cap from 1.0 to 5.0; does a comlab test fail on an
assertion, or only by a crash?"""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("p4_runner", HERE / "F-P4-1.py")
runner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(runner)

print(runner.mutate("F-P4-6", "labs/comlab", "comlab/core/fault_atlas_router.py",
                    "boosted = min(old_score + self._discriminator_weight, 1.0)",
                    "boosted = min(old_score + self._discriminator_weight, 5.0)",
                    "comlab.core.fault_atlas_router", ["tests"], runner.COMLAB_SIBLINGS))
