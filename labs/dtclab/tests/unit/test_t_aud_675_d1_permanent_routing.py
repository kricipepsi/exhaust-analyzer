"""T-AUD-848 (logic defect T-AUD-675 D1): DTCLab routes permanent codes as confirmed ones.

wiki 01_dtc_state_lifecycle.md "Routing implication": a permanent ($0A) code is at least as certain as a confirmed
($03) one (DTC_CONFIDENCE_WEIGHTS permanent = confirmed = 1.0). Before the fix, Step 5 and Step 5b read only the
confirmed list, so a permanent-only P0171 gave no routing tag.
"""

from __future__ import annotations

from dtclab.core.data_fusion_sanitizer import DataFusionSanitizer
from tests.conftest import make_freeze_frame_raw


def _tags(confirmed: list[str], permanent: list[str], fuel_status: str = "CL") -> list[str]:
    payload = DataFusionSanitizer(dna_view=None).sanitize(
        {"$03": confirmed, "$07": [], "$0A": permanent},
        make_freeze_frame_raw(fuel_system_status=fuel_status),
        {},
    )
    return [str(getattr(t, "value", t)) for t in payload.routing_tags]


def test_permanent_only_code_is_routed() -> None:
    """NEW. Kills: Step 5 mapping confirmed_dtcs only."""
    assert _tags([], ["P0171"]) == ["LEAN_HISTORY"]


def test_code_in_both_lists_routes_once() -> None:
    """PIN (guard). The same code in $03 and $0A gives the tags of the confirmed code alone."""
    assert _tags(["P0171"], ["P0171"]) == _tags(["P0171"], [])


def test_permanent_coolant_code_gets_cross_field_tag() -> None:
    """NEW. Kills: Step 5b looping over confirmed_dtcs only (P0128 in OL_FAULT)."""
    assert "COOLANT_SYSTEM_MALFUNCTION" in _tags([], ["P0128"], fuel_status="OL_FAULT")


def test_confirmed_only_unchanged() -> None:
    """PIN: a confirmed-only P0171 keeps its tag."""
    assert _tags(["P0171"], []) == ["LEAN_HISTORY"]
