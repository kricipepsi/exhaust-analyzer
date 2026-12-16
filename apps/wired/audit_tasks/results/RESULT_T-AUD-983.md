# Result

## Status
completed

## Summary
`gaslab.ranking.rank_candidates` and `classify_top3` now take the keyword `fuel_trim: float | None = None`. `rank_candidates` passes it to `_definitive_match` and `_resolve_candidates`, then calls `rule_engine._separate_o2_bias_high_by_trim` before the fallback, as `classify()` does. The ranked head now equals `classify()` for the lean idle reading (LEAN_MIXTURE without trim, O2_SENSOR_BIASED_HIGH at -15 %) and for the NARROWBAND leak reading (EXHAUST_AIR_LEAK, no sensor fault).

## Files changed
- `labs/gaslab/gaslab/ranking.py` (R1, R2; 9+/2-)
- `labs/gaslab/tests/unit/test_t_aud_983_rank_trim.py` (NEW, 5 cases)
- `apps/wired/audit_tasks/progress_notes/T-AUD-983.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-983.md`

## Commands executed
First action, Preconditions, Verification 1-4 (verbatim from the task), a base probe of rank/classify/top3, a red-gate run, a mutant run (separator line deleted with sed, then restored), py_compile, `py -m ruff check` (+ `--select S`), pyright, import sanity, `audit/tools/isolation.py`, and `audit/scratch/C3/test_c3_probes.py` on base and fixed ranking.py.

## Validation evidence
- Step 1: `5 passed in 0.62s` (base: `5 failed`. 2 × AssertionError O2_SENSOR_BIASED_HIGH vs LEAN_MIXTURE, 2 × TypeError on `fuel_trim`, 1 × sensor fault still ranked).
- Step 2: `419 passed, 1 skipped, 4 deselected in 36.78s`, no failed/error (base `414 passed, 1 skipped, 4 deselected`).
- Step 3: `6` (base `0`).
- Step 4: empty after the last commit (see the Branch/log section).
- Mutant: `3 failed, 2 passed`. The (a) and (c) cases fail.
- ruff clean. pyright 0 errors. Import `ok`. isolation `violations: 0`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Verification 1-4 outputs above |
| 2 | MET | red-gate run on BASE ranking.py: `5 failed`, lines in note § Red gate |
| 3 | MET | `git show --stat 090402a7`: ranking.py + new test; the last commit holds only the note and RESULT |

## Decisions the task did not specify
- BASE is `9129bfbb` (the authoring commit after P2's `f76ea9e9`; docs only, and the suite count is the same). I recorded it as BASE and wrote no blocker.
- `classify()` passes `validity=` to `_definitive_match` as well. I did not add it: R2 says "no other change".
- I split the long `_definitive_match` call over three lines to stay in the file's line style.
- Test (c) asserts `_HIGH not in ranked` before `ranked[0]`, so the base failure is the intended one (on base, ranked[0] is already EXHAUST_AIR_LEAK).

## Pre-existing changes preserved
None existed (`git status --porcelain` was empty at First action).

## Rollback
`git revert <docs commit> 090402a7` on `audit-T-AUD-fixes-20261211`.

## Remaining risks or uncertainties
- Existing callers that pass no trim (the T-AUD-673/675 probes) now get O2_SENSOR_BIASED_HIGH dropped when a lean state co-matches. This is the intended parity. `audit/scratch/C3/test_c3_probes.py` is unchanged (6 failed / 13 passed both ways, pre-existing). The `audit/logic_20261213` probes were not run.
- Ranking still does not receive `validity` the way classify() does (see above).
- baseline.sh: NOT RUN.

## Branch and log
audit-T-AUD-fixes-20261211
090402a7 fix(T-AUD-983): rank_candidates/classify_top3 take fuel_trim and apply the classify() O2-bias trim rule
(+ the docs commit that adds this note and RESULT)
