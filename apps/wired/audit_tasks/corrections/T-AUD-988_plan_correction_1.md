# T-AUD-988 plan correction 1 (Cowork, 2026-12-16)

The plan in `progress_notes/T-AUD-988.md` is approved with one addition. Second review:
`C:/4DApp/recheck/reviews/T-AUD-988_plan_review.md` (read-only Opus 5.5 medium, PROCEED; it re-ran (a)-(d), the
red state on BASE and the three mutants in memory).

- **S1 (R5(b) reading hc 300 -> 310): upheld.** At hc 300 the reading is also LEAN_MIXTURE, which outranks GDI carbon
  (`_candidate_rank`, T-AUD-987). hc 310 tests the R2 gate, not the rank. Lost: a promotion rule (R2 rules a drop only).
- **N1 (binding): an INVALID high-idle reading is not clearing evidence.** The helper also requires
  `sample_validity(reading_high) != SampleValidity.INVALID`; an all-zero `reading_high` gets the lambda 1.0 sentinel
  and today would count as "clearing". Add R5 case (g): the (b) idle reading with `reading_high` all zero, GDI -> not
  `GDI_INTAKE_VALVE_CARBON` (1 case, n = 18, step 2 after-count 560). Mutant: drop the validity check -> (g) fails.
- Everything else as planned (gate in `resolution.apply_differentiators`, two cited keys, the R1 re-pin).
