"""T-AUD-1282: a stored lean code alone (P0174, or P0171 + P0174) names no located cause.

LC-001, EL-001 and MF-002 need their own gas or OBD signal evidence when a stored DTC matches.
On healthy gas with normal trims, P0174 alone and P0171 + P0174 alone give no winner among
LC-001, EL-001 and MF-002. P0174 with LTFT +15 % still gives a winner (the direct router has
no LEAN_HISTORY routing tag, so EL-001 at 0.951 may outrank LC-001 at 0.95 here).
Tags: NEW fails on BASE, PIN passes on both.
"""

from __future__ import annotations

import pytest

from registry.integration_shim import RegistryV2Router

_GATED_LEAN_RULES = frozenset({"LC-001", "EL-001", "MF-002"})


def _route(codes: list[str], *, longft1: float = 0.0, chemical_state: str = "NORMAL_OPERATION"):
    payload = {
        "gas_lab_output": {
            "chemical_state": chemical_state,
            "sample_validity": "VALID",
            "gas_hc": 15.0,
            "gas_co": 0.05,
            "gas_co2": 15.2,
            "gas_o2": 0.2,
            "gas_nox": 20.0,
        },
        "obd_live_data": {
            "shrtft1": 0.0,
            "longft1": longft1,
        },
        "dtc_lab_output": {
            "confirmed_dtcs": codes,
        },
    }
    return RegistryV2Router().route_case_with_diagnostics(payload)


@pytest.mark.parametrize("codes", [["P0174"], ["P0171", "P0174"]])  # NEW
def test_lean_code_alone_gives_no_lc001_el001_or_mf002(codes: list[str]) -> None:
    """NEW: P0174 alone and P0171 + P0174 alone on healthy gas give no winner among LC-001, EL-001, MF-002."""
    _output, diagnostics = _route(codes)
    assert diagnostics["winner_rule_id"] not in _GATED_LEAN_RULES


def test_p0174_with_high_ltft_keeps_winner() -> None:  # PIN
    """PIN: P0174 with LTFT +15 % still gives a winner (LC-001 or EL-001)."""
    output, diagnostics = _route(["P0174"], longft1=15.0)
    assert diagnostics["winner_rule_id"] in {"LC-001", "EL-001"}
    assert output["diagnostic_verdict"]["fault_code"] == diagnostics["winner_rule_id"]
