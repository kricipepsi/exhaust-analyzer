# Sidecar: T-AUD-972 (Cowork, 2026-12-16)

### Verified context ###
- Box today: `gas_lab_ontology.yaml:201-213` CATALYST_NOT_LIGHTING_OFF hc 75-125, co 0.5-0.9, co2 13.5-14.5,
  o2 0.3-0.7, lambda 0.995-1.005, dna_gate has_catalyst.
- RULING_963 `external_research/RULING_963_20261215.md:64` (963-Q13): CO 0.5-2.0, HC 75-400, O2 0.3-1.7,
  CO2 12.5-14.7, lambda 0.98-1.02.
- Samples (gas_balance.brettschneider): 1.2/13.6/0.9/200 -> lambda 0.998, sum 15.7; 0.8/14.0/0.6/150 -> 0.998, 15.4.
- WORN_ENGINE `:296-305` o2 0.0-0.3 shares the o2 0.3 edge with the catalyst box.

### Rulings and the tradeoff that lost ###
- Bounds = the 963-Q13 band. Lost: keeping the narrow box (it misses most of the ruled band).
- Separation left to the plan (Plan REQUIRED). Lost: Cowork choosing an edge now without the plan's per-reading trace.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | DEFERRED | NEW test file absent on base |
| step 2 | SIMULATED | base `452 passed, 1 skipped, 4 deselected` at `f168d0b5`; throwaway worktree with R1 only: `2 failed, 450 passed` (`test_collision_audit_no_unresolved_overlaps` extra pair CATALYST_NOT_LIGHTING_OFF/TIMING_RETARDED; `test_each_hard_signature_appears[WORN_ENGINE-None]`); the after count is DEFERRED to the plan |
| step 3 | DEFERRED | no `T-AUD-972` marker on base |
| step 4 | DEFERRED | see Verification |

### Exclusivity ###
gas_lab_ontology.yaml, gaslab tests and fixtures. No parallel row runs.

### Progress hook ###
T-AUD-972: CATALYST_NOT_LIGHTING_OFF box to 963-Q13 without new collisions.

### Cold read ###
skipped, plan-gated: Plan REQUIRED.

### Correction history ###
(none)
