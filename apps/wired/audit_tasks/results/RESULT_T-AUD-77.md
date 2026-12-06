# Result

## Status
completed

## Summary
Ruling T-AUD-76 applied to the v1 `obd_live_pids` `longft1` gates in `labs/comlab/comlab/config/global_fault_registry.json`:
ERR-RM-003 -15.0 → -10.0, ERR-RM-004 -12.0 → -10.0, ERR-RM-007 -20.0 → -23.0 (operator `LESS_THAN_OR_EQUAL` kept).
Cowork's test `test_t_aud_77_rich_trim_gates.py` added unchanged. Red `3 failed, 4 passed` → green `7 passed`; all suites
and the corpus equal P2.

## Files changed
- `labs/comlab/comlab/config/global_fault_registry.json` (3 lines, in place)
- `labs/comlab/tests/unit/test_t_aud_77_rich_trim_gates.py` (new, byte-identical to the recheck copy)
- `apps/wired/audit_tasks/progress_notes/T-AUD-77.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-77.md` (untracked)
- `C:/4DApp/recheck/T-AUD-77/after_impl.json` (runtime output of step 3)

## Commands executed
First action and Preconditions (verbatim); `cp` + `cmp` of the test; red run of the new test; `sed -i` on lines
1175/1205/1270; `py -m ruff check` on the test; Verification steps 1-3 (before commit) and 4 (after commit) verbatim;
`git add <2 paths>`; `git commit`.

## Validation evidence
- step 1: `557 passed, 5 skipped in 2.28s`; `621 passed in 10.82s`
- step 2: `193 passed in 8.33s`; `7 passed in 0.41s`
- step 3: `changed 0 of 314` / `family accuracy 223 of 314 (before 223)` / `gained 0 lost 0`
- step 4: no output
- previous decisive failure absent: the new test was `3 failed, 4 passed` (FAILED RM-004@-11, RM-003@-13, RM-007@-21)
  before the edit; now `7 passed`.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | steps 1-3 output above equals P2 |
| 2 | MET | step 4 printed nothing (grep exit 1) |
| 3 | MET (with recorded interpretation) | commit `b717d09` holds the 2 R2 files; `git status --porcelain` after it shows only this task's note/RESULT as `??` |

## Decisions the task did not specify
- Criterion 3 "status empty after the commit" vs untracked note/RESULT deliverables in the clone: committed only the R2
  files (R2 / criterion 3 "holds the two files"); note and RESULT left untracked for Cowork, as for prior rows.
- Step 4 run after the commit (it diffs `fix/T-AUD-74..HEAD`); an equivalent working-tree diff check was run before.

## Pre-existing changes preserved
Tree was clean at start (`git status --porcelain` empty); nothing to preserve.

## Rollback
Revert with `git -C C:/4DApp/repo revert b717d09` on `fix/T-AUD-77`
(or drop the branch tip; not pushed).

## Remaining risks or uncertainties
- The corpus has no case these gates change (P2), so the new bounds are covered only by the unit test.
- Not pushed (Cowork pushes).

## Branch and log
```
$ git -C repo branch --show-current
fix/T-AUD-77
$ git -C repo log --oneline fix/T-AUD-74..HEAD
b717d09 fix(T-AUD-77): G5b rich LTFT gates per ruling T-AUD-76 (RM-003/RM-004 <= -10, RM-007 <= -23)
b2103ec T-AUD-77 authored (G5b rich LTFT gates, tier 3, rehearsed)
```
