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


def test_t_aud_395_out_of_bound_displacement_is_not_sent() -> None:
    """NEW (T-AUD-395, Codex finding 1): above SessionMetadata's 10 L bound is unknown, not an aborted ingestion."""
    assert _build_metadata(_decoded(10.1)).engine_displacement_liters is None
    assert _build_metadata(_decoded(10.0)).engine_displacement_liters == 10.0


def test_t_aud_395_non_number_displacement_is_not_sent() -> None:
    """NEW (T-AUD-395, Codex finding 2): a non-number is unknown, whatever the confidence."""
    assert _build_metadata({**_decoded(2.0), "engine_displacement_liters": ""}).engine_displacement_liters is None
    assert _build_metadata({**_decoded(2.0), "engine_displacement_liters": "", "confidence": "NONE"}).engine_displacement_liters is None
