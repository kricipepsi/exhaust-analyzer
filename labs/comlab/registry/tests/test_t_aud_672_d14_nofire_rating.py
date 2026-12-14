"""T-AUD-827 (T-AUD-672 D14): a no-fire output reports ``LOW_CERTAINTY``, not ``HIGH_ASSURANCE``.

When no rule fired, ``_translate_to_output`` set confidence_score 0.0 and claimed HIGH_ASSURANCE. A score of 0.0 is
below ``_TIER_DEGRADED_MIN`` (0.50), the LOW_CERTAINTY band.
Tags: NEW fails on the base (rating was HIGH_ASSURANCE).
"""

from __future__ import annotations

from registry.integration_shim import route_case


def test_nofire_output_is_low_certainty() -> None:
    out = route_case({})
    assert out["diagnostic_verdict"]["confidence_score"] == 0.0
    assert out["execution_meta"]["processing_confidence_rating"] == "LOW_CERTAINTY"
