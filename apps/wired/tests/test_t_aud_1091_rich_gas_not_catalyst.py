"""T-AUD-1091: plain rich gas gives a rich verdict, not a dead catalyst (CF-001 0.901 on CO2 12.2 % on the base)."""

from __future__ import annotations

import copy

from wired import diagnose

from test_composition import _WIDEBAND_RAW


def _verdict(**gas):
    raw = copy.deepcopy(_WIDEBAND_RAW)
    raw["gas"].update(gas)
    raw["gas"].update({f"{k}_high": v for k, v in gas.items() if k != "lambda_measured"})
    raw["gas"]["lambda_2500"] = gas["lambda_measured"]
    raw["obd"].update(shrtft1=0.0, longft1=0.0, stft_idle_pct=0.0, ltft_idle_pct=0.0, stft_2500_pct=0.0, ltft_2500_pct=0.0)
    return diagnose(raw).diagnostic_verdict


def test_plain_rich_gas_is_rich() -> None:
    """NEW: CO 4.0 %, lambda 0.88, trims 0."""
    assert _verdict(hc=100, co=4.0, co2=12.2, o2=0.2, nox=30, lambda_measured=0.88).fault_family == "rich_mixture"


def test_nox_breakthrough_stays_catalyst() -> None:
    """PIN: NOx 600 ppm at stoichiometric idle is failed reduction."""
    assert _verdict(hc=60, co=0.4, co2=13.8, o2=0.4, nox=600, lambda_measured=1.0).fault_code == "CF-001"
