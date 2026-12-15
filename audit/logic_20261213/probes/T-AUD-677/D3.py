"""Probe D3 (T-AUD-677): the UI tags every (rough_idle_shudder, constant_vibration_shudder) run "running_rough",
which the v7 corpus leaves blank on 250 of 307 such rows; on era1_005 the tag lifts MF-001 to a tie with the
winner (Lead L3)."""
from __future__ import annotations

import copy
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]


def main() -> int:
    for rel in ("apps/wired", "apps/ui", "apps/wired/v7"):
        sys.path.insert(0, str(ROOT / rel))
    from load_corpus import DEFAULT_CSV_PATH, row_to_raw_inputs  # pyright: ignore[reportMissingImports]
    from ui_payload import build_diagnose_payload
    from wired import diagnose

    with open(DEFAULT_CSV_PATH, encoding="utf-8") as fh:
        row = next(r for r in csv.DictReader(fh) if r["case_id"] == "era1_005")
    corpus = row_to_raw_inputs(row)
    ui_triage = build_diagnose_payload({
        "dna_module": True,
        "triage_tier_1": "🔧 Rough Idle / Shudder",
        "triage_tier_2": "Constant shudder / vibration",
        "triage_occurs_during": "Always",
        "triage_engine_state": "Running",
    })["triage"]
    tag = ui_triage.get("csv_primary_symptom")
    if tag is None or "csv_primary_symptom" in corpus["triage"]:
        print(f"NOREPRO D3 ui tag={tag!r} corpus tag={corpus['triage'].get('csv_primary_symptom')!r}")
        return 1
    tagged = copy.deepcopy(corpus)
    tagged["triage"]["csv_primary_symptom"] = tag

    def mf001(raw: dict) -> float | None:
        verdict = diagnose(raw).diagnostic_verdict
        return next((round(float(s.confidence_score or 0.0), 3) for s in verdict.differential_siblings
                     if s.fault_id == "MF-001"),
                    None)

    blank, ui = mf001(corpus), mf001(tagged)
    if blank != ui:
        print(f"REPRO D3 era1_005 MF-001 sibling confidence {ui} with the UI tag {tag!r} vs {blank} with the "
              "corpus's blank tag (symptom_prior.yaml: a blank tag is a neutral prior)")
        return 0
    print(f"NOREPRO D3 MF-001 {blank} both ways")
    return 1


if __name__ == "__main__":
    sys.exit(main())
