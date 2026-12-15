# Result

## Status
completed

## Summary
`O2Normalizer._wideband_passthrough` now reads `fuel_system_status` first and falls back to the legacy `fuel_sys_status`,
the pattern of `analytics_preconditions.py:72-74`. Probe T-AUD-674/D4 prints `NOREPRO D4`. New test file with 3 cases;
the decisive case fails on BASE and with R1 reverted.

## Files changed
- `labs/obdlab/obdlab/core/o2_normalizer.py` (MODIFY, +3/-1, lines 178-180)
- `labs/obdlab/tests/test_t_aud_674_d4.py` (CREATE, 3 tests)
- `apps/wired/audit_tasks/progress_notes/T-AUD-837.md` (CREATE)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-837.md` (CREATE)

## Commands executed
- First action, Preconditions, Verification 1-4 on BASE and after (see note `## Baseline`, `## VERIFICATION GATE`).
- `pytest -q tests/test_t_aud_674_d4.py` on BASE, after the fix, and with R1 reverted (path-limited `git stash`).
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath ...` on both .py files.
- `$PY -c "...from wired import diagnose"`; `$PY audit/tools/isolation.py`.

## Validation evidence
- Step 1: base `REPRO D4 fuel_system_status->NO_FAULT vs WIDEBAND_OFFSET_CANDIDATE (canonical key ignored)`; after `NOREPRO D4`.
- Step 2: base `590 passed`; after `602 passed in 2.00s` = 590 + 3 (this row) + 9 (parallel rows T-AUD-839/842,
  commits c31578c9, 36a21c4a). Without the parallel test files: `593 passed`. No `failed`/`error`.
- Step 3: base `284 passed`; after `284 passed in 55.02s`.
- Step 4: after commit 1, only untracked progress notes (this row's, committed in commit 2, and parallel T-AUD-839/842/850).
- Previous decisive failure absent: base red line `E AssertionError: ... 'NO_FAULT'> == ... 'WIDEBAND_OFFSET_CANDIDATE'>`
  no longer occurs; mutant run reproduces it (`1 failed, 2 passed`).

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | Verification 1-4 outputs above |
| 2 | MET | BASE run `1 failed, 2 passed`, failure on `test_canonical_fuel_system_status_cl_gives_offset_candidate` (NO_FAULT vs WIDEBAND_OFFSET_CANDIDATE) |
| 3 | MET | `git show --stat 2852f8db`: only `o2_normalizer.py` and `test_t_aud_674_d4.py`; commit 2 only the note and this RESULT |

## Decisions the task did not specify
- Canonical value `None` falls back to the legacy key (same as the cited `analytics_preconditions.py` pattern).
- Two guard tests added beside the decisive case (legacy CL still flags; canonical OL gives NO_FAULT).
- The test file sits at `labs/obdlab/tests/` (R2 path), not `tests/unit/`.

## Pre-existing changes preserved
Parallel rows on the same branch: T-AUD-839, T-AUD-842 (committed during this session) and T-AUD-850
(`labs/dtclab/...`, notes). Their files were not staged or edited. Untracked notes `T-AUD-839.md`, `T-AUD-842.md`,
`T-AUD-850.md` remain, belonging to those rows.

## Rollback
`git -C C:/4DApp/repo revert <commit>` on `audit-T-AUD-fixes-20261211` for commit 1 (fix) and commit 2 (note/result).

## Remaining risks or uncertainties
- `baseline.sh` NOT RUN (not in the row's Verification).
- One mid-session obdlab run showed `4 failed` from parallel rows' in-progress tests; the final run is clean.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 343266c9..HEAD   (before commit 2)
2852f8db fix(T-AUD-837): O2Normalizer wideband passthrough reads canonical fuel_system_status (T-AUD-674 D4)
36a21c4a fix(T-AUD-842): unit conversion runs when canonical key is None (T-AUD-674 D9)
c31578c9 fix(T-AUD-839): VEEngine abstains on non-positive displacement (T-AUD-674 D6)
```
This row's commits: 2852f8db (commit 1) and the docs commit that adds this file (commit 2). c31578c9 and 36a21c4a are
parallel rows.
