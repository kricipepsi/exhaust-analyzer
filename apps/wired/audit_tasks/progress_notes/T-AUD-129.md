# T-AUD-129 — GASLab test-point bands to `IDLE_RPM_SOLUTION.md` (inline, Cowork; tier 1, docs)

Branch `fix/T-AUD-129` from `fix/T-AUD-128`.

## Survey (re-scope)
GASLab code holds no RPM band: `EngineStateBucket` (`gaslab/contracts.py`) is labels only, and the "2500 RPM" texts in
`gas_lab_ontology.yaml`, `resolution.py`, `process.py` and `rule_engine.py` name the high-idle reading, which is
inside the new default 2500-3000 (grep of 2200|2600|2800|3500|4500 with rpm|idle over `gaslab/`: no hit). The old
bands live only in `docs/GAS_VOCABULARY.md` (bucket table) and `wiki/02_combustion_foundations.md` §2.7 and its
relation lines. So this row is the GASLab docs slice of the idle-RPM change; T-AUD-131 keeps the other labs.
Lost: a code row (nothing to change).

## Edits
- `docs/GAS_VOCABULARY.md`: the three band cells (curb idle per vehicle ± 10 %, else 650-900; high idle per vehicle
  ± 10 %, else 2500-3000, never below 2000, EU two-speed source; stress idle = DNA target ± 10 % with its chain).
- `wiki/02_combustion_foundations.md` §2.7 table and the two `CONCEPT_RPM_BUCKET` relation lines: same values; the
  high-idle source becomes 96/96/EC (≥ 2000 min⁻¹) and UK MOT / DE AU 2500-3000 in place of SAE J1667 / BAR (US).
- Sources: T-AUD-126 CONFIRMED (R51 03, 96/96/EC floor, MOT, AU) — `reviews/RULING_SOURCING_20261206.md`.

## VERIFICATION GATE
- gaslab `280 passed, 2 skipped, 4 deselected` (unchanged; docs only).
- `grep -rnE "2200|3500.?.?4500"` over `labs/gaslab/docs labs/gaslab/wiki` with rpm|idle: 0.
- Old line citations remain only in history (`audit/drift/2026-11-05_DRIFT_REPORT_gaslab.md`, `T-GASA-15.md`,
  `planning/doc_conformance/reports/gaslab__deepseek.md`).

## Time
phase | minutes
---|---
survey + edit + verify | 7
