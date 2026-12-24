"""T-AUD-1104: a rule that is bounded to its own gas window does not fire on the wider gas state alone.

INCOMPLETE_COMBUSTION gas with HC 950 ppm and CO2 12.5 % scored CT-008 (base cam timing, HC 250-300) 0.80.
Tags: NEW fails on the base, PIN passes on both.
"""

from __future__ import annotations

import pytest

from registry.integration_shim import RegistryV2Router, _Observation, _score_rule


@pytest.fixture(scope="module")
def rules():
    return {r.rule_id: r for r in RegistryV2Router().rules}


def _score(rule, state, dtcs=(), **pids):
    return _score_rule(
        rule, _Observation(chemistry_state=state, dtcs=list(dtcs), dtc_routing_tags=[], obd_pids=pids)
    )


@pytest.mark.parametrize(
    ("hc", "co2", "expected"),
    [
        (950.0, 12.5, None),  # NEW: outside both rows (CSV-117)
        (None, None, None),  # NEW: an absent reading is not evidence
        (280.0, 12.8, 0.9),  # PIN: the HC window (MECH-004)
        (950.0, 11.9, 0.9),  # PIN: low CO2
        (280.0, 11.9, 1.0),  # PIN: both
    ],
)
def test_ct_008_needs_its_own_gas_row(rules, hc, co2, expected) -> None:
    pids = {k: v for k, v in (("hc", hc), ("co2", co2)) if v is not None}
    score = _score(rules["CT-008"], "INCOMPLETE_COMBUSTION", **pids)
    assert score == (None if expected is None else pytest.approx(expected))
