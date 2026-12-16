# T-AUD-887 — authoring sidecar (Windows Cowork, 2026-12-15, day)

Input: ledger row T-AUD-887 (triage S5, T-AUD-671 D14). Tier 1, Opus 5.5 medium headless (agy out). Plan NONE.

### Verified context ###
1. Probe(s) T-AUD-671/D14 print REPRO on the branch tip `0db20ebd` at authoring (`recheck/scratch/base_20261215n.txt`).
2. Baselines at authoring: ui `165 passed`; comlab `1273 passed, 5 skipped`.

### Rulings and the tradeoff that lost ###
- R1 follows the triage row. R3 allows a defect-pin re-pin. Lost: hand back on every pin.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | probe base REPRO |
| step 2 | RAN | suite base `165 passed` |
| step 3 | RAN | suite base `1273 passed, 5 skipped` |
| step 4 | DEFERRED | see Verification |

### Exclusivity ###
apps/ui/ui_payload.py, labs/comlab/comlab/schemas/vocabulary.py; apps/ui/tests/test_t_aud_671_d14.py.

### Progress hook ###
T-AUD-887: The routing notice does not claim a cold-start down-weight that no code applies.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
