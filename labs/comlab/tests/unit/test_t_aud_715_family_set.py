"""T-AUD-715 (F-D2-8): COMLab has one canonical 16-member fault-family set.

Asserts that ``comlab.schemas.vocabulary.FaultFamily``,
``comlab.schemas.response.FaultFamilyLit``, and the ``FaultFamilyLit``
listing in ``labs/comlab/docs/COMLab_LLD.md`` all define the exact same
16 fault-family names.
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import get_args

from comlab.schemas.response import FaultFamilyLit
from comlab.schemas.vocabulary import FaultFamily

EXPECTED_FAULT_FAMILIES: frozenset[str] = frozenset(
    {
        "lean_condition",
        "rich_mixture",
        "misfire",
        "sensor_fault",
        "ecu_fault",
        "catalyst_failure",
        "exhaust_leak",
        "ignition_fault",
        "mechanical_wear",
        "cam_timing",
        "non_starter",
        "no_fault",
        "invalid_input",
        "vacuum_leak",
        "overheating",
        "charging_system",
    }
)

LLD_PATH = Path(__file__).resolve().parents[2] / "docs" / "COMLab_LLD.md"


def _parse_lld_fault_family_lit(text: str) -> list[str]:
    """Extract string literals from the ``FaultFamilyLit = Literal[...]`` block."""
    m = re.search(r"FaultFamilyLit\s*=\s*Literal\[([^\]]+)\]", text, re.DOTALL)
    assert m is not None, "FaultFamilyLit = Literal[...] block not found in COMLab_LLD.md"
    return re.findall(r'"([^"]+)"', m.group(1))


def test_fault_family_enum_matches_literal_and_canonical_set() -> None:
    """FaultFamily enum and FaultFamilyLit must hold the exact same 16 names."""
    enum_values = {member.value for member in FaultFamily}
    lit_values = set(get_args(FaultFamilyLit))

    assert enum_values == lit_values, (
        f"FaultFamily enum vs FaultFamilyLit drift: "
        f"only_enum={sorted(enum_values - lit_values)}, "
        f"only_lit={sorted(lit_values - enum_values)}"
    )
    assert enum_values == EXPECTED_FAULT_FAMILIES
    assert len(FaultFamily) == 16
    assert len(get_args(FaultFamilyLit)) == 16


def test_comlab_lld_fault_family_lit_matches_code() -> None:
    """COMLab_LLD.md FaultFamilyLit must list the same 16 values as code."""
    lld_values = _parse_lld_fault_family_lit(LLD_PATH.read_text(encoding="utf-8"))
    assert len(lld_values) == len(set(lld_values)), "Duplicate values in COMLab_LLD.md FaultFamilyLit"
    assert set(lld_values) == EXPECTED_FAULT_FAMILIES
    assert set(lld_values) == {member.value for member in FaultFamily}
