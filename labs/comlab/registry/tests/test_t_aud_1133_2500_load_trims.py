"""T-AUD-1133: 2500 rpm and load fuel trims contradict a healthy (NF-001) verdict.

Clean gas with +27 % at 2500 rpm (12/15) or +30 % under load (14/16) certified NF-001 0.93 because
_trims_contradict_health only checked longft1, longft2 and idle trims. Both off-idle pairs reuse the existing
limits: LTFT +/-10.0 % and STFT + LTFT +/-15.0 %.
Tags: NEW fails on BASE; PIN passes on BASE and after.
"""

from __future__ import annotations

import pytest

from registry.integration_shim import RegistryV2Router

_NEW_CASES = [
    ({"stft_2500_pct": 12.0, "ltft_2500_pct": 15.0}, "2500rpm_12_15"),
    ({"stft_load_pct": 14.0, "ltft_load_pct": 16.0}, "load_14_16"),
    ({"ltft_2500_pct": 10.0}, "ltft_2500_10"),
    ({"ltft_load_pct": -10.0}, "ltft_load_neg10"),
    ({"stft_2500_pct": 8.0, "ltft_2500_pct": 7.0}, "2500rpm_total_15"),
    ({"stft_load_pct": -8.0, "ltft_load_pct": -7.0}, "load_total_neg15"),
]

_PIN_CASES = [
    ({"stft_load_pct": 2.0, "ltft_load_pct": 2.0}, "load_2_2"),
    ({"stft_2500_pct": 3.0, "ltft_2500_pct": 3.0}, "2500rpm_3_3"),
]


def _clean_payload(**obd_extra: object) -> dict[str, object]:
    obd: dict[str, object] = {
        "normalized_obd_lambda": 1.0,
        "shrtft1": 0.0,
        "longft1": 0.0,
        "coolant_temp_c": 90.0,
        "trim_analytics_gate": "VALID",
        "fuel_system_status": "CL",
    }
    obd.update(obd_extra)
    return {
        "gas_lab_output": {
            "chemical_state": "NORMAL_OPERATION",
            "sample_validity": "VALID",
            "gas_hc": 15.0,
            "gas_co": 0.05,
            "gas_co2": 15.2,
            "gas_o2": 0.2,
            "gas_nox": 20.0,
            "lambda_chem": 1.0,
        },
        "obd_live_data": obd,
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
    ("obd_extra", "case_id"),
    _NEW_CASES,
    ids=[cid for _, cid in _NEW_CASES],
)
def test_off_idle_trims_withhold_nf001(
    router: RegistryV2Router,
    obd_extra: dict[str, float],
    case_id: str,
) -> None:
    """NEW: 2500 rpm and load trims at/past the +/-10 % LTFT or +/-15 % total edge withhold NF-001."""
    del case_id
    out = router.route_case(_clean_payload(**obd_extra))
    assert out["diagnostic_verdict"]["fault_code"] != "NF-001"


@pytest.mark.parametrize(
    ("obd_extra", "case_id"),
    _PIN_CASES,
    ids=[cid for _, cid in _PIN_CASES],
)
def test_small_off_idle_trims_keep_nf001(
    router: RegistryV2Router,
    obd_extra: dict[str, float],
    case_id: str,
) -> None:
    """PIN: small 2500 rpm (3/3) and load (2/2) trims keep NF-001 at 0.93."""
    del case_id
    out = router.route_case(_clean_payload(**obd_extra))
    verdict = out["diagnostic_verdict"]
    assert verdict["fault_code"] == "NF-001"
    assert verdict["confidence_score"] == pytest.approx(0.93)
