"""T-AUD-1096: one SUGGESTIVE gas or OBD row alone names no fault, on any gas state.

CO2 <= 11 % alone scored CF-003 (melted catalyst) 0.85, LTFT <= -10 % alone MF-003 (rich misfire) 0.85 and LTFT >= 10 %
alone EL-001 (exhaust leak) 0.901. The two-row check existed for healthy gas only.
Tags: NEW fails on the base.
"""

from __future__ import annotations

import pytest

from registry.integration_shim import (
    ChemistryState,
    EvidenceTier,
    RegistryV2Router,
    _check_obd_evidence,
    _Observation,
    _prune_attribution,
    _score_rule,
)


@pytest.fixture(scope="module")
def rules():
    return {r.rule_id: r for r in RegistryV2Router().rules}


def _obs(dtcs=(), pending=(), chem=None, **pids) -> _Observation:
    return _Observation(
        chemistry_state=chem, dtcs=list(dtcs), pending_dtcs=list(pending), dtc_routing_tags=[], obd_pids=pids
    )


_LONE = [
    ("CF-003", {"co2": 10.0, "o2": 1.0}),
    ("CF-003", {"co2": 14.0, "o2": 4.0}),
    ("CF-007", {"hc": 610.0}),
    ("MF-003", {"longft1": -12.0}),
    ("EL-001", {"longft1": 12.0}),
    ("RM-001", {"longft1": -12.0, "lambda_chem": 0.98}),
    ("LC-001", {"longft1": 12.0, "lambda_chem": 1.02}),
    ("LC-001", {"longft1": 12.0}),
]


@pytest.mark.parametrize("chem", [None, ChemistryState.INCOMPLETE_COMBUSTION])
@pytest.mark.parametrize(("rule_id", "pids"), _LONE)
def test_lone_weak_row_fires_nothing(rules, rule_id, pids, chem) -> None:
    """NEW: with one met row the rule does not fire, and the trace says why."""
    rule, obs = rules[rule_id], _obs(chem=chem, **pids)
    met = [e.tier for e in rule.obd_evidence if _check_obd_evidence(e, obs)]
    assert met == [EvidenceTier.SUGGESTIVE]
    assert _score_rule(rule, obs) is None
    assert _prune_attribution(rule, obs) == ("missing_evidence", "weak_support_only")


@pytest.mark.parametrize(
    ("rule_id", "kw", "score"),
    [
        ("CF-003", {"co2": 11.0, "o2": 4.0}, 0.90),  # the pair
        ("CF-003", {"dtcs": ["P0420"], "co2": 10.0}, 0.90),  # a stored code
        ("CF-003", {"pending": ["P0420"], "co2": 10.0}, 0.85),  # a pending code (T-AUD-577)
        ("CF-003", {"chem": ChemistryState.CATALYST_OVERWHELMED, "co2": 10.0}, 0.95),  # its own gas state
        ("CF-007", {"chem": ChemistryState.CATALYST_OVERWHELMED, "hc": 610.0}, 0.70),  # a SUGGESTIVE gas state
        ("CF-007", {"pending": ["P0420"], "hc": 160.0}, 0.65),  # T-AUD-1318 correction 2: the live win kept
        ("CF-001", {"nox": 250.0}, 0.901),  # T-AUD-1091
        ("MF-001", {"hc": 1000.0, "o2": 1.2}, 0.901),  # T-AUD-1095
        ("EL-001", {"longft1": 12.0, "lambda_chem": 0.97}, 0.901),  # T-AUD-1085
        ("RM-001", {"longft1": -12.0, "lambda_chem": 0.97}, 0.95),  # rich gas and a negative trim
        ("LC-001", {"longft1": 10.0, "lambda_chem": 1.021}, 0.90),  # T-AUD-1098: lean gas and a positive trim
    ],
)
def test_second_piece_of_evidence_fires(rules, rule_id, kw, score) -> None:
    """PIN: one weak row plus anything else, or a ruling that it speaks alone, still fires."""
    assert _score_rule(rules[rule_id], _obs(**kw)) == pytest.approx(score)
    assert _prune_attribution(rules[rule_id], _obs(**kw)) is None
