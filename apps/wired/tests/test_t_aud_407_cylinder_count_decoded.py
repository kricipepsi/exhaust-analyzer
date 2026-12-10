"""T-AUD-407 — _build_metadata carries the decoded cylinder count; unknown is None, never wired's `or 4`."""

from __future__ import annotations

from typing import Any

from wired.composition import _build_fallback_vin_dna, _build_metadata


def _decoded(count: Any) -> dict[str, Any]:
    return {
        "vin": "WBAPH5C55BA000001",
        "resolved_horizon": "HORIZON_ADAPTIVE",
        "cylinder_count": count,
        "engine_displacement_liters": 3.0,
        "confidence": "PARTIAL",
    }


def test_decoded_count_reaches_metadata() -> None:
    assert _build_metadata(_decoded(6)).cylinder_count_decoded == 6
    assert _build_metadata(_decoded(3)).cylinder_count_decoded == 3


def test_decoder_zero_is_unknown_not_four() -> None:
    """Kills an `or 4` on the new field: cylinder_count still gets 4, the decoded field stays None."""
    meta = _build_metadata(_decoded(0))
    assert meta.cylinder_count == 4
    assert meta.cylinder_count_decoded is None


def test_fallback_count_is_not_sent() -> None:
    vin_dna = _build_fallback_vin_dna("X" * 17)
    assert vin_dna["cylinder_count"] == 4 and vin_dna["confidence"] == "NONE"
    assert _build_metadata(vin_dna).cylinder_count_decoded is None


def test_non_int_count_is_unknown() -> None:
    """A float or a string is not a decoder count: unknown. (A count outside [2, 12] already fails
    SessionMetadata.cylinder_count at ingestion; the decoder's engine maps hold none, T-AUD-407 review.)"""
    assert _build_metadata(_decoded(12)).cylinder_count_decoded == 12
    assert _build_metadata(_decoded(2)).cylinder_count_decoded == 2
    for bad in (6.0, "6", None):
        meta = _build_metadata(_decoded(bad))
        assert meta.cylinder_count_decoded is None
