# Result

## Status
completed

## Summary
T-AUD-674 D17 is fixed. In OBDLab `compute_bucket`, the RPM-only pass logs `bucket_load_out_of_band` only when load
is present. The stale sort comment now says "ascending". The new test fails on BASE and passes after the fix. The probe
prints `NOREPRO D17`.

## Files changed
- `repo/labs/obdlab/obdlab/core/state_bucketing.py`: log moved inside `if load_present:`; comment at `:64` corrected (commit `7a11bf37`).
- `repo/labs/obdlab/tests/test_t_aud_674_d17.py`: NEW, 3 tests (commit `7a11bf37`).
- `repo/labs/obdlab/tests/unit/test_t_aud_691_idle_load.py`: R3 re-pin of
  `test_idle_rpm_with_absent_load_keeps_stabilized_idle` (line 50, `in` → `not in`), its own commit `245273f1`.
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-892.md`, this RESULT (commit 2).

## Commands executed
- First action, Preconditions and Verification steps 1-3 on BASE `b4f13336` and after (outputs in the note).
- `pytest -q tests/test_t_aud_674_d17.py` on BASE (red), with the mutant (R1 reverted), and after.
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath ...` on the 3 `.py` files.
- `$PY -c "import sys; sys.path[:0]=['.','apps/ui']; from wired import diagnose"`.

## Validation evidence
- Step 1: base `REPRO D17 absent_load->bucket=STABILIZED_IDLE,log=['bucket_load_out_of_band: STABILIZED_IDLE'] ...`; after `NOREPRO D17`.
- Step 2: base `662 passed in 4.68s`; after `665 passed in 3.29s` (662 + 3 new). No `failed` or `error`.
- Step 3: no line for this row's code or test files after commit 1 and the R3 commit. Remaining lines belong to parallel
  rows and are left alone: ` M apps/wired/audit_tasks/PROGRESS.md`,
  ` M apps/wired/audit_tasks/T-AUD-889_logic_fix_shim_pid_dispatch_grounded_889(1).md`,
  ` M apps/wired/audit_tasks/authoring/T-AUD-889.author.md`, `?? .../progress_notes/T-AUD-889.blocker.json`,
  `?? .../progress_notes/T-AUD-889.md`, `?? .../progress_notes/T-AUD-899.md`, `?? .../progress_notes/T-AUD-911.md`,
  `?? .../results/RESULT_T-AUD-889.md`.
- Red gate on BASE: `2 failed, 1 passed`, failure `E       assert not True` on the no-out-of-band-record assert.
- Mutant (R1 reverted): `2 failed, 1 passed`; reapplied: `3 passed`.
- ruff `All checks passed!`; ruff S on production file `All checks passed!`; pyright `0 errors`; import `ok`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Steps 1-3 above: `NOREPRO D17`; `665 passed`; no row file in `git status --porcelain` |
| 2 | MET | Red on BASE: `2 failed, 1 passed`, `E assert not True` on the log assert (log ran before `load_present` test); guard passed on BASE |
| 3 | MET | `git show --stat 7a11bf37` → `state_bucketing.py`, `test_t_aud_674_d17.py`; `245273f1` → `test_t_aud_691_idle_load.py` (R3 re-pin) |

## Decisions the task did not specify
- Anchors were 3 lines off from the cited "near" lines (`:64` and `:87-88`). The literals matched, so I treated this as no defect.
- The new comment text is "sort by priority ascending, then document order". It matches the code and the comment at `:69`.
- R3 re-pin (soft SCOPE finding): `test_idle_rpm_with_absent_load_keeps_stabilized_idle` asserted the D17 defect. I
  inverted only its log assert. The bucket assert stays.
- The new test also has a guard case (present out-of-band load still logs and returns OFF_TEST_POINT), so the fix cannot
  pass by deleting the log.

## Pre-existing changes preserved
All parallel-row files listed under Step 3, and the parallel-row commits `95d92893`, `5027ab42` and `66757a61` on the branch. None were touched.

## Rollback
`git -C C:/4DApp/repo revert 245273f1 7a11bf37` on the task branch (plus the docs commit).

## Remaining risks or uncertainties
- `baseline.sh` and `isolation.py` were NOT RUN because they are not in the task's Verification.
- The stale "4 Physics Gates" text in other OBDLab files is out of scope (split to a docs row).

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline b4f13336..HEAD
245273f1 test(T-AUD-892): re-pin test_idle_rpm_with_absent_load_keeps_stabilized_idle to no out-of-band log (R3, T-AUD-674 D17)
7a11bf37 fix(T-AUD-892): log bucket_load_out_of_band only when load is present (T-AUD-674 D17)
66757a61 fix(T-AUD-911): RpmStateBucket alias comment says 5 members (T-AUD-778 D10)
5027ab42 fix(T-AUD-899): delta engine drops dead EGR_STUCK_CLOSED gas profile and unread d_nox param (T-AUD-774 D6)
95d92893 docs(T-AUD-894): progress note and RESULT
```
This row's commits are `7a11bf37` and `245273f1`, plus the docs commit that adds this file. The other three are parallel rows.
