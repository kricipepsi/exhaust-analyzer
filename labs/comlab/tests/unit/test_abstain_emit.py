"""T-V3-3B verdict abstain tests."""

from __future__ import annotations

from typing import Any
from uuid import uuid4

from comlab.analytics.power_loss_analytics import PowerLossAnalytics
from comlab.core.fault_atlas_kg import FaultAtlasKG
from comlab.core.fault_atlas_router import FaultAtlasRouter
from tests.unit.test_fault_atlas_router import _make_request, _sanitized


# ---------------------------------------------------------------------------
# V1 Path Tests
# ---------------------------------------------------------------------------


# ---------------------------------------------------------------------------
# V2 Path Tests
# ---------------------------------------------------------------------------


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


def test_v2_abstain_floor(monkeypatch, registry_path):
    """V2 path: winner_score < 0.80 abstains with 'floor'."""
    router = FaultAtlasRouter(str(registry_path), FaultAtlasKG(), PowerLossAnalytics(), use_v2_registry=True, enable_delta_v2=False)
    
    mock_out = _mock_v2_output(True, "ERR-CF-001", 0.75)
    mock_diagnostics = {
        "scored_rules": [
            {"rule_id": "ERR-CF-001", "fault_family": "catalyst_failure", "score": 0.75}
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
    
    assert res.diagnostic_verdict.is_fault_detected is True
    assert res.diagnostic_verdict.abstained is True
    assert res.diagnostic_verdict.abstain_reason == "floor"
    assert res.diagnostic_verdict.fault_code == "ERR-CF-001"


def test_v2_abstain_margin(monkeypatch, registry_path):
    """V2 path: margin <= ABSTAIN_MARGIN (0.02, T-V3-3D) abstains with 'margin'."""
    router = FaultAtlasRouter(str(registry_path), FaultAtlasKG(), PowerLossAnalytics(), use_v2_registry=True, enable_delta_v2=False)
    
    mock_out = _mock_v2_output(True, "ERR-CF-001", 0.85)
    mock_diagnostics = {
        "scored_rules": [
            {"rule_id": "ERR-CF-001", "fault_family": "catalyst_failure", "score": 0.85},
            {"rule_id": "ERR-IGN-001", "fault_family": "ignition_fault", "score": 0.84},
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
    
    assert res.diagnostic_verdict.is_fault_detected is True
    assert res.diagnostic_verdict.abstained is True
    assert res.diagnostic_verdict.abstain_reason == "margin"
    assert res.diagnostic_verdict.fault_code == "ERR-CF-001"
    # Verify siblings are present
    assert len(res.diagnostic_verdict.differential_siblings) >= 1
    assert any(sib.fault_id == "ERR-IGN-001" for sib in res.diagnostic_verdict.differential_siblings)


def test_v2_no_abstain(monkeypatch, registry_path):
    """V2 path: winner_score >= 0.80 and margin > ABSTAIN_MARGIN (0.02) does not abstain."""
    router = FaultAtlasRouter(str(registry_path), FaultAtlasKG(), PowerLossAnalytics(), use_v2_registry=True, enable_delta_v2=False)
    
    mock_out = _mock_v2_output(True, "ERR-CF-001", 0.85)
    mock_diagnostics = {
        "scored_rules": [
            {"rule_id": "ERR-CF-001", "fault_family": "catalyst_failure", "score": 0.85},
            {"rule_id": "ERR-IGN-001", "fault_family": "ignition_fault", "score": 0.75},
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
    
    assert res.diagnostic_verdict.is_fault_detected is True
    assert res.diagnostic_verdict.abstained is False
    assert res.diagnostic_verdict.abstain_reason is None


def test_v2_healthy_no_abstain(monkeypatch, registry_path):
    """V2 path: no rule fired (not even NF-001/NF-002): no fault, abstained no_rule (T-COMA-6)."""
    router = FaultAtlasRouter(str(registry_path), FaultAtlasKG(), PowerLossAnalytics(), use_v2_registry=True, enable_delta_v2=False)
    
    mock_out = _mock_v2_output(False, "OPTIMAL_HEALTH", 0.0)
    mock_diagnostics = {
        "scored_rules": [],
        "pruned_rules": [],
        "winner_rule_id": "__NONE__"
    }
    
    monkeypatch.setattr(
        "registry.integration_shim.route_case_with_diagnostics",
        lambda payload: (mock_out, mock_diagnostics)
    )
    
    req = _make_request()
    res = router.route(_sanitized(req))
    
    assert res.diagnostic_verdict.is_fault_detected is False
    assert res.diagnostic_verdict.abstained is True
    assert res.diagnostic_verdict.abstain_reason == "no_rule"
