"""T-AUD-872 (T-AUD-776 D8): VL-003 confidence_ceiling is above base_weight so VL-003 leads VL-001 on lean evidence."""

from __future__ import annotations

import json
import pathlib

import pytest

from registry import integration_shim as shim
from registry.schema_v2 import ChemistryState, Rule, RuleSet

VACUUM_LEAK_FILE = pathlib.Path(__file__).resolve().parent.parent / "rules" / "vacuum_leak.json"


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


def test_vl003_leads_vl001_on_probe_lean_reading(rules_by_id: dict[str, Rule]) -> None:
    """Decisive: on the D8 lean reading (MAP 60, LTFT 25, STFT 20, LEAN_MIXTURE), VL-003 outscores VL-001."""
    lean = _obs(ChemistryState.LEAN_MIXTURE, map_kpa=60.0, longft1=25.0, shrtft1=20.0)
    vl1 = shim._score_rule(rules_by_id["VL-001"], lean)
    vl3 = shim._score_rule(rules_by_id["VL-003"], lean)
    assert vl1 is not None
    assert vl3 is not None
    assert vl3 > vl1, f"Expected VL-003 ({vl3}) > VL-001 ({vl1}) on probe lean reading"


def test_every_vacuum_leak_rule_ceiling_at_least_base_weight() -> None:
    """Every rule in vacuum_leak.json has confidence_ceiling >= base_weight."""
    ruleset = RuleSet.model_validate(json.loads(VACUUM_LEAK_FILE.read_text(encoding="utf-8")))
    for rule in ruleset.rules:
        assert rule.confidence_ceiling is not None, f"{rule.rule_id}: missing confidence_ceiling"
        assert rule.confidence_ceiling >= rule.base_weight, (
            f"{rule.rule_id}: confidence_ceiling {rule.confidence_ceiling} < base_weight {rule.base_weight}"
        )
