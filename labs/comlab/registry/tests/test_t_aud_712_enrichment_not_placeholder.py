"""T-AUD-712 (F-D2-4): production fault_enrichment never emits the fixed placeholder triple.

Under R2 Option (B):
- ``FaultEnrichment`` allows ``component_group=None`` and empty ``ui_remediation_steps=[]``
  (still enforcing ``max_length=8``).
- ``_translate_to_output`` emits ``component_group=None``, ``impacted_subsystems=[]``,
  and ``ui_remediation_steps=[]`` on winning-rule verdicts (preserving non-placeholder
  steps on ``NS-NO-RULE`` and ``OPTIMAL_HEALTH``).
- Fatal abort outputs keep their own ``"n/a — session aborted"`` enrichment.
- ``apps/ui/app.py`` skips rendering ``Component Group``, ``Impacted Subsystems``, and
  ``UI Remediation Steps`` when ``None`` or empty.
"""

from __future__ import annotations

import ast
from pathlib import Path

import pytest
from pydantic import ValidationError

from comlab.core.lab_pipeline_aggregator import LabPipelineAggregator
from comlab.schemas.ingestion import OrchestratorInboundRequest
from comlab.schemas.response import FaultEnrichment
from registry.integration_shim import (
    _NON_STARTER_NO_RULE_REMEDIATION,
    _translate_to_output,
)

_SID = "6f1c8a3e-2b4d-4c1e-9f0a-1b2c3d4e5f60"
_PLACEHOLDER_STEP = "See diagnostic verdict for next steps."
_UI_APP = Path(__file__).resolve().parents[4] / "apps" / "ui" / "app.py"


def _lean_request(
    *,
    sample_validity: str = "VALID",
    engine_warmed: bool = True,
) -> OrchestratorInboundRequest:
    return OrchestratorInboundRequest.model_validate(
        {
            "metadata": {
                "session_id": _SID,
                "vin_dna_string": "WVWZZZ1JZXW000001",
                "resolved_horizon": "HORIZON_ADAPTIVE",
                "cylinder_count": 4,
            },
            "gas_lab_output": {
                "chemical_state": "LEAN_MIXTURE",
                "gas_co": 0.3,
                "gas_hc": 80,
                "gas_co2": 14.8,
                "gas_o2": 0.4,
                "gas_nox": 50,
                "lambda_chem": 1.08,
                "sample_validity": sample_validity,
            },
            "obd_live_data": {
                "engine_warmed": engine_warmed,
                "total_trim_correction_delta": 23.0,
                "normalized_obd_lambda": 1.0,
                "ve_pct": 72.0,
                "ve_validity": "VALID",
                "rpm_state_bucket": "STABILIZED_IDLE",
                "trim_analytics_gate": "VALID",
                "o2_failure_mode": "NO_FAULT",
                "maf_status": "REAL_SENSOR_FEED",
                "map_status": "REAL_SENSOR_FEED",
            },
            "dtc_lab_output": {
                "active_mil": False,
                "mil_flashing": False,
                "confirmed_dtcs": [],
                "routing_tags": [],
                "historical_fault_context": "UNKNOWN",
                "freeze_frame": {
                    "calculated_load_pct": 25.0,
                    "engine_rpm": 800,
                    "coolant_temp_c": 90.0,
                    "short_term_ft1": 8.0,
                    "long_term_ft1": 15.0,
                    "manifold_pressure_kpa": 35.0,
                    "vehicle_speed_kmh": 0,
                    "ignition_advance_deg": 10.0,
                    "intake_air_temp_c": 30.0,
                    "maf_gps": 3.0,
                    "throttle_pos_pct": 12.0,
                    "fuel_system_status": "CL",
                },
            },
            "symptom_dna": {},
        }
    )


def test_production_lean_verdict_enrichment_is_not_placeholder() -> None:
    """Production aggregator lean verdict must not emit the fixed placeholder triple."""
    out = LabPipelineAggregator().process(_lean_request())
    v = out.diagnostic_verdict
    fe = out.fault_enrichment

    assert v.fault_code == "LC-001"
    assert fe.component_group != "engine"
    assert fe.ui_remediation_steps != [_PLACEHOLDER_STEP]
    assert fe.component_group is None
    assert fe.impacted_subsystems == []
    assert fe.ui_remediation_steps == []
    assert fe.mechanical_failure_mode


def test_shim_no_fault_and_non_starter_omit_engine_placeholder() -> None:
    """Non-winning shim branches omit 'engine' while keeping domain-specific step texts."""
    opt = _translate_to_output(None, {}, non_starter_gate=False, reads_healthy=True)["fault_enrichment"]
    assert opt["component_group"] is None
    assert opt["impacted_subsystems"] == []
    assert opt["ui_remediation_steps"] == ["Continue routine maintenance"]

    ns = _translate_to_output(None, {}, non_starter_gate=True)["fault_enrichment"]
    assert ns["component_group"] is None
    assert ns["impacted_subsystems"] == []
    assert ns["ui_remediation_steps"] == [_NON_STARTER_NO_RULE_REMEDIATION]


def test_fatal_abort_keeps_own_enrichment() -> None:
    """Fatal abort path retains its explicit session-aborted enrichment."""
    out = LabPipelineAggregator().process(_lean_request(engine_warmed=False))
    assert out.execution_meta.degradation_mode == "FATAL_INCOMPLETE"
    assert out.fault_enrichment.component_group == "n/a — session aborted"
    assert out.fault_enrichment.impacted_subsystems == []
    assert len(out.fault_enrichment.ui_remediation_steps) == 1


def test_fault_enrichment_schema_allows_empty_and_keeps_max_length() -> None:
    """FaultEnrichment defaults to None/[] and preserves max_length=8."""
    fe = FaultEnrichment(mechanical_failure_mode="Lean mixture")
    assert fe.component_group is None
    assert fe.impacted_subsystems == []
    assert fe.ui_remediation_steps == []

    with pytest.raises(ValidationError):
        FaultEnrichment(
            mechanical_failure_mode="Lean mixture",
            ui_remediation_steps=[f"Step {i}" for i in range(9)],
        )


def test_ui_enrichment_expander_guards_empty_fields() -> None:
    """apps/ui/app.py guards Component Group, Impacted Subsystems, and UI Remediation Steps."""
    src = _UI_APP.read_text(encoding="utf-8")
    tree = ast.parse(src)

    enrichment_with: ast.With | None = None
    for node in ast.walk(tree):
        if isinstance(node, ast.With):
            for item in node.items:
                seg = ast.get_source_segment(src, item.context_expr) or ""
                if "Knowledge Graph Enrichment" in seg:
                    enrichment_with = node
                    break

    assert enrichment_with is not None, "Knowledge Graph Enrichment expander not found"

    guarded: dict[str, str] = {}
    for stmt in enrichment_with.body:
        if isinstance(stmt, ast.If):
            test_src = ast.get_source_segment(src, stmt.test) or ""
            body_src = "\n".join(ast.get_source_segment(src, s) or "" for s in stmt.body)
            guarded[test_src] = body_src

    assert "enrichment.component_group" in guarded
    assert "Component Group" in guarded["enrichment.component_group"]
    assert "enrichment.impacted_subsystems" in guarded
    assert "Impacted Subsystems" in guarded["enrichment.impacted_subsystems"]
    assert "enrichment.ui_remediation_steps" in guarded
    assert "UI Remediation Steps" in guarded["enrichment.ui_remediation_steps"]
