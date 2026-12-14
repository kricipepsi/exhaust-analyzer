# Result

## Status
completed

## Summary
The no-fire branch of `_translate_to_output` (`labs/comlab/registry/integration_shim.py:1542`) now reports
`LOW_CERTAINTY`, not `HIGH_ASSURANCE` (R1). A NEW test checks that `route_case({})` gives `confidence_score == 0.0` and
rating `LOW_CERTAINTY` (R2). It failed on BASE `47f090a8` with `assert 'HIGH_ASSURANCE' == 'LOW_CERTAINTY'`. Probe D14
changed from REPRO to `NOREPRO D14`.

## Files changed
- `labs/comlab/registry/integration_shim.py` (1 line, no-fire branch only)
- `labs/comlab/registry/tests/test_t_aud_672_d14_nofire_rating.py` (new)
- `apps/wired/audit_tasks/progress_notes/T-AUD-827.md`, `T-AUD-827.blocker.json` (soft-only record, header-authorised)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-827.md`

## Commands executed
First action, Preconditions and all 5 Verification steps, on BASE and after commit 1 (outputs in the progress note).
`py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath ...` on both .py files.
Blocker validator: `OK`.

## Validation evidence
| step | base | after |
|---|---|---|
| 1 probe D14 | `REPRO D14 confidence_score=0.0 processing_confidence_rating=HIGH_ASSURANCE ...` | `NOREPRO D14` |
| 2 registry suite | `743 passed, 5 skipped` | `744 passed, 5 skipped`, no failed/error |
| 3 HTML restore | no output | no output |
| 4 apps/wired suite | `284 passed` | `284 passed` |
| 5 git status | empty | only this row's paths before commits; empty for this row after commit 2 |

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Verification table above; counts against the measured base (see Decisions) |
| 2 | MET | NEW test on BASE: `E AssertionError: assert 'HIGH_ASSURANCE' == 'LOW_CERTAINTY'`, `1 failed` |
| 3 | MET (for this row's commits) | `git show --stat 4b055bb3` lists only the 2 code/test paths. `git diff 47f090a8 --stat` also lists `PROGRESS.md` and 3 T-AUD-824 files from commits `809568e2`, `c389391d`, `0a7f29d6`, made by the parallel row and Cowork on the shared branch during this run |

## Decisions the task did not specify
- The spec's base counts (728 passed / 282 passed) did not match the tree (743 / 284). I used the measured base.
  Recorded as a soft STATE-MISMATCH in `progress_notes/T-AUD-827.blocker.json`.
- The test drives `route_case({})`, the probe's entry point, not `_translate_to_output` directly.
- I committed the blocker record with the note in commit 2, so step 5 is empty for this row.

## Pre-existing changes preserved
Untracked T-AUD-824 note and blocker file at First action; that row committed them itself during this run. Not touched.

## Rollback
`git -C C:/4DApp/repo revert <commit 2> 4b055bb3` on `audit-T-AUD-fixes-20261211`.

## Remaining risks or uncertainties
- pyright reports 1 error in `integration_shim.py:1150` (`float | None` + `float | None`). It is pre-existing
  (`git blame` → `cca684563`), and this row did not touch that line.
- A downstream reader that keyed on HIGH_ASSURANCE for the no-fault headline would now see LOW_CERTAINTY. The
  apps/wired suite (284) is unchanged, and no other test asserted the old value.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 47f090a8..HEAD
a0d1e384 docs(T-AUD-827): progress note, soft blocker record and result
d6387d05 ledger: T-AUD-824 accepted (score 5; plan correction 01; Codex APPROVE)
4b055bb3 fix(T-AUD-827): no-fire output reports LOW_CERTAINTY, not HIGH_ASSURANCE (T-AUD-672 D14)
0a7f29d6 ledger: T-AUD-808 accepted (score 4; out-of-scope defect pin re-pinned, upheld B77)
c389391d docs(T-AUD-824): paste branch log into RESULT
809568e2 docs(T-AUD-824): progress note, plan-stop blocker record and result
```
This row: `4b055bb3` (code+test), `a0d1e384` (note, record, result), plus this paste commit. Others are T-AUD-824 and Cowork.
