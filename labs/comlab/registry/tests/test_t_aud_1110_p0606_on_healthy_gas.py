"""T-AUD-1110: a stored P0606 fires EF-004 (ECU internal fault) on healthy gas too.

P0606 with normal gas (case_027) gave "no known fault pattern": the gas cannot show a processor fault.
Tags: NEW fails on the base, PIN passes on both.
"""

from __future__ import annotations

import pytest

from registry.integration_shim import RegistryV2Router, _Observation, _score_rule


@pytest.fixture(scope="module")
def rules():
    return {r.rule_id: r for r in RegistryV2Router().rules}


def _score(rule, state, dtcs, pending=()):
    return _score_rule(
        rule, _Observation(chemistry_state=state, dtcs=dtcs, pending_dtcs=list(pending), dtc_routing_tags=[], obd_pids={})
    )


@pytest.mark.parametrize("state", ["NORMAL_OPERATION", "FLAT_CAMSHAFT", "RICH_MIXTURE"])
def test_p0606_fires_alone(rules, state) -> None:
    """NEW on the two healthy-window states, PIN on any other gas."""
    assert _score(rules["EF-004"], state, ["P0606"]) == pytest.approx(0.85)


@pytest.mark.parametrize(("dtcs", "pending"), [([], ()), (["P0300"], ()), ([], ("P0606",))])
def test_without_the_stored_code_it_stays_silent(rules, dtcs, pending) -> None:
    """PIN: no code, another code or a pending P0606 does not fire EF-004."""
    assert _score(rules["EF-004"], "NORMAL_OPERATION", dtcs, pending) is None


def test_other_gated_codes_still_need_support(rules) -> None:
    """PIN: a cam-timing code on healthy gas still needs a second row (CT-007)."""
    assert _score(rules["CT-007"], "NORMAL_OPERATION", ["P0011"]) is None
