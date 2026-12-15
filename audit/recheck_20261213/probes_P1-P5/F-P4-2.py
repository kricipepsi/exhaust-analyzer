"""T-AUD-668 F-P4-2: delete the unmapped-tag guard of the REG-V2 discriminator (`_discriminator_families`); does the
comlab suite notice? Also: does any comlab test pass a tag that the discriminator table does not map?"""
import importlib.util
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("p4_runner", HERE / "F-P4-1.py")
runner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(runner)

print(runner.mutate("F-P4-2", "labs/comlab", "comlab/core/fault_atlas_router.py",
                    "if (mapping := table.get(tag)) is not None}",
                    "if (mapping := table.get(tag)) is not None or True}",
                    "comlab.core.fault_atlas_router", ["tests"], runner.COMLAB_SIBLINGS))
g = subprocess.run(["git", "grep", "-n", "INJECTOR_HISTORY", "--", "labs/comlab/tests"], cwd=runner.REPO,
                   capture_output=True, text=True).stdout.splitlines()
print(f"comlab tests naming INJECTOR_HISTORY (a DTCLab tag the table does not map): {len(g)}")
