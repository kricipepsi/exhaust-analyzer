# T-AUD-919 — authoring sidecar (Windows Cowork, 2026-12-15, overnight)

Input: ledger row T-AUD-919, narrowed to the GASLab registers (comlab/rest drift goes to a later row after 827/828).
Tier 2, Opus 5.5 medium headless (operator ruling for this session). Plan NONE. Register row: no second-model review
of code (no code); Cowork re-runs the gates.

### Verified context ###
1. Dry runs (no --apply) on HEAD after 824: gaslab-code base aade4365 moved 17 changed 0; gaslab-docs base aade4365
   moved 0; wiki base ef616265 moved 345 changed 6 re-keyed 255.
2. Baselines on HEAD: sweep -k "gaslab or facts" `7 failed, 1 passed, 41 deselected`; check_code_claims gaslab
   `CLAIMS FAIL 18 error(s)`; wikiaudit check_claims `CLAIMS FAIL 351 error(s)`.

### Rulings and the tradeoff that lost ###
- Resync with ids kept, never re-extract. Lost: re-extract (renumbers ids; FACT_MEMBERS keys facts by id).
- Split: GASLab registers only. Lost: one row for all registers (comlab code still moving under 827/828).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | base on HEAD: 7 failed, 1 passed, 41 deselected |
| step 2 | RAN | base: CLAIMS FAIL 18 error(s) |
| step 3 | RAN | base: CLAIMS FAIL 351 error(s) |
| step 4 | DEFERRED | clean for this row's files |

### Exclusivity ###
GASLab register CSVs only; no parallel row touches them.

### Progress hook ###
T-AUD-919: GASLab registers resynced; sweep gaslab/facts green.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
