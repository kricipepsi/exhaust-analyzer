"""T-V3-3C family-aware abstain margin tests."""

from __future__ import annotations

from typing import Any
from uuid import uuid4

from comlab.analytics.power_loss_analytics import PowerLossAnalytics
from comlab.core.fault_atlas_kg import FaultAtlasKG
from comlab.core.fault_atlas_router import FaultAtlasRouter
from tests.unit.test_fault_atlas_router import _make_request, _sanitized


def _mock_v2_output(is_fault: bool, code: str, score: float) -> dict[str, Any]:
    """Helper to build a mock v2_output payload dict."""
    return {
        "session_id": uuid4(),
        "execution_meta": {
            "resolved_horizon": "HORIZON_MODERN",
            "degradation_mode": "FULL_FUSION",
            "processing_confidence_rating": "DEGRADED_ASSURANCE" if score < 0.70 else "HIGH_ASSURANCE",
            "vin_confidence": "HIGH",
            "lab_routing_directive": {
                "suppress_gaslab": False,
                "suppress_obd_live_pids": False,
                "suppress_mode06_ui": False,
                "cold_start_mode": False,
                "reasons": []
            }
        },
        "diagnostic_verdict": {
            "is_fault_detected": is_fault,
            "fault_code": code,
            "fault_name": "Mock Fault" if is_fault else "no_fault_detected",
            "fault_family": "catalyst_failure" if is_fault else "no_fault",
            "display_headline": "Mock Headline",
            "confidence_score": score,
            "actionable_remediation": "Inspect",
            "differential_siblings": [],
        },
        "performance_analytics": {
            "kinetic_power_loss_pct": 0.0,
            "catalyst_efficiency_index_pct": 0.0,
            "lambda_perception_delta": 0.0,
            "o2_sensor_bias_verdict": "NORMAL",
            "severity_level": "OPTIMAL_HEALTH",
        },
        "fault_enrichment": {
            "component_group": "engine",
            "impacted_subsystems": [],
            "mechanical_failure_mode": "None",
            "ui_remediation_steps": ["Inspect"],
            "editor_severity_hint": None,
        },
        "user_input_echo_audit": {
            "submitted_at": "2026-07-01T12:00:00Z",
            "groups": []
        }
    }


def test_v2_family_aware_margin(monkeypatch, registry_path):
    """V2 path: margin is computed against the first rule with a different family."""
    router = FaultAtlasRouter(str(registry_path), FaultAtlasKG(), PowerLossAnalytics(), use_v2_registry=True, enable_delta_v2=False)
    
    mock_out = _mock_v2_output(True, "ERR-CF-001", 0.85)
    
    # CASE 1: Top sibling is same family (catalyst_failure) and within margin.
    # Different family rule (ERR-IGN-001) is outside margin (0.70).
    # We should NOT abstain.
    mock_diagnostics = {
        "scored_rules": [
            {"rule_id": "ERR-CF-001", "fault_family": "catalyst_failure", "score": 0.85},
            {"rule_id": "ERR-CF-002", "fault_family": "catalyst_failure", "score": 0.83},
            {"rule_id": "ERR-IGN-001", "fault_family": "ignition_fault", "score": 0.70},
        ],
        "pruned_rules": [],
        "winner_rule_id": "ERR-CF-001"
    }
    
    monkeypatch.setattr(
        "registry.integration_shim.route_case_with_diagnostics",
        lambda payload: (mock_out, mock_diagnostics)
    )
    
    req = _make_request()
    res = router.route(_sanitized(req))
    
    assert res.diagnostic_verdict.abstained is False
    assert res.diagnostic_verdict.abstain_reason is None

    # CASE 2: Different family rule is within margin (ERR-IGN-001 at 0.84 vs 0.85; ABSTAIN_MARGIN=0.02 per T-V3-3D).
    # We should abstain.
    mock_diagnostics_2 = {
        "scored_rules": [
            {"rule_id": "ERR-CF-001", "fault_family": "catalyst_failure", "score": 0.85},
            {"rule_id": "ERR-CF-002", "fault_family": "catalyst_failure", "score": 0.83},
            {"rule_id": "ERR-IGN-001", "fault_family": "ignition_fault", "score": 0.84},
        ],
        "pruned_rules": [],
        "winner_rule_id": "ERR-CF-001"
    }
    monkeypatch.setattr(
        "registry.integration_shim.route_case_with_diagnostics",
        lambda payload: (mock_out, mock_diagnostics_2)
    )
    res_2 = router.route(_sanitized(req))
    assert res_2.diagnostic_verdict.abstained is True
    assert res_2.diagnostic_verdict.abstain_reason == "margin"
