# T-AUD-983 — reviewer sidecar

### Verified context ###
1. Observed 2026-12-15 at `f76ea9e9` (Cowork probe, `classify` vs `rank_candidates` vs `classify_top3`):
   lean 13.5/2.5 WIDEBAND and NARROWBAND: classify `LEAN_MIXTURE`, ranked `['O2_SENSOR_BIASED_HIGH', 'LEAN_MIXTURE']`,
   top3 `[('sensor_fault', 0.8), ('lean_condition', 0.8)]`; leak 11.7/4.5 NARROWBAND: classify `EXHAUST_AIR_LEAK`,
   ranked `['EXHAUST_AIR_LEAK', 'O2_SENSOR_BIASED_HIGH']`; WIDEBAND ranked `['EXHAUST_AIR_LEAK']`.
2. Observed: `classify()` passes `fuel_trim` to `_definitive_match`, `_resolve_candidates` and
   `_separate_o2_bias_high_by_trim`; `ranking.py` has no `fuel_trim` (grep count 0). Only the T-AUD-673/675 probes
   and tests import `gaslab.ranking`.

### Rulings and the tradeoff that lost ###
- Reuse the rule_engine separator by import. Lost: a copy in ranking.py (two homes for one rule).
- Default `None` keeps every caller. Lost: a required parameter.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | DEFERRED | NEW test file absent on base |
| step 2 | RAN | base `414 passed, 1 skipped, 4 deselected` (2026-12-15 after T-AUD-979 acceptance) |
| step 3 | SIMULATED | base `grep -c fuel_trim ranking.py` = 0; after R1+R2: 2 parameters + 1 pass-through + 3 uses >= 6 |
| step 4 | DEFERRED | see Verification |

### Exclusivity ###
Touches ranking.py and one new test only; no other live row edits them.

### Progress hook ###
T-AUD-983: ranking.py threads fuel_trim and reuses the T-AUD-979 separator; ranked first = classify().

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
