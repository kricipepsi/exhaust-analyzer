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
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline de5940ac..HEAD   (before the final note/result commit)
e7e598bc fix(T-AUD-926): register wiki 07:132 (C0877/CW0636 RULE_CAT_OVERRIDE cylinder 1-12, T-AUD-822)
9abb425e chore(T-AUD-924): resync comlab-code register --base 28d927fe --apply (moved 134 changed 5 gone 18, claims re-keyed 90, crosscheck rows 50)
ede613c1 chore(T-AUD-925): R2 re-pair K0426-K0430 and RK0302 to the dedented app.py lines (T-AUD-828 removed if dna_module:)
86d5a1aa chore(T-AUD-925): R1 resync rest-code --base 7dab60fa --apply (moved 90, changed 4, gone 1, claims re-keyed 57, crosscheck rows 4)
a8a15903 fix(T-AUD-926): resync comlab-wiki register (base 2c386ccd, changed 1, re-keyed 1)
d94bb976 fix(T-AUD-926): resync comlab-docs register (base 7dab60fa, moved 191, re-keyed 199)
1e91840d ledger: T-AUD-919 accepted (score 5; GASLab registers green)
```
Only 86d5a1aa and ede613c1 (and the next note/result commit) are this row's; a8a15903, d94bb976 are T-AUD-926, 1e91840d is a Cowork ledger commit.

### Commit attribution note
The progress note and the first version of this RESULT were staged when the parallel T-AUD-926 session committed
`e7e598bc fix(T-AUD-926): register wiki 07:132 …`. The repo index is shared, so that commit took both files. Their
content is this row's and the branch is correct. I did not rewrite history (no reset/amend). The remaining RESULT text
is in `d841d0ef docs(T-AUD-925): progress note and result` and in the next commit. This row's commits: `86d5a1aa`,
`ede613c1`, `d841d0ef`, and the commit that adds this section; plus two files inside `e7e598bc`.
