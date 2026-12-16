# T-AUD-974 plan correction 1 (Cowork, 2026-12-16)

The plan in `progress_notes/T-AUD-974.md` is approved with these rulings (second-model plan review `C:/4DApp/recheck/reviews/T-AUD-974_plan_review.md`, RETHINK on the filter placement, folded in below) on
the two soft findings.

- **S1 (EGR_STUCK_OPEN / RICH_MISFIRE on the co == 0.5 face): upheld as planned.** The pair goes into the exact
  `gate_exposed_t_aud_934` set with a T-AUD-974 comment naming T-AUD-982 (EGR_STUCK_OPEN co max). Lost: a
  REASONING_RESOLVED entry naming a rule that does not resolve the pair.
- **S2 (low-HC RICH_MISFIRE by bound matching at lambda >= 1.0): ordered fix, binding.** The R2 HC gate must hold in
  bound matching too, so the box and the rule agree and the result does not hang on `_candidate_rank` (T-AUD-987).
  In `rule_engine.py`, a `RICH_MISFIRE` candidate from bound matching is dropped when `lambda_chem(reading)` is at or
  above `rich_lambda_max` and `reading.hc` is not above `rich_ndir_hc_min` (the same two grammar keys, no new literal).
  Put it inside `_matching_fault_candidates` (the step `classify()` and `ranking.rank_candidates()` share), with a
  T-AUD-974 comment, so both public paths drop the candidate (plan review F1: a filter beside the trim separators
  in `classify()` never reaches `ranking.py:263-265`). Add R5 case (f): one valid reading from the
  plan's 15 grid readings (co 6.0, hc <= 1000, lambda 1.0-1.19), both sensors, not `RICH_MISFIRE` (2 cases, n = 14,
  suite after-count 518); each (f) case also asserts `RICH_MISFIRE` is absent from `rank_candidates(...)` for the
  same reading. Add a mutant: drop the filter -> (f) fails on both assertions. The plan's "Remaining risks" line on rank
  dependence then names only the face readings.
- **Mutant copies:** `impl_guard` refuses writes under `C:/4DApp/recheck/` (T-AUD-971 A3). Run the mutants in memory
  (patched ontology dict or monkeypatched function in a stdin script), as T-AUD-971 did.
- Everything else as planned.

Lost alternative for S2: accept the rank-dependent result and leave it to T-AUD-987 (a box that disagrees with its
own rule is a defect this row introduces).
