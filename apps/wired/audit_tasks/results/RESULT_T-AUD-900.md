# Result

## Status
completed

## Summary
T-AUD-774 D9: the `PowerLossAnalytics` class docstring (`labs/comlab/comlab/analytics/power_loss_analytics.py:33`) now
gives the 8-cyl reference case as `-> 11.7%`. Before, it said `11.6%`. No code changed. The code returns `11.7`
(23.334 * 4 / 8 = 11.667, rounded once). The new test `labs/comlab/tests/test_t_aud_774_d9.py` pins the value and the docstring line.

## Files changed
- `labs/comlab/comlab/analytics/power_loss_analytics.py`: one docstring line (commit 1).
- `labs/comlab/tests/test_t_aud_774_d9.py`: NEW, 2 tests (commit 1).
- `apps/wired/audit_tasks/progress_notes/T-AUD-900.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-900.md` (commit 2).
- `apps/wired/audit_tasks/progress_notes/T-AUD-900.blocker.json`: soft-only record (`stopped: false`), validator `OK`. The header authorises it (commit 2).
- R3 re-pins: none. No existing test asserted the defect (`grep -rn "11\.[67]" labs/comlab/tests --include=*.py` gave no hits on BASE).

## Commands executed
- First action, Preconditions, Verification on BASE `2ae84331` (output in the note § Baseline).
- `pytest -q tests/test_t_aud_774_d9.py` on BASE (red), after the fix, and with the mutant.
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`.
- `validate_blocker_record.py` on the blocker record: `OK`.

## Validation evidence
- Verification step 1, BASE: `1284 passed, 5 skipped` (one earlier run printed `2 failed, 1282 passed`, during a parallel row's edit to
  `registry/integration_shim.py`; it was not reproduced).
- Verification step 1, after: `1286 passed, 5 skipped in 16.58s` = base + 2 new tests, no failed or error.
- Previous decisive failure gone: on BASE, `AssertionError: assert '-> 11.7%' in '    8-cyl same chemistry   ...   -> 11.6%'`; after the fix, both new tests pass.
- Mutant (R1 reverted): `1 failed, 1 passed`, and the docstring case fails.
- Verification step 2 (`git status --porcelain`, after commit 2): no line for this row's files. The lines left belong to parallel rows: see below.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1 `1286 passed, 5 skipped` (base 1284 + 2); Step 2 has no T-AUD-900 line after commit 2 |
| 2 | MET | Red gate on BASE: the docstring case fails with the line above; the value case is a guard and passes on BASE |
| 3 | MET | `git show --stat f65511f2`: only the two Files-to-touch paths. Commit 2: note, RESULT and the header-authorised blocker sibling |

## Decisions the task did not specify
- R2 says "module docstring", but the 8-cyl line is in the `PowerLossAnalytics` class docstring. The test reads
  `PowerLossAnalytics.__doc__` (soft STALE-ANCHOR in the blocker record).
- The base count was 1284, not the authored 1273, because parallel rows added tests on the shared branch. "After" is measured as base + 2 (soft STATE-MISMATCH).
- I committed the blocker JSON in commit 2 so that Step 2 shows no line for this row. The header authorises the write.
- I did not run the probe `T-AUD-774/D9.py`: it is not a Verification step and stays REPRO by design (R1).

## Pre-existing changes preserved
I did not touch the parallel rows' files: `apps/wired/wired/composition.py` (M), the untracked T-AUD-893/895 notes and blockers,
`apps/wired/tests/test_t_aud_676_d4.py`, and earlier T-AUD-889 / `registry/integration_shim.py` / `test_t_aud_672_d13.py` /
`dtclab/tests/test_t_aud_675_d3.py` lines (since committed or accepted by their rows). I committed only this row's paths, by pathspec.

## Rollback
`git -C C:/4DApp/repo revert <commit-2> f65511f2` on the task branch.

## Remaining risks or uncertainties
- Probe `audit/logic_20261213/probes/T-AUD-774/D9.py` still prints REPRO. It expects the code to return 11.6, so Cowork must re-cut it (R1).
- This is a shared branch: the commits of other rows are interleaved with this row's commits in `2ae84331..HEAD`.

## Branch and log
```
$ git -C C:/4DApp/repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C C:/4DApp/repo log --oneline 2ae84331..HEAD
c1cf171a docs(T-AUD-900): progress note, blocker record and RESULT
1cbba12d audit: close T-AUD-902 done-superseded (DISPUTE upheld, J2012 P0024/P0025 are VVT); register T-AUD-985
0bda3f2f audit: accept T-AUD-887 892 894 897 899 911
58180f66 fix(T-AUD-893): DTCLab sanitizer forwards the DNA euro era to evaluate_monitor (T-AUD-675 D3)
f65511f2 fix(T-AUD-900): PowerLossAnalytics docstring gives 8-cyl reference case as 11.7% (T-AUD-774 D9)
2417a88f docs(T-AUD-889): RESULT branch and log
c718ddb3 docs(T-AUD-889): progress note and RESULT
96670a08 fix(T-AUD-889): drop five unread PIDs from _PID_DISPATCH (T-AUD-672 D13)
```
This row's commits: `f65511f2` (fix + test), `c1cf171a` (note, blocker, RESULT) and the follow-up docs commit that adds this block. The other lines are from parallel rows.
