"""T-AUD-774 D6: the delta engine maps no gas profile that ``_match_gas_profile`` cannot return.

T-AUD-513 retired the no-load EGR branch, so ``EGR_STUCK_CLOSED`` is no longer a gas profile.
"""

from __future__ import annotations

import ast
import inspect
import textwrap
import typing

from comlab.analytics.delta_engine import DeltaEngine, GasProfileLit


def _returned_profiles() -> set[str]:
    src = textwrap.dedent(inspect.getsource(DeltaEngine._match_gas_profile))
    fn = ast.parse(src).body[0]
    return {
        n.value.value
        for n in ast.walk(fn)
        if isinstance(n, ast.Return) and isinstance(n.value, ast.Constant) and isinstance(n.value.value, str)
    }


def test_gas_family_keys_are_returnable_profiles() -> None:
    returned = _returned_profiles()
    literals = set(typing.get_args(GasProfileLit))
    for key in DeltaEngine._GAS_FAMILY:
        assert key in literals, key
        assert key in returned, key


def test_egr_stuck_closed_is_not_a_gas_profile() -> None:
    assert "EGR_STUCK_CLOSED" not in DeltaEngine._GAS_FAMILY
    assert "EGR_STUCK_CLOSED" not in typing.get_args(GasProfileLit)
