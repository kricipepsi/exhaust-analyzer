"""T-AUD-132 (fix plan G12, ruling T-AUD-94): v2 HIGH_ASSURANCE label at >= 0.80 (wiki CW0375, = ABSTAIN_FLOOR)."""

import pathlib

SHIM = pathlib.Path(__file__).resolve().parent.parent / "integration_shim.py"


def test_high_assurance_label_floor_is_080() -> None:
    src = SHIM.read_text(encoding="utf-8")
    assert 'confidence_rating = "HIGH_ASSURANCE" if clamped_score >= 0.80 else "DEGRADED_ASSURANCE"' in src
    assert "clamped_score >= 0.70" not in src
