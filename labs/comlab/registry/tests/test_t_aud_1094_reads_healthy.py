"""T-AUD-1094: with no firing rule, health needs healthy gas, no code, no MIL and no compensating trim."""

from __future__ import annotations

import pytest

from registry.integration_shim import _Observation, _reads_healthy
from registry.schema_v2 import ChemistryState


def _obs(**kw) -> _Observation:
    base = {"chemistry_state": ChemistryState.NORMAL_OPERATION, "dtcs": [], "dtc_routing_tags": [], "obd_pids": {}}
    return _Observation(**{**base, **kw})


def test_healthy_gas_alone_reads_healthy() -> None:
    assert _reads_healthy(_obs())
    assert _reads_healthy(_obs(active_mil=False, obd_pids={"longft1": 5.0}))


@pytest.mark.parametrize(
    "kw",
    [
        {"chemistry_state": None},
        {"chemistry_state": ChemistryState.RICH_MIXTURE},
        {"dtcs": ["P0455"]},
        {"pending_dtcs": ["P0455"]},
        {"permanent_dtcs": ["P0455"]},
        {"active_mil": True},
        {"obd_pids": {"longft1": 10.0}},
    ],
)
def test_any_open_sign_is_not_healthy(kw) -> None:
    assert not _reads_healthy(_obs(**kw))
