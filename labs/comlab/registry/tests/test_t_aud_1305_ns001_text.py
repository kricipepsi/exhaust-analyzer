"""T-AUD-1305: NS-001 text claims only what cranking gas shows, not missing fuel."""

from __future__ import annotations

from registry.integration_shim import RegistryV2Router

_EXPECTED_DISPLAY_NAME = (
    "Cranks but will not start: no fire. Check spark, timing and fuel delivery"
)
_FORBIDDEN_PHRASES = ("too little fuel", "insufficient or no fuel")


def test_ns001_text_does_not_claim_missing_fuel() -> None:
    """T-AUD-1305: NS-001 display_name matches P1 and neither text claims missing fuel."""
    rules = RegistryV2Router().rules
    ns001 = next(r for r in rules if r.rule_id == "NS-001")

    assert ns001.display_name == _EXPECTED_DISPLAY_NAME
    for phrase in _FORBIDDEN_PHRASES:
        assert phrase not in ns001.display_name
        assert phrase not in ns001.description
