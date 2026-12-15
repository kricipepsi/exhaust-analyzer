# Result

## Status
completed

## Summary
The comlab-code register is re-keyed to the code after T-AUD-814..828. R1 ran one `--apply` resync (base 28d927fe;
moved 134, changed 5, gone 18, claims re-keyed 90, crosscheck rows 50), committed as 9abb425e. R2 was committed as
32d80259 and made these edits:
- dropped the 18 gone candidate rows K3306-K3323. They were the deleted no_fault.json dtc_codes entries, all
  `auto=NON_DOMAIN`, and no claim row pointed to them.
- moved K3823 with CK1643/CK1644 to integration_shim.py:515, the line that now holds their values.
- registered the new 650 rpm SI floor as CK1674 (DIAGNOSTIC_THRESHOLD, crosscheck MATCH OW0003).
- registered two new `0.0` default lines as K3853/K3854 with CK1675/CK1676 NON_DOMAIN.

Both in-scope gates are green. I recorded two soft findings in
`progress_notes/T-AUD-924.blocker.json`:
- the R1 "never delete the row" wording conflicts with the checker.
- the facts gate needs a rebuild that is outside this row's scope. It was already red before R2, after the
  T-AUD-925/926 commits.

## Files changed
- `apps/wired/audit_tasks/codeaudit/candidates_comlab.csv`, `claims_comlab.csv`, `crosscheck_comlab.csv` (9abb425e, 32d80259)
- `apps/wired/audit_tasks/progress_notes/T-AUD-924.md`, `progress_notes/T-AUD-924.blocker.json`, `results/RESULT_T-AUD-924.md` (last commit)

## Commands executed
- First action, Preconditions, Verification steps 1-3 on the base (in the note).
- `resync_register.py --register comlab-code --base 28d927fe` (dry run), then the same command with `--apply`.
- R2: a Python csv script (the same DictWriter as the resync tool) for the edits listed above.
- `extract_code_candidates.py --group comlab --coverage`, the full register sweep, `test_t_aud_362_crosscheck_lines.py`.
- `facts.py check` on `git archive` snapshots (de5940ac, 9abb425e, aa600a8f, HEAD), and `facts.py build` in a
  throwaway copy, all under `C:/4DApp/recheck/T-AUD-924/`.

## Validation evidence
- Step 1: base `2 failed, 47 deselected in 1.84s` → after `2 passed, 47 deselected in 1.00s`.
- Step 2: base `CLAIMS FAIL 157 error(s)` (all `ERROR drift`) → after `CLAIMS OK group=comlab candidates 794 covered claims 846`. No drift line remains.
- Step 3: after the commits, the only remaining entries are this row's note, blocker and result files, which go into the last commit. No file of a parallel row is listed: T-AUD-925/926 had already committed.
- Coverage: `COVERAGE GAP code/comlab missing 79` → `COVERAGE OK code/comlab missing 0`.
- Full sweep: `1 failed, 48 passed`. The failure is `test_facts_check_no_open_or_contradicted`. The facts gate was
  already FAIL at aa600a8f, before R2 (`FACTS.csv differs from a rebuild`). R2 adds `FAIL CK1674 ... 0 times`. A
  rebuild in a throwaway copy prints `OK facts: 2145 facts, 3908 claims; domain code claims 951 ...` and shows no
  OPEN or CONTRADICTED facts.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Steps 1-3 above print the after-state named in Verification |
| 2 | MET | `git show --stat 9abb425e 32d80259` shows only the three codeaudit CSVs. The last commit adds only the note, blocker and result. `git diff de5940ac --stat` also lists files from the parallel T-AUD-925/926 commits, which are not this row's. |

## Decisions the task did not specify
- **Gone rows:** none of the 18 gone rows had a claim. I dropped the candidate rows because the register has no other way to mark a removal, and a kept row is always a drift error. This is soft finding 1.
- **CK1674 citation:** taken from the T-AUD-826 comment on shim:514, because line 515 has no comment. The crosscheck row points to OW0003 (the OBDLab wiki line the comment cites). It has no `same_as`, because the 650–900 band and the 650 floor are not the same value.
- **Fallback lines:** CK1675/CK1676 are NON_DOMAIN, the same class as the rows with the same text (CK0147, CK0150).
- **Row placement:** new rows are appended at the end of each file with the next free ids, following the K3850-K3852 precedent.
- **Facts files:** not rebuilt, because they are out of scope. This is soft finding 2.

## Pre-existing changes preserved
` M apps/wired/audit_tasks/PROGRESS.md` (the ledger, Cowork's) appeared during the run and was not touched. Cowork later committed it. The parallel rows' files were also left alone.

## Rollback
`git revert 32d80259 9abb425e` (plus the docs commit) on `audit-T-AUD-fixes-20261211`.

## Remaining risks or uncertainties
- `facts.py check` stays red until Cowork runs `facts.py build`.
- The resync pairs replaced lines in order. K0140 (CK0116 NON_DOMAIN) moved from `break` to the `if top2_score ...` line. Neither line has a domain value.

## Branch and log
```
audit-T-AUD-fixes-20261211
32d80259 chore(T-AUD-924): R2 comlab-code register edits (...)
9abb425e chore(T-AUD-924): resync comlab-code register --base 28d927fe --apply (...)
```
`git log --oneline de5940ac..HEAD` also lists the parallel T-AUD-925/926 commits and the ledger commits between these two (see the progress note). The docs commit comes last.
