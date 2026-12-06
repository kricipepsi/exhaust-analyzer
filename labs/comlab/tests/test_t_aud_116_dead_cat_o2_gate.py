"""T-AUD-116 (G2, P034-P036): ERR-CF-004 dead-catalyst post-cat O2 mirrors upstream 0.1-0.9 V, not flat 0.4-0.5 V.

Source: codeaudit/sourcing/G2.csv (DiagEdge P0420 waveform check; GearMedic; Integrity Auto).
"""

import json
from pathlib import Path

CONFIG = Path(__file__).resolve().parents[1] / "comlab" / "config"


def _cf004_registry() -> dict:
    data = json.loads((CONFIG / "global_fault_registry.json").read_text(encoding="utf-8"))
    rows = [r for r in data["registry"] if r["fault_id"] == "ERR-CF-004"]
    assert len(rows) == 1
    return rows[0]


def test_cf004_downstream_o2_gate_is_mirror_band() -> None:
    gate = _cf004_registry()["cross_domain_matrix"]["obd_live_pids"]["o2_b1s2_v"]
    assert gate["operator"] == "IN_RANGE"
    assert gate["value"] == [0.1, 0.9]


def test_cf004_texts_say_mirror_not_flat() -> None:
    ui = _cf004_registry()["ui_diagnostic_string"]
    kg = json.loads((CONFIG / "kg" / "catalyst_failure.json").read_text(encoding="utf-8"))
    mode = json.dumps(kg, ensure_ascii=False)
    for text in (ui, mode):
        assert "mirrors the upstream switching (0.1-0.9 V)" in text
    assert "flat at reference voltage" not in ui
    assert "~0.45 V" not in mode
