"""T-AUD-1281: a ticked coolant block test withholds NF-001 and names the sign.

Clean gas with gas_lab_output.block_test_passed is True must not certify NF-001 (0.93), must return
severity NOT_ASSESSED, and must name the block test sign within the 140-character headline limit.
Tags: NEW fails on BASE; PIN passes on BASE and after.
"""

from __future__ import annotations

from types import SimpleNamespace

import pytest

import registry.integration_shim as shim
from comlab.core.lab_pipeline_aggregator import LabPipelineAggregator
from comlab.schemas.ingestion import OrchestratorInboundRequest
from registry.integration_shim import RegistryV2Router

_SID = "7a1d8b2e-1281-4c1e-9f0a-1b2c3d4e5f60"
_EXPECTED_SIGN = "a positive block test (combustion gases in the coolant)"


def _router_payload(
    *,
    vin_confidence: str = "PARTIAL",
    chemical_state: str = "NORMAL_OPERATION",
    gas_hc: float = 15.0,
    gas_co: float = 0.05,
    gas_co2: float = 15.2,
    gas_o2: float = 0.2,
    block_test_passed: object | None = None,
) -> dict:
    gas: dict[str, object] = {
        "chemical_state": chemical_state,
        "sample_validity": "VALID",
        "gas_hc": gas_hc,
        "gas_co": gas_co,
        "gas_co2": gas_co2,
        "gas_o2": gas_o2,
        "gas_nox": 20.0,
        "lambda_chem": 1.0,
    }
    if block_test_passed is not None:
        gas["block_test_passed"] = block_test_passed
    return {
        "metadata": {"vin_confidence": vin_confidence},
        "gas_lab_output": gas,
        "obd_live_data": {
            "normalized_obd_lambda": 1.0,
            "shrtft1": 0.0,
            "longft1": 0.0,
            "coolant_temp_c": 90.0,
            "trim_analytics_gate": "VALID",
            "fuel_system_status": "CL",
        },
        "dtc_lab_output": {
            "confirmed_dtcs": [],
            "pending_dtcs": [],
            "permanent_dtcs": [],
            "active_mil": False,
        },
    }


def _full_request(*, vin_confidence: str = "HIGH", block_test_passed: bool = False) -> OrchestratorInboundRequest:
    return OrchestratorInboundRequest.model_validate(
        {
            "metadata": {
                "session_id": _SID,
                "vin_dna_string": "WVWZZZ1JZXW000001",
                "resolved_horizon": "HORIZON_MODERN",
                "vin_confidence": vin_confidence,
                "cylinder_count": 4,
            },
            "gas_lab_output": {
                "chemical_state": "NORMAL_OPERATION",
                "gas_co": 0.05,
                "gas_hc": 15.0,
                "gas_co2": 15.2,
                "gas_o2": 0.2,
                "gas_nox": 20.0,
                "lambda_chem": 1.0,
                "sample_validity": "VALID",
                "block_test_passed": block_test_passed,
            },
            "obd_live_data": {
                "engine_warmed": True,
                "total_trim_correction_delta": 0.0,
                "shrtft1": 0.0,
                "longft1": 0.0,
                "coolant_temp_c": 90.0,
                "normalized_obd_lambda": 1.0,
                "rpm_state_bucket": "STABILIZED_IDLE",
                "trim_analytics_gate": "VALID",
                "fuel_system_status": "CL",
            },
            "dtc_lab_output": {
                "confirmed_dtcs": [],
                "pending_dtcs": [],
                "permanent_dtcs": [],
                "active_mil": False,
                "mil_flashing": False,
                "routing_tags": [],
                "historical_fault_context": "UNKNOWN",
                "freeze_frame": {
                    "calculated_load_pct": 20.0,
                    "engine_rpm": 800,
                    "coolant_temp_c": 90.0,
                    "short_term_ft1": 0.0,
                    "long_term_ft1": 0.0,
                    "manifold_pressure_kpa": 32.0,
                    "vehicle_speed_kmh": 0,
                    "ignition_advance_deg": 12.0,
                    "intake_air_temp_c": 25.0,
                    "maf_gps": 2.5,
                    "throttle_pos_pct": 5.0,
                    "fuel_system_status": "CL",
                },
            },
            "symptom_dna": {},
        }
    )


@pytest.fixture(scope="module")
def router() -> RegistryV2Router:
    return RegistryV2Router()


@pytest.mark.parametrize("vin_confidence", ["PARTIAL", "HIGH"], ids=["part_decode", "full_decode"])
def test_ticked_block_test_withholds_nf001_router(router: RegistryV2Router, vin_confidence: str) -> None:
    """NEW: ticked block test on clean gas with PART and FULL decode payloads withholds NF-001 and names sign."""
    out, diag = router.route_case_with_diagnostics(
        _router_payload(vin_confidence=vin_confidence, block_test_passed=True)
    )
    verdict = out["diagnostic_verdict"]
    assert verdict["fault_code"] != "NF-001"
    assert out["performance_analytics"]["severity_level"] == "NOT_ASSESSED"
    assert _EXPECTED_SIGN in verdict["display_headline"]
    assert len(verdict["display_headline"]) <= 140
    nf_pruned = [p for p in diag["pruned_rules"] if p["rule_id"] == "NF-001"]
    assert len(nf_pruned) == 1
    assert nf_pruned[0]["prune_reason"] == "family_gate"


@pytest.mark.parametrize("vin_confidence", ["PARTIAL", "HIGH"], ids=["part_decode", "full_decode"])
def test_ticked_block_test_withholds_nf001_aggregator(vin_confidence: str) -> None:
    """NEW: ticked block test survives GasLabPayload validation and withholds NF-001 end to end."""
    result = LabPipelineAggregator().process(
        _full_request(vin_confidence=vin_confidence, block_test_passed=True)
    )
    verdict = result.diagnostic_verdict
    assert verdict.fault_code != "NF-001"
    assert result.performance_analytics.severity_level == "NOT_ASSESSED"
    assert shim._BLOCK_TEST_SIGN == _EXPECTED_SIGN
    assert _EXPECTED_SIGN in verdict.display_headline
    assert len(verdict.display_headline) <= 140


def test_block_test_positive_strict_bool_and_object_or_dict() -> None:
    """NEW: _block_test_positive reads dict key or object attribute and accepts only literal True."""
    assert shim._block_test_positive({"gas_lab_output": {"block_test_passed": True}}) is True
    assert shim._block_test_positive({"gas_lab_output": SimpleNamespace(block_test_passed=True)}) is True
    assert shim._block_test_positive({"gas_lab_output": SimpleNamespace(block_test_passed=False)}) is False
    assert shim._block_test_positive({"gas_lab_output": SimpleNamespace(block_test_passed=1)}) is False
    assert shim._block_test_positive({"gas_lab_output": {"block_test_passed": 1}}) is False
    assert shim._block_test_positive({"gas_lab_output": {"block_test_passed": "true"}}) is False
    assert shim._block_test_positive({"gas_lab_output": {"block_test_passed": False}}) is False
    assert shim._block_test_positive({"gas_lab_output": None}) is False
    assert shim._block_test_positive({}) is False


@pytest.mark.parametrize("block_test_passed", [None, False, 1, "true"], ids=["absent", "false", "int_1", "str_true"])
def test_unticked_or_non_bool_block_test_keeps_nf001(
    router: RegistryV2Router, block_test_passed: object | None
) -> None:
    """PIN: unticked, absent, or non-bool block_test_passed keeps NF-001 at 0.93."""
    out = router.route_case(_router_payload(block_test_passed=block_test_passed))
    verdict = out["diagnostic_verdict"]
    assert verdict["fault_code"] == "NF-001"
    assert verdict["confidence_score"] == pytest.approx(0.93)


def test_unticked_block_test_keeps_nf001_aggregator() -> None:
    """PIN: unticked block test through LabPipelineAggregator keeps NF-001 at 0.93."""
    result = LabPipelineAggregator().process(_full_request(block_test_passed=False))
    verdict = result.diagnostic_verdict
    assert verdict.fault_code == "NF-001"
    assert verdict.confidence_score == pytest.approx(0.93)


@pytest.mark.parametrize(
    ("gas_o2", "expected_code", "expected_score"),
    [
        (0.2, "MW-003", 0.90),
        (3.0, "MF-001", 0.951),
    ],
    ids=["coolant_only_mw003", "coolant_plus_o2_mf001"],
)
def test_ticked_block_test_hc250_co2_11_8_keeps_present_verdict(
    router: RegistryV2Router, gas_o2: float, expected_code: str, expected_score: float
) -> None:
    """PIN: ticked block test with HC 250, CO2 11.8 keeps its present verdict (T-AUD-1159 owns that case)."""
    out = router.route_case(
        _router_payload(
            chemical_state="COOLANT_LEAK_INTERNAL",
            gas_hc=250.0,
            gas_co2=11.8,
            gas_o2=gas_o2,
            block_test_passed=True,
        )
    )
    verdict = out["diagnostic_verdict"]
    assert verdict["fault_code"] == expected_code
    assert verdict["confidence_score"] == pytest.approx(expected_score)
