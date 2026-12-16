"""T-AUD-676 D3 (row T-AUD-894) — the fallback VIN DNA derives its horizon through _derive_horizon.

``_build_fallback_vin_dna`` hard-coded ``"HORIZON_MODERN"`` next to its ``"EURO_6"``, so
``_derive_horizon`` was never called. The fallback now takes its horizon from its own euro value.
Tags: NEW fails on the base commit; PIN passes there and after.
"""

from __future__ import annotations

import pytest

from wired import composition
from wired.composition import diagnose

BAD_VIN = "UNKNOWNVIN0000000"
GAS = {"hc": 20, "co": 0.1, "co2": 14.8, "o2": 0.2, "nox": 50}


def test_bad_vin_horizon_comes_from_derive_horizon(monkeypatch: pytest.MonkeyPatch) -> None:
    """NEW (decisive): a bad VIN calls _derive_horizon with the fallback euro and uses its result."""
    original = composition._derive_horizon
    calls: list[str | None] = []

    def counting(euro: str | None) -> str:
        calls.append(euro)
        return original(euro)

    monkeypatch.setattr(composition, "_derive_horizon", counting)
    fallback_euro = composition._build_fallback_vin_dna(BAD_VIN)["euro_emission_category"]
    calls.clear()
    res = diagnose({"vin": BAD_VIN, "gas": dict(GAS)})
    assert calls == [fallback_euro]
    assert res.execution_meta.resolved_horizon == original(fallback_euro)


def test_fallback_dict_takes_horizon_from_derive_horizon(monkeypatch: pytest.MonkeyPatch) -> None:
    """NEW: the fallback dict holds whatever _derive_horizon returns for its euro value."""
    seen: list[str | None] = []

    def sentinel(euro: str | None) -> str:
        seen.append(euro)
        return "SENTINEL_HORIZON"

    monkeypatch.setattr(composition, "_derive_horizon", sentinel)
    dna = composition._build_fallback_vin_dna(BAD_VIN)
    assert dna["resolved_horizon"] == "SENTINEL_HORIZON"
    assert seen == [dna["euro_emission_category"]]


def test_fallback_horizon_equals_derived_value() -> None:
    """PIN: the fallback horizon equals _derive_horizon of the fallback euro (HORIZON_MODERN today)."""
    dna = composition._build_fallback_vin_dna(BAD_VIN)
    assert dna["resolved_horizon"] == composition._derive_horizon(dna["euro_emission_category"])
