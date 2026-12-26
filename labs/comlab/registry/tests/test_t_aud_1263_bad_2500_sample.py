"""T-AUD-1263: a bad 2500 rpm gas sample withholds NF-001 and names the sample.

Clean idle gas with high-idle HC above NF-001's hc limit, CO above its co limit, or
lambda outside its obd_lambda window must not certify NF-001 (0.93) and must name the
2500 rpm sample within the 140-character headline ceiling.
Tags: NEW fails on BASE; PIN passes on BASE and after.
"""

from __future__ import annotations

import pytest

from registry.integration_shim import RegistryV2Router


def _clean_payload(**gas_extra: object) -> dict[str, object]:
    gas: dict[str, object] = {
        "chemical_state": "NORMAL_OPERATION",
        "sample_validity": "VALID",
        "gas_hc": 15.0,
        "gas_co": 0.05,
        "gas_co2": 15.2,
        "gas_o2": 0.2,
        "gas_nox": 20.0,
        "lambda_chem": 1.0,
    }
    gas.update(gas_extra)
    return {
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


@pytest.fixture(scope="module")
def router() -> RegistryV2Router:
    return RegistryV2Router()


@pytest.mark.parametrize(
    ("gas_extra", "expected_sign"),
    [
        ({"high_idle_hc": 200}, "a 2500 rpm sample of HC 200 ppm"),
        ({"high_idle_co": 0.8}, "a 2500 rpm sample of CO 0.8 %"),
        ({"high_idle_lambda": 1.10}, "a 2500 rpm lambda of 1.1"),
        ({"high_idle_lambda": 0.90}, "a 2500 rpm lambda of 0.9"),
    ],
    ids=["hc_200", "co_0_8", "lambda_1_10", "lambda_0_90"],
)
def test_bad_2500_sample_withholds_nf001_and_names_sign(
    router: RegistryV2Router,
    gas_extra: dict[str, object],
    expected_sign: str,
) -> None:
    """NEW: clean idle gas with an out-of-window 2500 rpm reading withholds NF-001 and names 2500 rpm."""
    out = router.route_case(_clean_payload(**gas_extra))
    verdict = out["diagnostic_verdict"]
    assert verdict["fault_code"] != "NF-001"
    assert out["performance_analytics"]["severity_level"] != "OPTIMAL_HEALTH"
    headline = verdict["display_headline"]
    assert "2500 rpm" in headline
    assert expected_sign in headline
    assert len(headline) <= 140


def test_all_three_bad_2500_signs_fit_headline(router: RegistryV2Router) -> None:
    """NEW: all three bad 2500 rpm readings withhold NF-001 and fit the 140-character headline cap."""
    out = router.route_case(
        _clean_payload(high_idle_hc=200, high_idle_co=0.8, high_idle_lambda=1.10)
    )
    verdict = out["diagnostic_verdict"]
    assert verdict["fault_code"] != "NF-001"
    headline = verdict["display_headline"]
    assert "2500 rpm" in headline
    assert len(headline) <= 140


@pytest.mark.parametrize(
    "gas_extra",
    [
        {"high_idle_hc": 10, "high_idle_co": 0.05, "high_idle_lambda": 1.00},
        {},
        {"high_idle_hc": 50, "high_idle_co": 0.3, "high_idle_lambda": 0.97},
        {"high_idle_hc": 50, "high_idle_co": 0.3, "high_idle_lambda": 1.03},
    ],
    ids=["clean_2500", "no_2500", "edge_low_lambda", "edge_high_lambda"],
)
def test_clean_or_missing_2500_sample_keeps_nf001(
    router: RegistryV2Router,
    gas_extra: dict[str, object],
) -> None:
    """PIN: clean 2500 rpm sample, absent 2500 rpm sample, and NF-001 edges keep NF-001 at 0.93."""
    out = router.route_case(_clean_payload(**gas_extra))
    verdict = out["diagnostic_verdict"]
    assert verdict["fault_code"] == "NF-001"
    assert verdict["confidence_score"] == pytest.approx(0.93)
    assert out["performance_analytics"]["severity_level"] == "OPTIMAL_HEALTH"
