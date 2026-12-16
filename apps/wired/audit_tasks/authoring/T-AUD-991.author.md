# Sidecar: T-AUD-991 (Cowork, 2026-12-16)

### Verified context ###
- `ranking.py:263-265` runs `_matching_fault_candidates`, `_resolve_candidates`, `_separate_o2_bias_high_by_trim`.
- Probe on `9ec3615f` (NARROWBAND, hc 80): for co 6.81/3.69/2.55 and trim None/+15/-15, `rank_candidates` order is
  always `['O2_SENSOR_BIASED_LOW', 'RICH_MIXTURE']`; `classify` gives RICH_MIXTURE for None and -15.

### Rulings and the tradeoff that lost ###
- Mirror the classify() call in ranking.py. Lost: one shared post-resolution helper (touches rule_engine and every
  caller; a bigger change than the defect).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | DEFERRED | NEW test file absent on base |
| step 2 | SIMULATED | base `518 passed, 1 skipped, 4 deselected` (Cowork run after T-AUD-974); +24 from the new file |
| step 3 | SIMULATED | base `0` (grep) |
| step 4 | DEFERRED | after commits |

### Exclusivity ###
ranking.py and one new test. No parallel row.

### Progress hook ###
T-AUD-991: rank_candidates applies the O2-bias-low trim separator like classify().

### Cold read ###
skipped, plan-gated: no trigger (no contradiction grep hit, not patched).

### Correction history ###
