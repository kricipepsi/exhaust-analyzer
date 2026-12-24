"""T-AUD-1094: when no rule fires, only a healthy reading reports OPTIMAL_HEALTH; any other reading is NOT_ASSESSED.

On the base every no-rule result said 'No fault detected', 'No repair action required.' with OPTIMAL_HEALTH severity.
"""

from __future__ import annotations

import copy

import pytest

from wired import diagnose

from test_composition import _WIDEBAND_RAW

_DECAT_HEALTHY = {"hc": 100, "co": 0.7, "co2": 14.2, "o2": 0.5, "nox": 60}
_UNKNOWN = {"hc": 110, "co": 0.45, "co2": 12.5, "o2": 1.2, "nox": 0}
_CLEAN = {"hc": 15, "co": 0.05, "co2": 15.2, "o2": 0.1, "nox": 20}


def _result(gas, stft=0.0, de_cat=False, obd=True):
    raw = copy.deepcopy(_WIDEBAND_RAW)
    for key in ("hc_high", "co_high", "co2_high", "o2_high", "nox_high", "lambda_2500"):
        raw["gas"].pop(key, None)
    raw["gas"].update(gas, lambda_measured=1.0)
    for key in ("stft_idle_pct", "ltft_idle_pct", "stft_2500_pct", "ltft_2500_pct"):
        raw["obd"].pop(key, None)
    raw["obd"].update(
        pid_wideband_equivalence_ratio=1.0, fuel_system_status="CL", mass_airflow_gps=3.0, shrtft1=stft, longft1=0.0
    )
    if not obd:
        raw["obd"] = None
    if de_cat:
        raw.setdefault("overrides", {})["de_cat"] = True
    return diagnose(raw)


@pytest.mark.parametrize(
    ("gas", "stft", "de_cat"),
    [
        pytest.param(_UNKNOWN, 0.0, False, id="NEW-unclassified-gas"),
        pytest.param(_CLEAN, -15.0, False, id="NEW-clean-gas-trim-minus-15"),
        pytest.param(_DECAT_HEALTHY, -15.0, True, id="NEW-decat-trim-minus-15"),
    ],
)
def test_unknown_reading_is_not_assessed(gas, stft, de_cat) -> None:
    out = _result(gas, stft, de_cat, obd=gas is not _UNKNOWN)
    verdict = out.diagnostic_verdict
    assert (verdict.fault_code, verdict.abstained, verdict.abstain_reason) == ("OPTIMAL_HEALTH", True, "no_rule")
    assert out.performance_analytics.severity_level == "NOT_ASSESSED"
    shown = (verdict.display_headline, verdict.fault_name, verdict.actionable_remediation, out.fault_enrichment.mechanical_failure_mode)
    assert not any("no fault detected" in s.lower() or "no repair" in s.lower() or "no_fault" in s for s in shown)
    assert out.fault_enrichment.ui_remediation_steps == []


def test_healthy_car_without_catalyst_stays_green() -> None:
    """PIN: GASLab NORMAL_OPERATION with quiet trims keeps the healthy severity (T-AUD-1071)."""
    out = _result(_DECAT_HEALTHY, 0.0, True)
    assert out.diagnostic_verdict.abstain_reason == "no_rule"
    assert out.performance_analytics.severity_level == "OPTIMAL_HEALTH"
    assert out.diagnostic_verdict.display_headline == "No fault detected"
