"""T-AUD-71 (G4b, P079-P081): ERR-CF-004 confirm texts use the GASLab dead-catalyst test that routes the state.

GASLab resolution.py (GAS_WIKI §7.6): dead at idle and 2500 RPM = CO2 < 13.5 %, HC > 100 ppm, CO > 0.5 %, O2 > 0.5 %.
"""

import json
from pathlib import Path

CONFIG = Path(__file__).resolve().parents[1] / "comlab" / "config"


def _cf004_texts() -> list[str]:
    reg = json.loads((CONFIG / "global_fault_registry.json").read_text(encoding="utf-8"))
    (row,) = [r for r in reg["registry"] if r["fault_id"] == "ERR-CF-004"]
    kg = json.loads((CONFIG / "kg" / "catalyst_failure.json").read_text(encoding="utf-8"))
    return [row["ui_diagnostic_string"], json.dumps(kg, ensure_ascii=False)]


def test_cf004_texts_use_gaslab_dead_cat_thresholds() -> None:
    ui, kg = _cf004_texts()
    full = "with-cat at both idle and 2500 RPM: HC > 100 ppm, CO > 0.5 %, CO2 < 13.5 %, O2 > 0.5 %"
    assert "Tailpipe " + full in ui
    assert "Tailpipe " + full + "; NOx breaks through." in kg
    assert "with-cat HC > 100 ppm, CO > 0.5 %, CO2 < 13.5 %, O2 > 0.5 % at both idle and 2500 RPM" in kg


def test_cf004_texts_drop_unsourced_thresholds() -> None:
    for text in _cf004_texts():
        assert "250 ppm" not in text
        assert "1.5 %" not in text
        assert "CO2 < 13 %" not in text
        assert "below 13 %" not in text
        assert "above 1.5 %" not in text
