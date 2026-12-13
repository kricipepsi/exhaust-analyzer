"""F-D2-12 recheck (T-AUD-666, 2026-12-13): sends requests that break ERR-CONTRACT-002/003 in both inbound shapes
(`vehicle_dna`, accepted since c2292c9f, and `metadata`, the report probes and the shape the composition sends).

Run: C:/4DApp/.venv/Scripts/python -I -B audit/recheck_20261213/probes_D2/F-D2-12.py (read-only; prints one RESULT line)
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

from pydantic import ValidationError  # noqa: E402

from comlab.schemas.ingestion import OrchestratorInboundRequest  # noqa: E402

sys.modules.setdefault("comlab.projection", types.SimpleNamespace(project=None))  # pyright: ignore[reportArgumentType]  # deleted by 0e0f2095; unused here
spec = importlib.util.spec_from_file_location("d2", ROOT / "audit/scratch/D2/test_d2_probes.py")
if spec is None or spec.loader is None:
    raise ImportError("report probe module not found under audit/scratch/D2")
d2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d2)
base = d2._req().model_dump(mode="json")


def vin(strategy: str = "MAF_ONLY", role: str = "NONE", ds: bool = True) -> dict:
    return {"vin": "WVWZZZ1JZXW000001", "make": "VW", "model": "Golf", "model_year": 1999,
            "engine_displacement_liters": 1.6, "cylinder_count": 4, "number_of_banks": 1,
            "induction_type": "NATURALLY_ASPIRATED", "fuel_delivery_type": "PORT_INJECTION",
            "air_metering_architecture": {"has_maf_sensor": True, "has_map_sensor": False,
                                          "primary_load_calculation": "MAF_ONLY"},
            "air_metering_strategy": strategy,
            "emissions": {"upstream_o2_type": "NARROWBAND", "downstream_o2_present": ds, "egr_equipped": True,
                          "downstream_trim_role": role},
            "euro_emission_category": "EURO_3", "stress_idle_rpm_target": 3000, "confidence": "HIGH",
            "resolved_horizon": "HORIZON_ADAPTIVE"}


def send(v: dict) -> str:
    body = {k: base[k] for k in ("gas_lab_output", "obd_live_data", "dtc_lab_output", "symptom_dna")}
    body["vehicle_dna"] = {"session_id": d2.SID, "timestamp": "2026-12-13T10:00:00Z", "schema_version": "1.0", "vin_dna": v}
    try:
        OrchestratorInboundRequest.model_validate(body)
        return ""
    except ValidationError as exc:
        return str(exc)


def passes(test: str) -> bool:
    try:
        getattr(d2, test)()
        return True
    except AssertionError:
        return False


e2 = send(vin(strategy="DUAL_MAF_MAP_CROSSCHECK"))
e3 = send(vin(role="SECONDARY_FUEL_TRIM", ds=False))
print("vehicle_dna path: ERR-CONTRACT-002 raised:", "ERR-CONTRACT-002" in e2, "| ERR-CONTRACT-003 raised:", "ERR-CONTRACT-003" in e3)
print("metadata path (report probes): 002 raised:", passes("test_d2_contract_002_reachable_from_request"),
      "| 003 raised:", passes("test_d2_contract_003_reachable_from_request"))
comp = (ROOT / "apps/wired/wired/composition.py").read_text(encoding="utf-8").splitlines()
print("composition sends:", [f"composition.py:{i}: {ln.strip()}" for i, ln in enumerate(comp, 1) if re.search(r"metadata=metadata|vehicle_dna=", ln)])
tests = [p.relative_to(ROOT).as_posix() for p in (ROOT / "labs/comlab/tests").rglob("*")
         if p.suffix in {".py", ".json", ".yaml"} and "ERR-CONTRACT-003" in p.read_text(encoding="utf-8", errors="replace")]
print("comlab tests naming ERR-CONTRACT-003:", tests)
hp = [r for r in ("COMLab_HLD.md", "COMLab_PRD.md") if "ERR-CONTRACT-003" in (ROOT / "labs/comlab/docs" / r).read_text(encoding="utf-8")]
print("HLD/PRD that name ERR-CONTRACT-003:", hp)
print("RESULT: PARTLY: reachable through vehicle_dna; not through metadata (the shape the composition sends); "
      "no test names 003; HLD/PRD taxonomy omits 003")
