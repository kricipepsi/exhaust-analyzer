"""T-AUD-1105: MW-001 (worn rings) needs its own HC evidence and steps back when a cam-timing code is stored.

HC 110 ppm with a normal O2 scored MW-001 0.85; HC 250 ppm with a stored P0011 scored it 0.95 over CT-007.
Tags: NEW fails on the base, PIN passes on both.
"""

from __future__ import annotations

import pytest

from registry.integration_shim import RegistryV2Router, _Observation, _score_rule


@pytest.fixture(scope="module")
def rules():
    return {r.rule_id: r for r in RegistryV2Router().rules}


def _score(rules, tags=(), **pids):
    obs = _Observation(chemistry_state="WORN_PISTON_RINGS", dtcs=[], dtc_routing_tags=list(tags), obd_pids=pids)
    return _score_rule(rules["MW-001"], obs)


@pytest.mark.parametrize(
    ("pids", "expected"),
    [
        ({"hc": 110.0, "o2": 0.5}, None),  # NEW: slightly high HC at one speed (EXP-N022)
        ({"hc": 110.0, "high_idle_hc": 110.0, "o2": 0.5}, None),  # NEW: HC does not climb
        ({"hc": 450.0, "high_idle_hc": 30.0, "o2": 0.5}, 0.95),  # PIN: the HC row still speaks
        ({"hc": 110.0, "high_idle_hc": 350.0, "o2": 0.5}, 0.85),  # PIN: HC climbs at 2500 rpm
        ({"high_idle_hc": 350.0, "o2": 0.5}, None),  # NEW: no idle HC, no climb known
        ({"hc": 200.0, "o2": 0.5}, 0.95),  # PIN: the row edge
    ],
)
def test_ring_wear_needs_hc_evidence(rules, pids, expected) -> None:
    score = _score(rules, **pids)
    assert score == (None if expected is None else pytest.approx(expected))


def test_stored_cam_code_outranks_ring_wear() -> None:
    """NEW: with the same gas a stored P0011 gives CT-007; without a code it stays MW-001 (PIN)."""

    def winner(codes, tags):
        payload = {
            "gas_lab_output": {
                "chemical_state": "WORN_PISTON_RINGS", "sample_validity": "VALID",
                "gas_hc": 250.0, "gas_co2": 15.1, "gas_o2": 0.5,
            },
            "dtc_lab_output": {"confirmed_dtcs": codes, "routing_tags": tags},
        }
        return RegistryV2Router().route_case_with_diagnostics(payload)[1]["winner_rule_id"]

    assert winner(["P0011"], ["VVT_HISTORY"]) == "CT-007"
    assert winner([], []) == "MW-001"
