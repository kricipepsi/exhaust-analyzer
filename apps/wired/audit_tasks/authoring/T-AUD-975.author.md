# Sidecar: T-AUD-975 (Cowork, 2026-12-16)

### Verified context ###
- Box today: `gas_lab_ontology.yaml:267-276` O2_SENSOR_BIASED_LOW co 0.5-3.0, co2 13.0-16.0, lambda 0.5-1.0.
- RICH_MIXTURE `:111-120` co 0.5-15.0, co2 0-13.0, lambda 0.5-0.97.
- Wideband calibration `rule_engine.py:204-227` co 5-8, lambda 0.77-0.85.
- Wiki `05_fault_atlas_part_a.md:109` (963-Q16): lambda 0.80-0.95, CO 1.8-7.6, CO2 10.3-14.1, O2 0-0.3, trims positive.
- RULING_963 `external_research/RULING_963_20261215.md:67`: Q16 CONFIRMED (direction).
- Mass balance (gas_balance.py burn, hc 150): lambda 0.80 CO 7.61 / CO2 10.33; 0.95 CO 1.81 / CO2 14.13 (matches Q16).
- The 979 separator `rule_engine.py:484-502` is the pattern.

### Rulings and the tradeoff that lost ###
- Separator = fuel trim, mirror of 979. Lost: a gas-only separation (the two boxes hold the same rich exhaust).
- Threshold +5.0 derived from the box edge lambda 0.95 (5 % enrichment). Lost: a research prompt for a published
  positive-trim band (the direction is confirmed; the magnitude follows from the cited lambda band).
- No trim -> chemistry wins. Lost: sensor-first (a part swap for a fuel-system fault is the costly error).
- Wideband calibration kept. Lost: recalibrating it in this row (v2 q6 band still cited; one change at a time).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | DEFERRED | NEW test file absent on base |
| step 2 | SIMULATED | base at authoring `425 passed, 1 skipped, 4 deselected`; throwaway worktree with R1 bounds only: `2 failed, 423 passed` (`test_rule_engine.py::test_o2_bias_calibrated_by_sensor_type`, `::test_o2_bias_default_when_type_absent`); the plan must name both and the R2 effect, so the after count is DEFERRED to the plan |
| step 3 | DEFERRED | no `T-AUD-975` marker on base |
| step 4 | DEFERRED | see Verification |

### Exclusivity ###
gas_lab_ontology.yaml, rule_engine.py, gaslab tests. No parallel row touches gaslab.

### Progress hook ###
T-AUD-975: O2_SENSOR_BIASED_LOW vs RICH_MIXTURE separated by fuel trim.

### Cold read ###
skipped, plan-gated: Plan REQUIRED.

### Correction history ###
- 2026-12-16 plan approved (PROCEED, Opus 5.5 high plan review). C1 tracked by T-AUD-971. Lost: plan correction dropping LOW on every no-trim reading (would make the box unreachable without trim, against R2 wording and A1).
