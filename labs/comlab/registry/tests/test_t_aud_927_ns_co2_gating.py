"""Regression tests for T-AUD-927: NS-001 and NS-002 gate on co2 < 5.0."""

from __future__ import annotations

import pytest

from registry import integration_shim as shim
from registry.schema_v2 import ChemistryState

_NS_RULES = [
    ("NS-001", ChemistryState.LEAN_MISFIRE),
    ("NS-002", ChemistryState.RICH_MISFIRE),
]


def _make_obs(chem: ChemistryState, **pids: float) -> shim._Observation:
    return shim._Observation(
        chemistry_state=chem,
        dtcs=[],
        obd_pids={k: pids.get(k) for k in shim._PID_DISPATCH},
    )


def _score(rule_id: str, obs: shim._Observation) -> float | None:
    rules = {r.rule_id: r for r in shim.RegistryV2Router().rules}
    return shim._score_rule(rules[rule_id], obs)


@pytest.mark.parametrize(("rule_id", "chem"), _NS_RULES)
def test_running_misfire_high_co2_blocked(rule_id: str, chem: ChemistryState) -> None:
    """Running engine (rpm=800, co2=12.0 %; probe D9) must not fire NS-001/NS-002."""
    # wiki: GAS_VOCABULARY §2 (running misfire CO2 >= 10 % vs no-start CO2 < 5 %)
    obs = _make_obs(chem, rpm=800.0, co2=12.0)
    assert _score(rule_id, obs) is None


@pytest.mark.parametrize(("rule_id", "chem"), _NS_RULES)
def test_cranking_low_co2_fires_at_ceiling(rule_id: str, chem: ChemistryState) -> None:
    """Cranking no-start (rpm=250, co2=3.0 %) fires at confidence ceiling 0.85."""
    # wiki: GAS_VOCABULARY §2 (CO2 < 5 %); OBD_VOCABULARY §5 (rpm < 400)
    obs = _make_obs(chem, rpm=250.0, co2=3.0)
    assert _score(rule_id, obs) == pytest.approx(0.85)


@pytest.mark.parametrize(("rule_id", "chem"), _NS_RULES)
def test_real003_live_rpm_low_co2_still_fires(rule_id: str, chem: ChemistryState) -> None:
    """REAL-003 values (rpm=800, co2=1.16 %) keep firing because CO2, not rpm, gates."""
    # wiki: GAS_VOCABULARY §2 (CO2 < 5 %); REAL-003 corpus values
    obs = _make_obs(chem, rpm=800.0, co2=1.16)
    assert _score(rule_id, obs) is not None
