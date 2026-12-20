"""F-D2-4 recheck (T-AUD-666, 2026-12-13): re-runs the report probe test_d2_default_path_runs_stage_c_and_d.

Run: C:/4DApp/.venv/Scripts/python -I -B audit/recheck_20261213/probes_D2/F-D2-4.py (read-only; prints one RESULT line)
"""
from __future__ import annotations

import importlib.util
import re
import sys
import types
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "labs/comlab"))
sys.stdout.reconfigure(encoding="utf-8")  # pyright: ignore[reportAttributeAccessIssue]

sys.modules.setdefault("comlab.projection", types.SimpleNamespace(project=None))  # pyright: ignore[reportArgumentType]  # deleted by 0e0f2095; unused here
spec = importlib.util.spec_from_file_location("d2", ROOT / "audit/scratch/D2/test_d2_probes.py")
if spec is None or spec.loader is None:
    raise ImportError("report probe module not found under audit/scratch/D2")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
# T-AUD-1039 re-cut: since T-AUD-712 (option B) an unknown field is empty (None / []), which is honest; the defect is
# the fixed placeholder triple (component_group "engine", the "See diagnostic verdict" step) or a 0.0 power loss.
out = mod.LabPipelineAggregator().process(mod._req(chem="LEAN_MIXTURE", gas_kw={"lambda_chem": 1.08},
                                                   dtc_kw={"freeze_frame": mod._ff(long_term_ft1=15.0, short_term_ft1=8.0)},
                                                   obd_kw={"total_trim_correction_delta": 23.0}))
fe, pa = out.fault_enrichment, out.performance_analytics
print("enrichment:", fe.component_group, fe.impacted_subsystems, fe.ui_remediation_steps)
print("power_loss:", pa.kinetic_power_loss_pct)
ok = (fe.component_group != "engine"
      and not any("See diagnostic verdict" in s for s in fe.ui_remediation_steps)
      and pa.kinetic_power_loss_pct != 0.0)
shim = (ROOT / "labs/comlab/registry/integration_shim.py").read_text(encoding="utf-8").splitlines()
for i, ln in enumerate(shim, 1):
    if re.search(r'"kinetic_power_loss_pct": 0\.0|"component_group": "engine"|See diagnostic verdict for next steps', ln):
        print(f"labs/comlab/registry/integration_shim.py:{i}: {ln.strip()}")
router = (ROOT / "labs/comlab/comlab/core/fault_atlas_router.py").read_text(encoding="utf-8")
print("router calls a self._analytics method:", bool(re.search(r"self\._analytics\.\w+\(", router)))
print("RESULT:", "defect gone" if ok else "defect reproduces (engine / placeholder step / 0.0 power loss)")
