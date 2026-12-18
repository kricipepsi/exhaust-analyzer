# T-AUD-869 — authoring sidecar (Windows Cowork, 2026-12-16, day)

Input: ledger row T-AUD-869 (T-AUD-775 D7). Tier 1, agy lane gemini-4-neon-medium. Plan NONE. Evidence: `recheck/scratch/evid_20261216_A.md`, `_B.md`, `_C.md`.

### Verified context ###
1. Probe(s) T-AUD-775/D7 print REPRO on the branch tip `1b055626` at authoring (evidence files above).
2. Baselines at authoring (`recheck/scratch/base_20261216e.txt`): registry `774 passed, 5 skipped`; comlab `1293 passed, 5 skipped`.

### Rulings and the tradeoff that lost ###
- R1 follows the source and the ruling below. R3 allows a defect-pin re-pin. Lost: hand back on every pin.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | probe base REPRO |
| step 2 | RAN | suite base `774 passed, 5 skipped` |
| step 3 | DEFERRED | see Verification |
| step 4 | RAN | suite base `1293 passed, 5 skipped` |
| step 5 | DEFERRED | see Verification |

### Exclusivity ###
labs/comlab/registry/schema_v2.py; labs/comlab/registry/tests/test_t_aud_869_base_above_ceiling.py.

### Progress hook ###
T-AUD-869: Registry `Rule` rejects `base_weight > confidence_ceiling` with a `ValueError`.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
