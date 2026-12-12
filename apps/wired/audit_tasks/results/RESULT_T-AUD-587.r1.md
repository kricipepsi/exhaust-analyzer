# Result

## Status
blocked

## Summary
R1, R2 and R3 were implemented exactly as ruled and behave as specified. The 7 new tests are red on the base for (a)-(d)
and (f) and green after the edits. M1-M6 each fail their named test. The v7 corpus moves exactly the three P2 cases.
But R2 fails one pre-existing test: `labs/comlab/tests/unit/test_t_aud_203_decel_co_not_cat.py::test_decel_co_does_not_mark_catalyst_failed[0.8-True-CF-002-0.801]`.
That test pins CF-002 at 0.801 through the C2 failed-catalyst boost, which is the membership R2 removes. The task does
not authorise an edit to that test, and R6 makes a failing pre-existing test a hard hand-back. I stopped, made no
commit, archived the edits under `C:/4DApp/recheck/T-AUD-587/`, and returned the tree to base.
Record: `progress_notes/T-AUD-587.blocker.json` (validator `OK`).

## Files changed
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-587.md` (new, untracked)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-587.blocker.json` (new, untracked; authorised by the header)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-587.md` (this file, untracked)
- `integration_shim.py` and the new test: edited, then restored or removed. Archived outside the clone:
  `C:/4DApp/recheck/T-AUD-587/T-AUD-587_r1r2.patch`, `edited_shim.py`, `test_t_aud_587_nf001_trim_cf002_c2.py`,
  `mutants587.py`.

## Commands executed
- First action, Preconditions, baseline steps 1, 2, 5, 6 and base corpus run (`BASE_RUN: 20261212_112504`).
- New test file on base; R1+R2 applied by exact string replacement; mutant script M1-M6; py_compile, ruff, ruff -S, pyright.
- Verification steps 1-4 after the edits.
- `pytest -q registry tests | grep FAILED` to name the failure; the same test file on the restored base (`16 passed`).
- `git restore labs/comlab/registry/integration_shim.py`; `rm` of the new test after `cmp` with its archive.

## Validation evidence
- Baseline: step 1 `1066 passed, 5 skipped`; step 2 `212 passed`; step 5 four `CLAIMS OK`; step 6 `OK facts: 2079 facts,
  3797 claims; ... CONFIRMED 449, DESIGN_PARAMETER 756, OPEN 175, PARTLY 699`.
- After edits: step 1 `1 failed, 1072 passed, 5 skipped` (the failure above: `assert None == 0.801`); step 2 `212 passed`.
- Step 3 (run `20261212_112726`), before -> after: fault_family 62 -> 61, fault_code 91 -> 90, state 5 -> 2,
  confidence 95 -> 93, perception_gap 66 -> 66, demotion_note_contains 5 -> 5.
- Step 4: `CASE-015 NF-001 -> CF-002 0.8 FAIL -> PASS`, `EXT-232 NF-001 -> CF-002 0.8 FAIL -> FAIL`,
  `EXT-233 NF-001 -> VL-001 0.85 FAIL -> FAIL`, `compared 314`. P2 held exactly. No PASS -> FAIL, and no parallel relabel.
- Mutants: M1 -> (a),(b),(c),(d) fail; M2 -> (b); M3 -> (c); M4 -> (d); M5 -> (e); M6 -> (f).
- Steps 5-6 after the edits: NOT RUN. R5 was not reached.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | NOT MET | (a),(f) red on base, (a)-(g) green after, M1-M6 each red: met. Step 1 printed `1 failed` (test_t_aud_203 CF-002 row): not met |
| 2 | NOT MET | No commit; edits archived and reverted. With the patch applied, the diff covered only `integration_shim.py` plus the new test |
| 3 | MET | Step 4 lines, per-dimension counts before and after, and P2 held (above) |
| 4 | NOT RUN | Steps 5-6 not run after the edits (R5 not reached); baseline values recorded above |

## Decisions the task did not specify
- After the hard stop, I reverted the shim and removed the new test from the tree. Both are archived in `recheck/`.
  Reason: the branch and working tree are shared with parallel rows, and either file left in place makes their step 1
  red (the new test fails on the base).
- I wrote the mutants as a script (`mutants587.py`) that restores the file in `finally`. I did not edit by hand.

## Pre-existing changes preserved
- ` M apps/wired/audit_tasks/DISPATCH.md` was present at First action. It is not in this row's scope or in the step 7
  parallel list. I left it untouched.

## Rollback
Nothing to roll back: no commit, and the tracked files are at `e1edd98f`. To resume: `git -C C:/4DApp/repo apply C:/4DApp/recheck/T-AUD-587/T-AUD-587_r1r2.patch`
and copy the archived test into `labs/comlab/registry/tests/`.

## Remaining risks or uncertainties
- Cowork must rule on `test_t_aud_203_decel_co_not_cat.py`. The proposal is to authorise it and drop the
  `("CF-002", 0.801)` parametrize row, or to expect `None` for CF-002 at every index.
- After the edit is authorised: commit 1, R5 (dry run, `--apply`, facts build), commit 2, steps 5-7 and commit 3 are
  still owed.

Branch: `audit-T-AUD-fixes-20261211` (`git -C repo branch --show-current`). `git -C repo log --oneline e1edd98f..HEAD`:
empty (no commit).
