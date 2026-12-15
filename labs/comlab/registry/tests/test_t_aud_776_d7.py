"""T-AUD-871 (T-AUD-776 D7): SF-009 abstains on the heater DTC P0053, so SF-007 leads `sensor_fault`.

SF-009 (stuck lean, base 0.82) and SF-007 (heater, base 0.65) both gate on o2_voltage below 0.2 V. SF-009 now has a
`none_present` P0053 GATING row: a heater DTC routes to SF-007. Its circuit DTCs P0131/P0134 still let it win.
Tags: NEW fails on the base.
"""

from __future__ import annotations

import pytest


@pytest.fixture(scope="module")
def router():
    from registry.integration_shim import RegistryV2Router

    return RegistryV2Router()


def _route(router, dtcs: list[str]) -> tuple[str, set[str]]:
    """Freeze-frame o2_voltage_b1s1 0.1 V (the probe's input) with the given confirmed DTCs."""
    payload = {"dtc_lab_output": {"confirmed_dtcs": dtcs, "freeze_frame": {"o2_voltage_b1s1": 0.1}}}
    _out, diagnostics = router.route_case_with_diagnostics(payload)
    return diagnostics["winner_rule_id"], {r["rule_id"] for r in diagnostics["scored_rules"]}


def test_p0053_sf007_leads_and_sf009_abstains(router) -> None:
    """Decisive: P0053 at 0.1 V scores SF-007 as the winner, and SF-009 does not fire."""
    winner, scored = _route(router, ["P0053"])
    assert "SF-009" not in scored
    assert winner == "SF-007"


def test_guard_p0131_without_p0053_still_fires_sf009(router) -> None:
    """Guard: the circuit DTC P0131 at 0.1 V, with no P0053, still fires SF-009 and it wins."""
    winner, scored = _route(router, ["P0131"])
    assert "SF-009" in scored
    assert winner == "SF-009"
