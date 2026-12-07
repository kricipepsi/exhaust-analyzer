"""T-AUD-116 (G2, P034-P036): ERR-CF-004 dead-catalyst post-cat O2 mirrors upstream 0.1-0.9 V, not flat 0.4-0.5 V.

Source: codeaudit/sourcing/G2.csv (DiagEdge P0420 waveform check; GearMedic; Integrity Auto).
"""

import json
from pathlib import Path

CONFIG = Path(__file__).resolve().parents[1] / "comlab" / "config"


def test_cf004_texts_say_mirror_not_flat() -> None:
    kg = json.loads((CONFIG / "kg" / "catalyst_failure.json").read_text(encoding="utf-8"))
    mode = json.dumps(kg, ensure_ascii=False)
    assert "mirrors the upstream switching (0.1-0.9 V)" in mode
    assert "~0.45 V" not in mode
