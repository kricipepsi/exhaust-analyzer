# Result

## Status
completed

## Summary
T-AUD-774 D6 fixed. `labs/comlab/comlab/analytics/delta_engine.py` no longer lists `EGR_STUCK_CLOSED` in
`GasProfileLit` or `_GAS_FAMILY`. `_match_gas_profile` no longer takes the unread `d_nox` parameter, and its one call
site was updated to match. The `DeltaGasResult.d_nox` field and its assignment stay. The NEW test
`labs/comlab/tests/test_t_aud_774_d6.py` pins that every `_GAS_FAMILY` key is in `GasProfileLit` and is a `return`
literal of `_match_gas_profile`, and that `EGR_STUCK_CLOSED` is in neither.

## Files changed
- `repo/labs/comlab/comlab/analytics/delta_engine.py` (MODIFY, 1+/4-; commit 1)
- `repo/labs/comlab/tests/test_t_aud_774_d6.py` (CREATE; commit 1)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-899.md` (CREATE; commit 2)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-899.md` (CREATE; commit 2)
- No R3 re-pin was needed.

## Commands executed
- First action, Preconditions, and Verification steps 1-3 on BASE `23293e05`.
- `pytest -p no:cacheprovider -q tests/test_t_aud_774_d6.py` on BASE (red gate), and on the R1-reverted mutant.
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on both `.py` files.
- Deployed-layout import (`from wired import diagnose`), `audit/tools/isolation.py`.
- Verification steps 1-3 after commit 1.

## Validation evidence
- Step 1: base `REPRO D6 _GAS_FAMILY maps EGR_STUCK_CLOSED but _match_gas_profile returns [...] and never reads d_nox ...`;
  after `NOREPRO D6 mapped=False returned=['NONE', 'RICH_ATTENUATING', 'WORN_VALVE_SEALS'] reads_d_nox=False`.
- Step 2: base `1280 passed, 5 skipped`; after `1282 passed, 5 skipped` (+2 NEW). No `failed`, no `error`.
- Step 3: no line for this row's files after commit 2. Remaining lines belong to parallel rows 889, 892 and 911
  (`T-AUD-889` task, author and blocker files, `RESULT_T-AUD-889.md`, `T-AUD-889.md`, `T-AUD-892.md`, `T-AUD-911.md`,
  `labs/obdlab/obdlab/core/state_bucketing.py`, `labs/obdlab/tests/unit/test_t_aud_691_idle_load.py`,
  `labs/obdlab/tests/test_t_aud_674_d17.py`). I did not touch them.
- NEW test on BASE: `2 failed`; decisive line `assert 'EGR_STUCK_CLOSED' in {'NONE', 'RICH_ATTENUATING', 'WORN_VALVE_SEALS'}`.
- Mutant (R1 reverted): `2 failed`.
- ruff `All checks passed!`; pyright `0 errors`; import `import ok`; isolation `violations: 0`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Steps 1-3 above |
| 2 | MET | NEW test on BASE `2 failed`, and the failure line names `EGR_STUCK_CLOSED` as unreturnable (recorded in the note) |
| 3 | MET | `git show --stat 5027ab42`: only `delta_engine.py` and `test_t_aud_774_d6.py`. Commit 2 holds only the note and the RESULT |

## Decisions the task did not specify
- The triage row places the regression test in `tests/unit/test_delta_engine.py`; R2 names a NEW file. I followed R2.
- The base count is 1280, not the 1273 of authoring time. Parallel rows add tests on this branch.
- I ran Verification step 2 with `timeout 280`, not `600`, to keep the 5-minute command limit.
- `_returned_profiles()` in the test keeps only `str` constants, so pyright accepts the `set[str]` return type.
- I left `ChemicalSignature.EGR_STUCK_CLOSED` (`vocabulary.py:284`) and its routing test unchanged. They are COMLab
  chemical-state vocabulary, not the delta-engine gas profile, so they are out of R1 scope.
- Mutant run: `git stash push -- delta_engine.py` (pathspec, this row's file only), then `stash pop`. The diff was
  restored before commit.

## Pre-existing changes preserved
I did not stage or edit any parallel-row file. The commit used a pathspec.

## Rollback
`git -C C:/4DApp/repo revert <commit-2> 5027ab42` on `audit-T-AUD-fixes-20261211`.

## Remaining risks or uncertainties
- `ruff --select S` reports S101 on the pytest `assert`s in the NEW test. The same rule fires on the neighbour
  `tests/test_t_aud_774_d4.py`, so it is the suite convention, not a new defect.
- `audit/tools/baseline.sh` was NOT RUN. The task Verification does not name it.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 23293e05..HEAD   (before commit 2; commit 2 = docs(T-AUD-899) holds this file)
a6f32ddf docs(T-AUD-911): progress note and RESULT
245273f1 test(T-AUD-892): re-pin test_idle_rpm_with_absent_load_keeps_stabilized_idle to no out-of-band log (R3, T-AUD-674 D17)
7a11bf37 fix(T-AUD-892): log bucket_load_out_of_band only when load is present (T-AUD-674 D17)
66757a61 fix(T-AUD-911): RpmStateBucket alias comment says 5 members (T-AUD-778 D10)
5027ab42 fix(T-AUD-899): delta engine drops dead EGR_STUCK_CLOSED gas profile and unread d_nox param (T-AUD-774 D6)
95d92893 docs(T-AUD-894): progress note and RESULT
b4f13336 audit: overnight rows - directory scope entries end in / (impl_guard reads a bare token as a file; T-AUD-890 hand-back)
3b27e493 fix(T-AUD-894): fallback VIN DNA derives resolved_horizon via _derive_horizon; drop dead guard (T-AUD-676 D3)
91e1c029 docs(T-AUD-887): progress note and RESULT
```
Row commits: 5027ab42 (fix) and the docs(T-AUD-899) commit that follows it. Every other commit in this range belongs to a parallel row.
