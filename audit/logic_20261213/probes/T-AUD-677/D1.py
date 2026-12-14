"""Probe D1 (T-AUD-677): a selected symptom is dropped from raw_inputs when dna_module is unticked (Lead L1)."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]


def main() -> int:
    sys.path.insert(0, str(ROOT / "apps/ui"))
    from ui_payload import build_diagnose_payload

    widgets = {
        "vin": "",
        "dna_module": False,
        "triage_tier_1": "🔧 Rough Idle / Shudder",
        "triage_tier_2": "Surging / hunting idle",
        "triage_occurs_during": "Always",
        "triage_engine_state": "Running",
    }
    raw = build_diagnose_payload(widgets)
    if "triage" not in raw:
        print("REPRO D1 raw_inputs has no 'triage' for a selected symptom with dna_module=False "
              "vs triage preserved regardless of dna_module (CHARTER B1)")
        return 0
    print(f"NOREPRO D1 triage={raw['triage']}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
