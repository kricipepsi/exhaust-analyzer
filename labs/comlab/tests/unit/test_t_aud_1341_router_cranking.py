"""T-AUD-1341: the router gives ``cranking`` the ``will_not_start`` directive (one no-start rule, not two)."""

from __future__ import annotations

import pytest
from comlab.core.symptom_router import route_symptom
from comlab.schemas.vocabulary import LabRoutingDirective


def _route(engine_state: str, occurs: dict[str, str]) -> LabRoutingDirective:
    return route_symptom({"environmental_conditions": {"engine_state": engine_state, **occurs}})


@pytest.mark.parametrize("occurs", [{}, {"occurs_during": "cold_only"}], ids=["no_occurs", "cold_only"])
def test_cranking_routes_as_will_not_start(occurs: dict[str, str]) -> None:
    """Kills: the ``cranking`` normalisation removed from ``route_symptom``."""
    cranking = _route("cranking", occurs)
    assert cranking.suppress_gaslab is True
    assert cranking == _route("will_not_start", occurs)
