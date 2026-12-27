# Result

## Status
completed

## Summary
`route_symptom` now gives `cranking` exactly the `will_not_start` directive: it normalises the state at the top, and the
cranking-only branches are gone. The LLD and the tests say the same. Session 1 handed back on a scope defect; correction 1
(`416739e0`) fixed it. The register resync changed nothing, so deliverable 2 has no commit.

T-AUD-1323 was editing GASLab in the same tree, so shared-tree runs of wired and the sweep show its failures. The gate
values for criteria 2 to 4 come from an isolated copy with only this row's change.

## Files changed
Commit `d6173b4b`:
- `labs/comlab/comlab/core/symptom_router.py` (R1)
- `labs/comlab/docs/COMLab_LLD.md` (R2: § 3.1 comment and § 6.2 rule)
- `labs/comlab/tests/unit/test_symptom_router.py` (R3: `test_cranking` and `test_cranking_cold` changed)
- `labs/comlab/tests/unit/test_t_aud_1341_router_cranking.py` (R3: new, 2 cases)

Last commit: the progress note and this file. No other test pinned the old directive.

## Commands executed
- First action, Preconditions and Verification steps 1-5, in the shared tree (the step 1 restore excepted, see Decisions).
- Steps 1-4 again in the isolated copy `C:/4DApp/recheck/scratch/t1341_iso` (`git archive` of `416739e0` plus this row's four files).
- `resync_register.py --base 416739e0 --apply` for `comlab-code` and `comlab-docs`; `check_code_claims.py --group comlab`.
- py_compile, ruff, pyright, `audit/tools/isolation.py`.

## Validation evidence
| step | baseline | isolated copy | shared tree |
|---|---|---|---|
| 1 comlab | `1633 passed, 5 skipped` | `1635 passed, 5 skipped` | `1635 passed, 5 skipped` |
| 2 wired | `405 passed` | `405 passed` | `3 failed, 402 passed`, later `403 passed` |
| 3 v7 | `125/270 passed (46.30%)` | `125/270 passed (46.30%)` | `125/270 passed (46.30%)` |
| 4 sweep | `49 passed` | `49 passed` | `4 failed, 45 passed` (gaslab register tests only) |
| 5 status | no line | n/a | no line for this row's code files |

Previous decisive failure absent: on the old router the four cranking tests failed (`4 failed, 12 passed`); they now pass.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | new test: `2 passed`; with R1 reverted in the isolated copy: `2 failed` (`[no_occurs]`, `[cold_only]`) |
| 2 | MET | isolated copy: comlab 1633 + 2 new = 1635, wired 405, no `failed`. Shared-tree wired differs because of T-AUD-1323's edits |
| 3 | MET | `Accuracy Cases: 125/270 passed (46.30%)`, equal to base |
| 4 | MET | isolated copy: `49 passed`; `CLAIMS OK group=comlab candidates 697 covered claims 747`. Shared tree: 4 gaslab failures, T-AUD-1323's |
| 5 | MET | `git show --stat d6173b4b` lists the four files above; the last commit lists only the note and this file |

## Decisions the task did not specify
- The resync printed `moved 0 changed 0 gone 0` for both registers, so no empty register commit was made.
- BASE for session 2 is `416739e0`; it differs from the baseline commit `61b027b4` only in task and author files.
- The suites were repeated in an isolated copy, to separate this row from T-AUD-1323.
- R2's comment is the one in `COMLab_LLD.md` § 3.1. The copy in `comlab/schemas/vocabulary.py:659` is outside the scope and still true.
- Verification step 1 restores `registry/case_library.html`, which git does not track (the file is in `registry/docs/`). In
  session 2 that restore was not run; the runs did not modify the tracked file.
- `T-AUD-1341.blocker.json` (session 1) is left untracked: it is not in `### Files to touch ###`.

## Pre-existing changes preserved
T-AUD-1323's uncommitted files were not edited or staged: `labs/gaslab/`, its note and its blocker record. The uncommitted
changes in `apps/wired/tests/test_oil_cases.py` and `apps/wired/tests/test_t_aud_1061_mw009_combustion_lambda.py` are also
not this row's; they appeared during the session and are taken to be T-AUD-1323's.

`git branch --show-current` and `git log --oneline 416739e0..HEAD` (before the commit of this file):
```
audit-T-AUD-fixes-20261211
d6173b4b fix(T-AUD-1341): route_symptom gives cranking the will_not_start directive
```

## Rollback
`git revert d6173b4b`.

## Remaining risks or uncertainties
- The docstring at `labs/comlab/registry/integration_shim.py:1904` says `suppress_gaslab` is set "exactly when" the state is
  `will_not_start`. `cranking` now sets it too. It is outside the scope; Cowork decides.
- The shared tree needs a full run after T-AUD-1323 lands.
- The throwaway copy `C:/4DApp/recheck/scratch/t1341_iso` is still on disk.
