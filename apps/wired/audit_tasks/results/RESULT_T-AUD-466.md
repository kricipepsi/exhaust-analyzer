# Result

## Status
completed

## Summary
Ruled the 25 still-OPEN facts of slice D22 from the two local corpora: PARTLY=5, OPEN=20, no CONFIRMED, CONTRADICTED or
DESIGN_PARAMETER. All five PARTLY rows rest on the Toyota technician course L0157 (tier C), which names the fault as a
cause in the same direction but gives no value: ruptured FPR diaphragm -> high CO / rich (W0668, W0669); EGR malfunction
-> NOx increases (W0739, W0740); loaded EVAP system -> high CO in the two-speed idle test (W0755). The 20 OPEN facts are
grouped into 7 research questions: Q01 GDI intake-valve carbon, Q02 retarded cam (MAP), Q03 retarded cam (MAF), Q04
advanced cam, Q05 EGR stuck closed/open NOx, Q06 VVT phaser lag, Q07 EVAP purge stuck-open HC.

## Files changed
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-466.csv` (created by frame, filled)
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-466.csv` (created by frame, 7 questions)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-466.md`
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-466.md`

## Commands executed
- Preconditions loop -> `checked`, no MISSING.
- First action -> `audit-T-AUD-446`, porcelain listed only T-AUD-463..465 files, `wrote RULING_T-AUD-466.csv (25 facts) and QUESTIONS_T-AUD-466.csv (header only)` (P0).
- `$PY -I $CG find ...` and `$PY -I $CG --corpus $DELTA find ...` per fact (regexes in each row's `searches`; counts in the note's search log, max 6 per fact); `$CG show` on L0010, L0122, L0209, L0116, L0157, L0150, L0514, L0913; `grep` of `source_tiers/TIERS_T-AUD-*.csv` for tiers; `sed -n` / `grep -n` on `D:/4DLab/library/various/plini3.txt` (L0157) to copy quotes.
- Fill: three `$PY -` stdin calls using `csv.DictReader`/`DictWriter` (ruling) and `csv.writer` (questions).
- Verification steps 1 and 2.

## Validation evidence
- Step 1 before fill: `FAIL QUESTIONS_T-AUD-466.csv: no question rows`, `FAIL W0667: verdict '' not one of [...]`, exit 1.
- Step 1 after fill: `OK T-AUD-466: 25 facts, CONFIRMED=0 PARTLY=5 CONTRADICTED=0 DESIGN_PARAMETER=0 OPEN=20, questions=7`, exit 0 (P1).
- Step 2 `git status --porcelain` (before commit): my four files plus `progress_notes/T-AUD-467.md`, `T-AUD-468.md`, `QUESTIONS_/RULING_T-AUD-467..469.csv` (parallel rows, not touched).

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | step 1 prints P1 as above, exit 0 |
| 2 | MET | each row's `searches` holds `main: ...; delta: ...`; PARTLY rows rest on L0157 (tier C, petrol); OPEN rows have empty evidence columns; quotes from plini3.txt lines 89, 90, 221, verified by step 1. Reviewer sample re-run pending (Cowork). |
| 3 | MET | step 2 lists only the four paths of `### Files to touch ###` and parallel rows' files |

## Decisions the task did not specify
- Healthy-engine or fleet ranges with no fault condition (the near-misses an earlier sweep T-AUD-390 ruled PARTLY) are treated as not speaking to the fault condition, so those facts are OPEN; the near-miss is named in `why_suspect`.
- A cause-list entry under a "high CO / rich mixture" or "NOx increases" heading is taken as "same direction" for PARTLY (R3). W0739 (~1200 ppm at idle) is PARTLY on the same sentence as W0740, although the source states no rpm.
- W0744 (VVT HC) stays OPEN: L0514 (untiered) shows HC up with exhaust-cam retard at cold fast idle but down at cold crank, a mixed direction at a different condition.
- The `casesextra` values (W0739-W0756) are fault signatures, not tool examples, so not DESIGN_PARAMETER.

## Pre-existing changes preserved
Untracked files of the parallel rows (T-AUD-463..465 at start; T-AUD-467..469 at finish) were not touched or staged.
Cowork commits landed on the shared branch during the session (HEAD 0d576ae -> dfff2acc); not touched.

## Rollback
`git -C C:/4DApp/repo revert <my commit>` on `audit-T-AUD-446`, or drop the four files from that commit.

## Remaining risks or uncertainties
- The PARTLY rows rest on a cause list without values; a reviewer may judge "names the fault under a high-CO heading" too weak and move them to OPEN (then they join Q05/Q07 or a new FPR question).
- The Windows 8 k command-line limit truncated one heredoc; it failed at a SyntaxError before any I/O, and the later calls asserted every row was filled once.

## Branch and log
See the commit lines appended below.

```
$ git -C C:/4DApp/repo branch --show-current
audit-T-AUD-446
$ git -C C:/4DApp/repo log --oneline dfff2acc..HEAD
02ab20ec audit(T-AUD-466): rule D22 slice (PARTLY=5, OPEN=20) and 7 research questions
```
Base `dfff2acc` is the shared-branch HEAD when I committed (Cowork commits moved it from 0d576ae during the session). This block was added after the commit above and is committed separately.
