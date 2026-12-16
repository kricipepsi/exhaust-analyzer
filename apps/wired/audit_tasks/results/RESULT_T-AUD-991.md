# Result

## Status
partial

R1 and the 24-case parity test are done and committed. Verification step 2 is `1 failed, 541 passed`, not
`542 passed`. A pre-existing test (`test_t_aud_673_d12_rank_passes_dna.py`) relied on the gap R1 closes. That test is
outside the write scope, so it was not edited. This is a soft blocker: `progress_notes/T-AUD-991.blocker.json`.

## Summary
`rank_candidates()` now calls `_separate_o2_bias_low_by_trim(candidates, fuel_trim)` after the high-bias separator, in
the same order as `classify()` Step 4. For the T-AUD-975 rich readings with no trim, the ranked list no longer leads
with O2_SENSOR_BIASED_LOW. New test `test_t_aud_991_ranking_trim_parity.py` has 24 cases (2 sensors x 4 readings x
trim None/-15/+15). It checks that the ranked first equals `classify()[0]` and that the signature classify() dropped is not ranked.

## Files changed
- `labs/gaslab/gaslab/ranking.py` (+2: import, call)
- `labs/gaslab/tests/unit/test_t_aud_991_ranking_trim_parity.py` (new)
- `apps/wired/audit_tasks/progress_notes/T-AUD-991.md`, `T-AUD-991.blocker.json` (new)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-991.md` (new)

## Commands executed
First action, Preconditions, the P1 greps, Verification steps 1-4 on BASE and after the edit, a base probe of the
24 cases, the red gate, py_compile, ruff (plain and `--select S`), pyright, the deployed-layout import check, and the blocker validator.
All commands and outputs are in the note.

## Validation evidence
- Step 1: BASE `no tests ran`; after `24 passed in 0.48s`.
- Step 2: BASE `518 passed, 1 skipped, 4 deselected`; after `1 failed, 541 passed, 1 skipped, 4 deselected`
  (FAILED `tests/unit/test_t_aud_673_d12_rank_passes_dna.py::test_ranked_candidates_agree_with_classify`).
- Step 3: BASE `0`; after `2`.
- Step 4: see the git block below.
- The previous decisive failure is gone: base probe NARROWBAND co 6.81, no trim, ranked
  `['O2_SENSOR_BIASED_LOW', 'RICH_MIXTURE']` against classify RICH_MIXTURE. Now all 24 parity cases pass.
- pyright `0 errors`; ruff all passed; `--select S` S101 only (same as the twin test); `IMPORT_OK`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | NOT MET | Steps 1, 3, 4 give the after-state; step 2 gives `1 failed, 541 passed` (T-AUD-673 test, soft blocker) |
| 2 | MET | Red gate on BASE: `15 failed, 9 passed`, including all 8 NARROWBAND None/-15 cases (`assert 'O2_SENSOR_BIASED_LOW' == 'RICH_MIXTURE'`) |
| 3 | MET | `git -C repo show --stat` for both commits: only the named paths, plus the header-authorised `.blocker.json` |

## Decisions the task did not specify
- How to find "the signature classify dropped": take the pair {RICH_MIXTURE, O2_SENSOR_BIASED_LOW}. When both survive
  `_resolve_candidates(_matching_fault_candidates(...))` (classify's pre-trim set), the one that classify() did not
  return is the dropped one.
- The new test imports `_dna` and the `_L0xx` readings from `test_t_aud_975_rich_vs_o2_low.py` (R2 names that `_dna()`).
  This keeps the readings in one place.
- R2's mutant statement is read as "at least the NARROWBAND None/-15 cases fail". 15 cases fail on BASE (see the note).
- The blocker JSON is committed in the last commit with the note.

## Pre-existing changes preserved
None existed: `git status --porcelain` was empty at First action.

## Rollback
`git -C C:/4DApp/repo revert <last commit> 1ffd59b5` on the task branch.

## Remaining risks or uncertainties
- The gaslab suite stays red until Cowork rules on the T-AUD-673 test. Likely fix: `fuel_trim=15.0` on its
  `rank_candidates` call (line 27). A probe shows this gives `['O2_SENSOR_BIASED_LOW']`.
- Out of scope, not fixed: `classify()` passes `validity=` to `_definitive_match`; `rank_candidates()` does not.
- `classify_top3()` was not probed directly. It reads `rank_candidates()`, so it inherits the fix.

## git

```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 84e30374..HEAD
8431ba86 docs(T-AUD-991): progress note, blocker record and result
1ffd59b5 fix(T-AUD-991): rank_candidates applies the O2_SENSOR_BIASED_LOW trim rule as classify() does
(plus the commit that adds this block: docs(T-AUD-991): RESULT git block)
$ git -C repo status --porcelain   (before this block)
```
