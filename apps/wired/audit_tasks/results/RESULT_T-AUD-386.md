# Result

## Status
completed

## Summary
I gave each of the 18 documents of slice T-AUD-386 a source tier, a reason and one verbatim evidence line, following R2-R4. The counts are A 0, B 6, C 7, D 1 and X 4. The four agent-memory notes (L0913, L0915, L0917, L0921) are X. The Walker five-gas chart (L0929 and its v2 copy L0945) is C. The six journal papers are B. L0960 is D: a workshop-manual chapter with no named publisher. Per-row rulings and the signs behind them are in the progress note.

## Files changed
- `repo/labs/gaslab/audit_tasks/wikiaudit/source_tiers/TIERS_T-AUD-386.csv` (created by the First action, then filled)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-386.md` (created)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-386.md` (this file)

## Commands executed
- Preconditions loop: printed `checked`, with no `MISSING` line.
- First action: `git status --porcelain` printed nothing; `tiers.py build T-AUD-386` printed `wrote TIERS_T-AUD-386.csv: 18 documents` (P0).
- Read each document's head and tail (R5) with `head`, `tail` and `grep`. PDFs were read from `recheck/scratch/locallit/text/<sha8>.txt`.
- Fill: `C:/4DApp/.venv/Scripts/python.exe -I C:/4DApp/recheck/t386/fill.py TIERS_T-AUD-386.csv` (csv module; script kept outside the clone).
- Verification steps 1 and 2 (see below).
- `git add <csv>`, then `git commit`, run as a separate command.

## Validation evidence
- Step 1: `timeout -k 5 120 C:/4DApp/.venv/Scripts/python.exe -I tiers.py check T-AUD-386` printed `OK T-AUD-386: 18 documents, A=0 B=6 C=7 D=1 X=4`, exit 0. This is P1, and it equals the counts I derived before the check was run. The previous failure (an empty frame) no longer occurs: every evidence line was found verbatim.
- Step 2: `git status --porcelain` printed only `?? apps/wired/audit_tasks/progress_notes/T-AUD-386.md` and `?? labs/gaslab/audit_tasks/wikiaudit/source_tiers/TIERS_T-AUD-386.csv`. This file is the third Files-to-touch path and was written after that step.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | step 1 printed P1 (`OK T-AUD-386: 18 documents, A=0 B=6 C=7 D=1 X=4`), exit 0 |
| 2 | MET (pending reviewer sample) | each reason names the sign that its evidence line shows; the rulings table in the progress note gives each sign |
| 3 | MET | step 2 listed only Files-to-touch paths |

## Decisions the task did not specify
- L0933 (`021_exhaust-emissions.md`) is not treated as an agent-memory note. Its name has no `automotive-` prefix, its id is outside L0913-L0928, and the page carries AJ6 Engineering's contact line. Ruled C.
- L0960 is D, not A. The text is an aftermarket workshop-manual chapter ("Chapter 11 / Magneti Marelli 1AP") and does not call itself an OEM document. A grep for haynes, copyright, ©, autodata, publish and isbn found no publisher, author, copyright line or URL.
- L0941 (Interro) is C. The publisher is named only by the `interro.com` URL, which R2 accepts as a C sign.
- For L0945 and L0941, the evidence line is the export header `source:` line. `tiers.py` reads the whole file, so the check accepts it. L0945's export has no Walker footer link.
- The commit went to `audit-T-AUD-358`, the branch named in `### Routing ###` (the task names no `fix/` branch).

## Pre-existing changes preserved
None existed. The tree was clean before the First action.

## Rollback
`git -C repo revert` the two T-AUD-386 commits on `audit-T-AUD-358`.

## Remaining risks or uncertainties
- L0960 (D) is the closest call. If Cowork knows the manual's publisher (for example Haynes) from outside the text, the tier could move to B or C. R2 rules on what the document shows, so the text alone gives D.
- The CSV was written with CRLF line ends (the csv module default). Git warned that it will store LF. The check passed on the file as written.
- The measured session time (2.1 min) seems short, but it is the clock value.

Branch and log:
```
$ git -C repo branch --show-current
audit-T-AUD-358
$ git -C repo log --oneline e0f437cb..HEAD
48399d1a data(T-AUD-386): source tiers for slice T-AUD-386 (18 documents)
```
The progress note and this RESULT follow in one `docs(T-AUD-386)` commit on the same branch, as in earlier rows (`b9db03b3 docs(T-AUD-358)`). That commit cannot list itself here, so check it with `git -C repo log --oneline e0f437cb..HEAD`.
