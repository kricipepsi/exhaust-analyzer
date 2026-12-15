# T-AUD-877 — authoring sidecar (Windows Cowork, 2026-12-15, day)

Input: ledger row T-AUD-877 (triage S4, T-AUD-777 D4). Tier 2, Opus 5.5 medium headless (agy out). Plan NONE.

### Verified context ###
1. Probe(s) T-AUD-777/D4 print REPRO on the branch tip at authoring (after T-AUD-963).
2. Baselines at authoring: registry `763 passed, 5 skipped`.

### Rulings and the tradeoff that lost ###
- R1 follows the triage row. R3 allows a defect-pin re-pin. Lost: hand back on every pin.
- 877: blank expectation, curated CSV untouched (its NEW- rows are authored). Lost: regenerate the CSV.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | probe base REPRO |
| step 2 | RAN | suite base `763 passed, 5 skipped` |
| step 3 | DEFERRED | see Verification |
| step 4 | DEFERRED | see Verification |

### Exclusivity ###
labs/comlab/registry/tools/build_corpus.py; labs/comlab/registry/tests/test_t_aud_777_d4.py.

### Progress hook ###
T-AUD-877: build_corpus: synthesized NEW- placeholder rows carry no named-fault expectation.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
