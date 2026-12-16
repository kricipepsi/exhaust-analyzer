# T-AUD-979 — reviewer sidecar

### Verified context ###
1. Observed 2026-12-15 (survey, `recheck/scratch/fam971/`): LEAN co2 max 13.6 alone leaves the suite green
   (`384 passed`) but the lean readings 13.5/2.5, 13.4/2.6, 13.2/2.9 (hc 100, co 0.05, nox 100) classify
   `O2_SENSOR_BIASED_HIGH` on WIDEBAND DNA (test kept at `recheck/scratch/fam971/test_t_aud_979_lean_co2.py`).
2. Observed: `_calibrate_o2_bias_high_bounds` (WIDEBAND) sets o2 max 3.5, lambda 1.12-1.18; `_candidate_rank` ranks
   by `_ranking_specificity` (narrower first).
3. Observed: dry mass balance (`recheck/scratch/tools_20261215/gas_balance.py`): lambda 1.12 -> CO2 13.59, O2 2.39;
   lambda 1.13 -> CO2 13.47, O2 2.56; lambda 1.15 -> CO2 13.22, O2 2.90.
4. Observed: GASWIKI-05 `FAULT_O2_SENSOR_BIASED_HIGH` discriminator: "negative fuel trims"; 963-Q15 box o2 1.1-5.5,
   co2 11.3-14.6, lambda 1.05-1.33. 975 alone (o2 1.1-5.5 etc.) failed 7 suite tests in the survey.

### Rulings and the tradeoff that lost ###
- 979 joins the O2-high widening of 975 (one pair, one pass line); 975 keeps O2-low vs RICH; EGR_STUCK_OPEN co -> new
  row T-AUD-982. Lost: one 975 row with three separations (strict split).
- Without trim evidence LEAN_MIXTURE wins: a leak called a sensor fault costs a part swap. Lost: specificity ranking,
  which picks the narrower sensor box.
- T-AUD-981 (calibrated static audit) closed superseded: the test's specificity filter would drop the pair.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | DEFERRED | NEW test file absent on base |
| step 2 | SIMULATED | base `384 passed, 1 skipped, 4 deselected`; survey copy: LEAN co2 13.6 alone `384 passed`; with the 975 O2-high box also `7 failed` (`recheck/scratch/fam971/results.txt`); the R2 separator is the plan's, so the after count is DEFERRED to the plan |
| step 3 | DEFERRED | no `T-AUD-979` marker on base |
| step 4 | DEFERRED | see Verification |

### Exclusivity ###
Touches the ontology and rule_engine: no other gaslab row runs at the same time (971-975 share the file).

### Progress hook ###
T-AUD-979: lean readings stay LEAN_MIXTURE; O2_SENSOR_BIASED_HIGH needs negative trim; R1 bounds moved.

### Cold read ###
skipped, plan-gated: Plan REQUIRED.

### Correction history ###

- 2026-12-15 plan correction 1 (C1-C3): `corrections/T-AUD-979_plan_correction_1.md`; P2 command -A7 -> -A9 (B91).
