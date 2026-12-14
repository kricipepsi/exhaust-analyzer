# Result

## Status
completed

## Summary
The rest-code register (apps/wired, apps/ui, dtclab, obdlab) is resynced to the code at the end of tonight's rows.
R1: one `--apply` at base 7dab60fa (moved 90, changed 4, gone 1, re-keyed 57, crosscheck rows 4). R2: the 4 CHANGED
and 1 GONE came from the resync's in-order pairing. T-AUD-828 removed `if dna_module:` and dedented the block below it,
so every line there is now old line - 1. K0426-K0430 and claim RK0302 were moved to those lines. K0430 was not deleted,
so it was moved, not marked removed.

## Files changed
- `apps/wired/audit_tasks/codeaudit/candidates_rest.csv`
- `apps/wired/audit_tasks/codeaudit/claims_rest.csv`
- `apps/wired/audit_tasks/codeaudit/crosscheck_ui.csv`
- `apps/wired/audit_tasks/progress_notes/T-AUD-925.md` (new)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-925.md` (new)

## Commands executed
- First action, Preconditions, Verification baseline (see note).
- `python -I -B apps/wired/audit_tasks/codeaudit/resync_register.py --register rest-code --base 7dab60fa` (dry run), then with `--apply`.
- `C:/4DApp/recheck/t925_fix.py` (R2 correction, csv module).
- Verification steps 1-3; `git diff --stat <c>~1 <c>` for each of this row's commits.

## Validation evidence
- Step 1: `14 passed, 35 deselected in 4.59s` (base `2 failed, 12 passed, 35 deselected`; the
  `app.py:712 no longer matches the candidates file` failure is gone).
- Step 2: `CLAIMS OK group=rest candidates 422 covered claims 466` (base `CLAIMS FAIL 95 error(s)`).
- Step 3: no line for this row's files. Lines from parallel rows are left alone: T-AUD-924 `codeaudit/candidates_comlab.csv`,
  `claims_comlab.csv`, `crosscheck_comlab.csv`, `progress_notes/T-AUD-924.md`; T-AUD-926
  `labaudit/comlab_wiki_candidates.csv`, `labaudit/comlab_wiki_claims.csv`, `progress_notes/T-AUD-926.md`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Steps 1-3 print the expected after-states (above). |
| 2 | MET | `git diff --stat 86d5a1aa~1 86d5a1aa`: candidates_rest.csv, claims_rest.csv, crosscheck_ui.csv; `git diff --stat ede613c1~1 ede613c1`: candidates_rest.csv, claims_rest.csv. The note/result commit adds only the two named files. `git diff $BASE --stat` over the whole branch also shows the commits of T-AUD-926 and a ledger commit (other rows), so the check was done per commit. |

## Decisions the task did not specify
- K0430 (GONE in the resync output) was moved to app.py:466, not marked removed: its line was dedented, not deleted, so R2 applies, not R1's gone rule.
- For the re-paired candidates I set `sha` and `text` from the new line as well as `line`, as resync_register.py does for a changed line. The checker keys on line + sha.
- Criterion 2 was checked per commit of this row, because the branch also carries other rows' commits after BASE.
- The progress note and RESULT are committed in one final commit (Deliverable 2).

## Pre-existing changes preserved
Parallel-row files (T-AUD-924, T-AUD-926) were neither staged nor edited.

## Rollback
`git revert ede613c1 86d5a1aa` (plus the note/result commit) on `audit-T-AUD-fixes-20261211`.

## Remaining risks or uncertainties
- The `## Time` start was read at the First action; context use is ABSENT (not measurable from the session).

## Branch and log
