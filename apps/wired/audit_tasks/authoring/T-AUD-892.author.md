# T-AUD-892 — authoring sidecar (Windows Cowork, 2026-12-15, day)

Input: ledger row T-AUD-892 (triage S5, T-AUD-674 D17). Tier 1, Opus 5.5 medium headless (agy out). Plan NONE.

### Verified context ###
1. Probe(s) T-AUD-674/D17 print REPRO on the branch tip `0db20ebd` at authoring (`recheck/scratch/base_20261215n.txt`).
2. Baselines at authoring: obdlab `662 passed`.

### Rulings and the tradeoff that lost ###
- R1 follows the triage row. R3 allows a defect-pin re-pin. Lost: hand back on every pin.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | probe base REPRO |
| step 2 | RAN | suite base `662 passed` |
| step 3 | DEFERRED | see Verification |

### Exclusivity ###
labs/obdlab/obdlab/core/state_bucketing.py; labs/obdlab/tests/test_t_aud_674_d17.py.

### Progress hook ###
T-AUD-892: OBDLab bucketing logs `bucket_load_out_of_band` only when load is present.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
