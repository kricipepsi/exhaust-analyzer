"""T-AUD-998 (T-AUD-776 D8): VL-003 gates on LEAN_MIXTURE chemistry and near-atmospheric MAP (> 80 kPa)."""

from __future__ import annotations

import pytest

from registry import integration_shim as shim
from registry.schema_v2 import ChemistryState, Rule


@pytest.fixture(scope="module")
def rules_by_id() -> dict[str, Rule]:
    return {r.rule_id: r for r in shim.RegistryV2Router().rules}


def _obs(
    chem: ChemistryState | None = None,
    dtcs: tuple[str, ...] = (),
    **pids: float,
) -> shim._Observation:
    """Build an observation the same way audit/logic_20261213/probes/T-AUD-776/D8.py does."""
    return shim._Observation(
        chemistry_state=chem,
        dtcs=list(dtcs),
        obd_pids={k: pids.get(k) for k in shim._PID_DISPATCH},
    )


def test_vl003_does_not_score_on_rich_mixture_high_map(rules_by_id: dict[str, Rule]) -> None:
    """Decisive (a): RICH_MIXTURE with MAP 85 and trims 25/20 must not score VL-003."""
    reading = _obs(ChemistryState.RICH_MIXTURE, map_kpa=85.0, longft1=25.0, shrtft1=20.0)
    vl3 = shim._score_rule(rules_by_id["VL-003"], reading)
    assert vl3 is None, f"Expected VL-003 score None on RICH_MIXTURE, got {vl3}"


def test_vl003_does_not_score_on_lean_elevated_map_60_while_vl001_scores(rules_by_id: dict[str, Rule]) -> None:
    """Decisive (b): LEAN_MIXTURE with MAP 60 and trims 25/20 -> VL-003 None, VL-001 not None."""
    reading = _obs(ChemistryState.LEAN_MIXTURE, map_kpa=60.0, longft1=25.0, shrtft1=20.0)
    vl1 = shim._score_rule(rules_by_id["VL-001"], reading)
    vl3 = shim._score_rule(rules_by_id["VL-003"], reading)
    assert vl3 is None, f"Expected VL-003 score None at MAP 60 kPa, got {vl3}"
    assert vl1 is not None, "Expected VL-001 to still score at MAP 60 kPa with LEAN_MIXTURE"


def test_vl003_outscores_vl001_on_lean_near_atmospheric_map_85(rules_by_id: dict[str, Rule]) -> None:
    """PIN (c): LEAN_MIXTURE with MAP 85 and trims 25/20 -> VL-003 outscores VL-001."""
    reading = _obs(ChemistryState.LEAN_MIXTURE, map_kpa=85.0, longft1=25.0, shrtft1=20.0)
    vl1 = shim._score_rule(rules_by_id["VL-001"], reading)
    vl3 = shim._score_rule(rules_by_id["VL-003"], reading)
    assert vl1 is not None
    assert vl3 is not None
    assert vl3 > vl1, f"Expected VL-003 ({vl3}) > VL-001 ({vl1}) at MAP 85 kPa"
