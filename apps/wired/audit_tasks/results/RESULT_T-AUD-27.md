# Result

## Status
completed

## Summary
I ruled all 30 `RULE` rows of `apps/wired/audit_tasks/codeaudit/crosscheck_gaslab.csv` against the GASLab wiki
register: MATCH 15, MISMATCH 11, CODE_ONLY 2, INTERNAL 2. The sheet now has `CODE_ONLY 2, INTERNAL 2, MATCH 167,
MISMATCH 17` (188 rows) and `crosscheck.py check` passes. Only `wiki_claim`, `wiki_value`, `verdict` and `note` of the
30 rows changed. The progress note has the table of the 30 rulings.

## Files changed
- `repo/apps/wired/audit_tasks/codeaudit/crosscheck_gaslab.csv` (MODIFY: 30 rows, 4 fields)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-27.md` (CREATE)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-27.md` (CREATE, this file)

Helper files outside the clone, not deliverables: `C:/4DApp/recheck/T-AUD-27/{show.py,rule.py,old.csv,table.md}`.

## Commands executed
- First action and Preconditions (task text, verbatim): printed `fix/T-AUD-27`, empty status, `30`; `checked`.
- Register searches: `$PY -I C:/4DApp/recheck/T-AUD-27/show.py -g <pattern> <pattern>` (regex over quantity, value
  and condition of `labs/gaslab/audit_tasks/wikiaudit/claims.csv`, with the closing row when one exists).
- Code reads: `sed -n` around each cited line of `contracts.py`, `dna_view.py`, `resolution.py`, `rule_engine.py`.
- Write: `$PY -I C:/4DApp/recheck/T-AUD-27/rule.py crosscheck_gaslab.csv` (csv module, `\n` line ends) → `ruled 30`.
- Verification steps 1 and 2 (task text, verbatim), plus a field-level compare against `HEAD`.

## Validation evidence
- Step 1: `CROSSCHECK OK crosscheck_gaslab.csv rows 188 {'CODE_ONLY': 2, 'INTERNAL': 2, 'MATCH': 167, 'MISMATCH': 17}`,
  exit 0. Previous decisive failure absent: `grep -c "verdict 'RULE'\|ERROR"` on the check output prints `0` (it was
  `30` at baseline).
- Step 2: `0`, then `30`.
- Field compare (HEAD vs working sheet, csv module): `rows 188 188 disallowed changes []`.
- Encoding: `file` → `CSV Unicode text, UTF-8 text`; CR bytes `0`; header unchanged (checker passes the header test).
- Status before the commit: ` M .../crosscheck_gaslab.csv`, `?? .../progress_notes/T-AUD-27.md`.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | step 1 prints P4, no `ERROR` line, exit 0 |
| 2 | MET | step 2 prints `0` then `30` |
| 3 | MET | note `## Rulings (30 RULE rows)`: 30-row table (claim, quantity, code value, wiki claim, wiki value, verdict) and the count of each verdict |

## Decisions the task did not specify
- **Stale line numbers.** T-GASA-19 moved some code by 0-2 lines after the claims resync (Euro CO table now at
  `resolution.py:42-46`). I found each claim by content next to the cited line; every `code_value` still equals the
  code. R1 forbids a `line` edit.
- **Out-of-date suspects count as wrong suspects.** GK0078/79/183/184 (T-GASA-19 window 200-600 and floor 1.5) and
  GK0090/174 (T-GASA-18, 0.45 → 0.3): the suspect describes code that no longer exists → MATCH, reason in `note`.
- **A suspect on the wiki's text or label, not its value, does not block MATCH** when the closing register keeps that
  value: GK0062/63/162/163 (INTERNAL), GK0112/113 (KEEP, relabel), GK0149 (KEEP ≤ 12.0).
- **A code band around a wiki point value is MISMATCH**, not MATCH (Context: "rule MATCH only on a stated value"):
  GK0059 (W0950 → 1.0), GK0094 (W0582 ~ 1.0), GK0105/106 (W0652 ≈ 0), GK0107/108 (W0654 1.0).
- **GK0147 is MISMATCH against W0485** (λ(chem) > 1.0, any sensor) and not CODE_ONLY. The wiki states the quantity
  for the fault, and the code's wideband 1.12–1.18 is a different value. The value looks like 1 + the Δλ 0.12–0.18
  of W0339, which is a different quantity.
- **A wiki claim with no rpm qualifier covers both speeds** (W0487 for GK0102; W0652/W0654 for the POA turbo-seal
  pairs).
- **GK0049/54/56 are MISMATCH against W0124/W0129/W0131.** These are the Euro-class claims with the same condition,
  and they have no closing row. I did not use the MOT date-band text of wiki 11, because its condition is a date of
  first use, not a Euro class.
- **Two commits.** I committed the sheet and note (`01a93f8`), then this RESULT in a second commit, so that this file
  can quote the first commit.

## Pre-existing changes preserved
none (the tree was clean at baseline).

## Rollback
`git -C C:/4DApp/repo revert <commit>` or `git -C C:/4DApp/repo reset --hard a1e8371`, on `fix/T-AUD-27` only.

## Remaining risks or uncertainties
- 11 MISMATCH rows go to the fix rows. In five of them (GK0059, GK0105-108) the difference is a code tolerance band
  around a wiki point value. A fix row may decide that the wiki needs the tolerance, not that the code is wrong.
- The 2 CODE_ONLY rows (GK0111 λ < 0.95 or > 1.05, GK0157 CO > 0.0) rest on qualitative wiki text ("λ mismatch",
  "CO present") that has no register claim.
- `## Time` context is `ABSENT`: the session has no context meter.

## Branch and log
```
$ git -C repo branch --show-current
fix/T-AUD-27
$ git -C repo log --oneline fix/T-AUD-25..HEAD   (before the RESULT commit)
01a93f8 docs(T-AUD-27): rule the 30 RULE rows of crosscheck_gaslab.csv; progress note
a1e8371 spec(T-AUD-27): pin 188, dispatch header
050da05 spec(T-AUD-27): GASLab code vs wiki cross-check; crosscheck.py tool and draft sheet
```
`a1e8371` and `050da05` are Cowork's spec commits. Mine are `01a93f8` and the RESULT commit after it. All are on
`fix/T-AUD-27`. Nothing was pushed.
