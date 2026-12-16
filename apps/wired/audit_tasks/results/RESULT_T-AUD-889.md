# Result

## Status
completed

## Summary
Dispatch 2, after Correction 1. Dropped the five unread entries `high_idle_co`, `high_idle_lambda`,
`mode06_catalyst_margin_pct`, `pre_post_cat_hc_delta_ppm` and `pre_post_cat_co_delta_pct` from `_PID_DISPATCH` in
`labs/comlab/registry/integration_shim.py`. The grep for each key found no rule or shim reader. The new
`labs/comlab/registry/tests/test_t_aud_672_d13.py` asserts (a) the five keys are gone and (b) the unread dispatch keys,
computed from the rule JSON and the shim source, are exactly `{"maf", "downstream_o2_v"}` (`# T-AUD-984 decides these two keys`).
Probe D13 now prints `NOREPRO D13`. Dispatch-1 hand-back history is kept in the note and in `T-AUD-889.blocker.json`.

## Files changed
- `labs/comlab/registry/integration_shim.py`: 5 dispatch lines deleted (commit 1).
- `labs/comlab/registry/tests/test_t_aud_672_d13.py`: new, 2 tests (commit 1).
- `apps/wired/audit_tasks/progress_notes/T-AUD-889.md`, `progress_notes/T-AUD-889.blocker.json` (dispatch 1, header-authorised),
  `results/RESULT_T-AUD-889.md` (commit 2).

## Commands executed
- First action, Preconditions, Verification steps 1-4 on BASE `2ae84331` and after the fix.
- R1 grep: `grep -rn '<key>' labs/comlab/registry/rules labs/comlab/registry/integration_shim.py` for each key: one hit each, its own dispatch line.
- Red gate: `pytest -q tests/test_t_aud_672_d13.py` on BASE: 2 failed.
- Mutant: `git apply -R` of the R1 diff, run the new test (`2 failed`), `git apply` back.
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath ...` on both files; pyright on a BASE copy under `C:/4DApp/recheck/t889/`.

## Validation evidence
- Step 1: BASE `REPRO D13 unread_dispatch_pids=['high_idle_co', 'high_idle_lambda', 'mode06_catalyst_margin_pct', 'pre_post_cat_hc_delta_ppm', 'pre_post_cat_co_delta_pct'] vs [] ...`; after `NOREPRO D13`.
- Step 2: BASE `767 passed, 5 skipped in 8.51s`; after `769 passed, 5 skipped in 8.82s`. No `failed`, no `error`.
- Step 3: no output (HTML restored).
- Step 4: no line for this row after commit 2; parallel-row lines only (see below).
- Decisive failure on BASE: `AssertionError: assert ['high_idle_c...co_delta_pct'] == []`; invariant on BASE:
  `assert {'downstream_...lta_pct', ...} == {'downstream_o2_v', 'maf'}`. Both pass after R1.
- ruff: `All checks passed!`; ruff S: 2 x S101 (`assert` in pytest tests). pyright: 1 error at `integration_shim.py:1146`,
  pre-existing (same error at BASE `:1151`).

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | step 1 `NOREPRO D13`; step 2 `769 passed, 5 skipped`; step 3 no output; step 4 no row line |
| 2 | MET | on BASE the decisive test fails: `assert ['high_idle_c...co_delta_pct'] == []` (the five R1 keys still in `_PID_DISPATCH`) |
| 3 | MET | `git show --stat 96670a08`: only `integration_shim.py` and `tests/test_t_aud_672_d13.py`; commit 2 only note, record and RESULT; no R3 re-pin |

## Decisions the task did not specify
- Reader scan: rule PIDs are every string value of a `pid` key anywhere in `rules/*.json` (JSON walk); shim readers are
  the literal regex `obs\.obd_pids\.get\("([^"]+)"\)`, the form R2 names. This matches the probe's census (22 rule PIDs).
- `test_shim_high_idle_pids.py:28` (`obd_pids.get("high_idle_co") is None`) still passes, so it was not re-pinned.
- The dispatch-1 blocker record is committed with the note in commit 2 so step 4 has no line for this row.

## Pre-existing changes preserved
Parallel-row lines left alone: ` M labs/dtclab/dtclab/core/data_fusion_sanitizer.py`, `?? labs/dtclab/tests/test_t_aud_675_d3.py`,
`?? apps/wired/audit_tasks/progress_notes/T-AUD-893.md`, `?? apps/wired/audit_tasks/progress_notes/T-AUD-893.blocker.json`.

## Rollback
`git revert` the two T-AUD-889 commits on `audit-T-AUD-fixes-20261211`.

## Remaining risks or uncertainties
- `maf` and `downstream_o2_v` stay unread in `_PID_DISPATCH`; T-AUD-984 decides them. The test pins that set, so T-AUD-984
  must update `_KNOWN_ORPHANS`.
- A future shim reader that is not the literal `obs.obd_pids.get("<key>")` form is not seen by the scan; it fails the
  invariant (extra orphan), so it fails loudly.
- If a later row adds a rule that reads one of the five keys, that row adds the entry back (triage note).

## Branch and log
`git -C repo branch --show-current`: `audit-T-AUD-fixes-20261211`. `git -C repo log --oneline 2ae84331..HEAD` before this
follow-up commit:

```
c718ddb3 docs(T-AUD-889): progress note and RESULT
96670a08 fix(T-AUD-889): drop five unread PIDs from _PID_DISPATCH (T-AUD-672 D13)
```

A third commit, `docs(T-AUD-889): RESULT branch and log`, adds only this section. At the finish, `git status --porcelain`
showed only parallel-row lines (T-AUD-893/895/900 notes, `labs/comlab/comlab/analytics/power_loss_analytics.py`,
`labs/dtclab/...`, `apps/wired/tests/test_t_aud_676_d4.py`, `labs/comlab/tests/test_t_aud_774_d9.py`); none is this row's.
