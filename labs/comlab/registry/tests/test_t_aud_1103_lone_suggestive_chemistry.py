"""T-AUD-1103: one SUGGESTIVE chemistry row names no fault, like the lone OBD row of T-AUD-1096.

Near-healthy gas (HC 25 ppm, CO 0.08 %, lambda 1.02) reads TIMING_RETARDED and scored MW-006 (engine wear) 0.75.
Tags: NEW fails on the base, PIN passes on both.
"""

from __future__ import annotations

import pytest

from registry.integration_shim import EvidenceTier, RegistryV2Router, _Observation, _score_rule


@pytest.fixture(scope="module")
def rules():
    return {r.rule_id: r for r in RegistryV2Router().rules}


def _score(rule, state, dtcs=(), **pids):
    return _score_rule(
        rule, _Observation(chemistry_state=state, dtcs=list(dtcs), dtc_routing_tags=[], obd_pids=pids)
    )


@pytest.mark.parametrize("rule_id", ["SF-005", "SF-006", "CF-005", "RM-002"])
def test_lone_suggestive_chemistry_fires_nothing(rules, rule_id) -> None:
    """NEW: the shared chemistry state alone is not enough."""
    state = "POA_SIGNATURE" if rule_id == "RM-002" else "TIMING_RETARDED"
    assert _score(rules[rule_id], state, lambda_chem=1.0) is None


def test_second_row_still_fires(rules) -> None:
    """PIN: a second satisfied row beside the chemistry state is enough."""
    assert _score(rules["SF-005"], "TIMING_RETARDED", map_kpa=25.0) == pytest.approx(0.75)
    assert _score(rules["RM-002"], "POA_SIGNATURE", lambda_chem=1.0, longft1=-12.0) == pytest.approx(0.8)


def test_rich_gas_lets_rm_002_speak(rules) -> None:
    """PIN: rich measured gas (lambda below 0.98) is the second fact for RM-002; at 0.98 it is not (NEW)."""
    assert _score(rules["RM-002"], "POA_SIGNATURE", lambda_chem=0.979) == pytest.approx(0.8)
    assert _score(rules["RM-002"], "POA_SIGNATURE", lambda_chem=0.98) is None


def test_stronger_chemistry_tiers_still_speak_alone(rules) -> None:
    """PIN: a DEFINITIVE or GATING chemistry row is not a weak row."""
    assert _score(rules["RM-002"], "RICH_MIXTURE", lambda_chem=0.9) == pytest.approx(0.8)
    assert _score(rules["CF-004"], "CATALYST_NOT_LIGHTING_OFF", lambda_chem=1.0) == pytest.approx(0.8)
    # the same shared state on a GATING row is a claim of its own rule
    row = next(e for e in rules["RM-002"].chemistry_evidence if e.state == "POA_SIGNATURE")
    gated = rules["RM-002"].model_copy(
        update={"chemistry_evidence": [row.model_copy(update={"tier": EvidenceTier.GATING})]}
    )
    assert _score(gated, "POA_SIGNATURE", lambda_chem=1.0) == pytest.approx(0.75)


def test_state_of_one_family_still_speaks_alone(rules) -> None:
    """PIN: a SUGGESTIVE state that only one fault family uses names that fault."""
    assert _score(rules["RM-004"], "GDI_HPFP_INTERNAL_SEAL_LEAK", lambda_chem=0.9) == pytest.approx(0.85)
    assert _score(rules["CF-005"], "CATALYST_OVERWHELMED", lambda_chem=1.0) is not None
