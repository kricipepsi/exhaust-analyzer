# T-AUD-884 — authoring sidecar (Windows Cowork, 2026-12-15, day)

Input: ledger row T-AUD-884 (triage S5, T-AUD-780 D4). Tier 2, Opus 5.5 medium headless (agy out). Plan NONE.

### Verified context ###
1. Probe(s) T-AUD-780/D4 print REPRO on the branch tip `0db20ebd` at authoring (`recheck/scratch/base_20261215n.txt`).
2. Baselines at authoring: ui `165 passed`.

### Rulings and the tradeoff that lost ###
- R1 follows the triage row. R3 allows a defect-pin re-pin. Lost: hand back on every pin.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | probe base REPRO |
| step 2 | RAN | suite base `165 passed` |
| step 3 | DEFERRED | see Verification |

### Exclusivity ###
apps/ui/app.py; apps/ui/tests/test_t_aud_780_d4.py.

### Progress hook ###
T-AUD-884: UI Mode $06 monitor rows keep their values after a delete.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
