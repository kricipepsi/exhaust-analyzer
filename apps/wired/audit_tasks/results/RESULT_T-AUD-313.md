# Result

## Status
completed

## Summary
New `labs/gaslab/audit_tasks/wikiaudit/facts/facts.py` (build/check, exit 0/1/2) joins the 3830 non-NON_DOMAIN claims
of 11 registers into 2108 facts by R2 (union-find) and writes `wikiaudit/FACTS.csv` and `wikiaudit/FACT_MEMBERS.csv`.
`check` prints `OK facts: 2108 facts, 3830 claims; domain code claims 947 each in one fact; status CONFIRMED 74,
CONTRADICTED 98, OPEN 1687, PARTLY 249`. The pinned `4337 claims` of P0/P1 is not what the inputs hold (soft finding,
`progress_notes/T-AUD-313.blocker.json`); the script prints the measured 3830.

## Files changed
- `repo/labs/gaslab/audit_tasks/wikiaudit/facts/facts.py` (new)
- `repo/labs/gaslab/audit_tasks/wikiaudit/FACTS.csv` (new, written by build; 2108 rows)
- `repo/labs/gaslab/audit_tasks/wikiaudit/FACT_MEMBERS.csv` (new, written by build; 3830 rows)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-313.md`, `T-AUD-313.blocker.json` (header-authorised, soft-only)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-313.md`

## Commands executed
- First action: `git status --porcelain` (empty); `git checkout -b audit-T-AUD-313 audit-T-AUD-312`; `fresh`.
- Preconditions loop: `checked`, no `MISSING`.
- Independent derivation: BFS over the R2 graph (python one-off): 2108 facts, 3830 claims, same status counts.
- Verification steps 1-5 (see below); `py -m ruff check --select S facts.py`; `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe facts.py`.
- Blocker record validator: `OK`, 0 failing.

## Validation evidence
- step 1: `OK facts: 2108 facts, 3830 claims; domain code claims 947 each in one fact; status CONFIRMED 74, CONTRADICTED 98, OPEN 1687, PARTLY 249`
- step 2: same line; exit 0.
- step 3: `1`; unpiped: `FAIL FACTS.csv differs from a rebuild`, exit 1; restored by `git checkout -- ../FACTS.csv`, check exit 0 again.
- step 4: `All checks passed!`. ruff S: `All checks passed!`. pyright: `0 errors, 0 warnings, 0 informations`.
- step 5: empty after commit `9eddd93a`; re-run after the commit of this RESULT, see the final chat report.
- Previous decisive failure absent: before the change, `facts.py check` -> `can't open file`, exit 2.
- R3 determinism: two builds byte-identical (sha256 ec995fdb... / b23b41f5...).
- R2 FAIL path: a throwaway crosscheck copy with a MATCH row to `ZZ9999` -> `FAIL crosscheck_x.csv CK0002 wiki_claim: ZZ9999 is in no register`, rc 1.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET (with the measured count 3830 in place of the pinned 4337) | steps 1 and 2 above, step 2 exit 0 |
| 2 | MET | step 3 count 1, exit 1, restored with `git checkout --` |
| 3 | MET (implementer spot check; reviewer re-derivation still owed) | MATCH CK0002=CW0429 -> F0001; MISMATCH CK0129=CW0184 -> F0049, conflict `CK0129=CW0184`; same_as CK0025/CK0035 -> CK0024 -> F0019 |
| 4 | MET | step 4 `All checks passed!`; step 5 empty |

## Decisions the task did not specify
- P1 claim count: the measured non-NON_DOMAIN count (3830), not the literal 4337 (soft UNSATISFIABLE finding; the sidecar's own class breakdown sums to 3830).
- "7 files" of `*_wiki_claims.csv`: the glob holds 6; with `wikiaudit/claims.csv`, 7 wiki registers and 5577 claims, which matches P0 (soft STALE-ANCHOR finding).
- P1 status tail format: `status <STATUS> <count>, ...` in status-name order.
- A MATCH/MISMATCH row whose `claim_id` (not only `wiki_claim`) is unknown or NON_DOMAIN is also a FAIL line; that link is not joined.
- A `same_as` on a NON_DOMAIN claim is ignored (the claim is "left out everywhere"); measured: none.
- Verdicts on the 24 retired ids enter no fact (they are no register member).
- `note` is empty except `verdicts disagree`. An unknown verdict string maps to OPEN (fail-closed).
- `check` with a missing output file prints `FAIL <file> is missing` and exits 1.
- `# pyright: ignore[reportAttributeAccessIssue]` on the R7 `sys.stdout.reconfigure` line (pyright typed stdout as TextIO).
- The note, the blocker record and this RESULT are committed on the task branch so that step 5 prints nothing.

## Pre-existing changes preserved
None existed: `git status --porcelain` was empty at the first action.

## Rollback
`git -C C:/4DApp/repo checkout audit-T-AUD-312` and `git branch -D audit-T-AUD-313` (local branch only; nothing pushed).

## Remaining risks or uncertainties
- The P0/P1 literal 4337 needs a Cowork ruling; the files do not depend on it.
- Joins are only as good as the `same_as` and crosscheck inputs: F0049 has 28 members across DIAGNOSTIC_THRESHOLD and TYPICAL_RANGE, a sign that a `same_as` chain may join distinct quantities. Per Out of scope, no input was edited; this is a note for phase 3 and later.
- `## Time` shows 190 s from the first clock read to the finish line. That is lower than I expected, but it is what `date -u` returned; I recorded it as measured.

Branch: `git -C repo branch --show-current` -> `audit-T-AUD-313`
Log: `git -C repo log --oneline audit-T-AUD-312..HEAD` -> see final report (the commit holding this file follows `9eddd93a`).
