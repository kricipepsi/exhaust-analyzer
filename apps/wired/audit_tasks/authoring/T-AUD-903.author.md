# T-AUD-903 — authoring sidecar (Windows Cowork, 2026-12-15, day)

Input: ledger row T-AUD-903 (triage S6, T-AUD-775 D8 (twin T-AUD-778 D11)). Tier 1, Opus 5.5 medium headless (agy out). Plan NONE.

### Verified context ###
1. Probe(s) T-AUD-775/D8, T-AUD-778/D11 print REPRO on the branch tip `0db20ebd` at authoring (`recheck/scratch/base_20261215n.txt`).
2. Baselines at authoring: registry `771 passed, 5 skipped`; comlab `1288 passed, 5 skipped`.

### Rulings and the tradeoff that lost ###
- R1 follows the triage row. R3 allows a defect-pin re-pin. Lost: hand back on every pin.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | probe base REPRO |
| step 2 | RAN | probe base REPRO |
| step 3 | RAN | suite base `771 passed, 5 skipped` |
| step 4 | DEFERRED | see Verification |
| step 5 | RAN | suite base `1288 passed, 5 skipped` |
| step 6 | DEFERRED | see Verification |

### Exclusivity ###
labs/comlab/registry/schema_v2.py, labs/comlab/comlab/schemas/vocabulary.py; labs/comlab/registry/tests/test_t_aud_775_d8.py.

### Progress hook ###
T-AUD-903: Registry `DTCRoutingTag` holds exactly DTCLab's 17 values, and no docstring says 19.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
