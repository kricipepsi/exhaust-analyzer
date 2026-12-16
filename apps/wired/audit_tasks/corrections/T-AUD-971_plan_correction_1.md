# T-AUD-971 plan correction 1 (Cowork, 2026-12-16)

The plan in `progress_notes/T-AUD-971.md` is approved with the one change below. Second review:
`C:/4DApp/recheck/reviews/T-AUD-971_plan_review.md` (read-only Opus 5.5 high, RETHINK on one finding). Cowork
re-derived the finding: `rule_engine.py:270` skips every fault whose `operating_state` is not the current engine
state, and all 34 ontology faults are `STABILIZED_IDLE`.

- **F1 (fix, binding).** `_is_undiluted_lean_mixture` also takes `engine_state` and returns False unless
  `engine_state.value` equals the LEAN_MIXTURE entry's `operating_state`. Without this, a leak reading at
  `REGULATORY_HIGH_IDLE` or `STRESS_IDLE` skips the leak arm, finds no box and becomes `UNCLASSIFIED`.
  Add R6 case (e): the (c) reading hc 100, co 0.45, co2 13.2, o2 2.9, nox 50 at `REGULATORY_HIGH_IDLE` and at
  `STRESS_IDLE`, both sensors, stays `EXHAUST_AIR_LEAK` (4 cases, so n = 29 and the step 2 after-count is
  467 + 29 + 4 = 500). Add a mutant: drop the state check, (e) fails.
- **Kept as planned:** S1 (m = 4), S2 (case b2), the R4 condition otherwise, the R2/R3 test moves (the VRDR manual
  probe hc 301 -> 600 included), the R5 table.
- **CAM_TIMING_RETARDED_MAP / RICH_MIXTURE flag:** base behaviour, rank-decided; Cowork adds it to T-AUD-987. No
  change in this row.
- **A2** (`tests/fixtures/synthetic_grid.py:58` stale comment): Cowork fixes it after this row.

Lost alternative: return the plan for a rewrite (one fix, fully specified by the review; a second plan round costs
more than it finds).
