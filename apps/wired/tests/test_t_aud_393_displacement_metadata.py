"""T-AUD-393 — _build_metadata carries a decoded displacement and drops the fallback's invented 2.0 L."""

from __future__ import annotations

from typing import Any

from wired.composition import _build_fallback_vin_dna, _build_metadata


def _decoded(litres: float) -> dict[str, Any]:
    return {
        "vin": "WVWZZZ1JZXW000001",
        "resolved_horizon": "HORIZON_ADAPTIVE",
        "cylinder_count": 4,
        "engine_displacement_liters": litres,
        "confidence": "PARTIAL",
    }


def test_decoded_displacement_reaches_metadata() -> None:
    assert _build_metadata(_decoded(2.0)).engine_displacement_liters == 2.0


def test_fallback_displacement_is_not_sent() -> None:
    vin_dna = _build_fallback_vin_dna("X" * 17)
    assert vin_dna["resolved_horizon"]
    assert _build_metadata(vin_dna).engine_displacement_liters is None


def test_zero_displacement_is_not_sent() -> None:
    assert _build_metadata(_decoded(0.0)).engine_displacement_liters is None
