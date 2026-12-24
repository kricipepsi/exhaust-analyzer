"""T-AUD-1101: rich measured gas while the ECU reads lean is a false-lean fault, not a plain rich mixture.

CO 3.5 %, lambda 0.916 and a stored P0171 scored RM-001 1.0 and hid the cause, EF-001 (saturated positive trims).
Tags: NEW fails on the base.
"""

from __future__ import annotations

import pytest

from registry.integration_shim import ChemistryState, RegistryV2Router, _Observation, _score_rule


@pytest.fixture(scope="module")
def rules():
    return {r.rule_id: r for r in RegistryV2Router().rules}


def _score(rule, dtcs=(), pending=(), lam: float | None = 0.916, **pids):
    obs = _Observation(
        chemistry_state=ChemistryState.RICH_MIXTURE,
        dtcs=list(dtcs),
        pending_dtcs=list(pending),
        dtc_routing_tags=[],
        obd_pids={**pids, "lambda_chem": lam},
    )
    return _score_rule(rule, obs)


_LEAN_ECU = [
    {"dtcs": ["P0171"]},
    {"dtcs": ["P0174"]},
    {"longft1": 10.0},
    {"shrtft1": 10.0},
    {"longft2": 10.0},
    {"shrtft2": 10.0},
]


@pytest.mark.parametrize("kw", _LEAN_ECU)
def test_rm001_steps_back_when_the_ecu_reads_lean(rules, kw) -> None:
    """NEW: each lean sign alone stops RM-001. PIN: RM-002 still names the rich gas."""
    assert _score(rules["RM-001"], **kw) is None
    assert _score(rules["RM-002"], **kw) is not None


@pytest.mark.parametrize(
    "kw",
    [
        {},
        {"longft1": 9.9},
        {"longft1": -12.0},
        {"dtcs": ["P0172"]},
        {"pending": ["P0171"]},  # a pending code is no general evidence (T-AUD-577)
        {"longft1": 10.0, "lam": 0.98},
        {"longft1": 10.0, "lam": None},
    ],
)
def test_rm001_stays_otherwise(rules, kw) -> None:
    """PIN: neutral or negative trims, a rich code, and gas that is not measured rich leave RM-001 at its full score."""
    assert _score(rules["RM-001"], **kw) == pytest.approx(1.0)
