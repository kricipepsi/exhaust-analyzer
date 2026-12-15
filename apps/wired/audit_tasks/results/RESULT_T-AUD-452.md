# Result

## Status
completed

## Summary
I ruled the 25 still-OPEN facts of slice D08 (OBDLab wiki profiles 12-24: timing, biased O2 trims, idle MAP, GDI valve carbon, FPR/HPFP unmetered fuel, valve seals and piston rings) from searches of the main and delta local corpora. Verdicts: 2 PARTLY, 23 OPEN, and the OPEN rows are grouped into 6 research questions. Step 1 prints P1.
- OW0291 (normal slow-idle advance 10 deg BTDC): PARTLY on L0056 (tier D), which gives 0-12 deg base timing at idle on mechanically managed engines.
- OW0305 (normal slow-idle MAP 30 kPa): PARTLY on L0936 (untiered), which gives a good engine idle pressure of 27 kPa.
- No tier A-C document states a value for any other fact. The near-miss evidence (L0951, L0025, L0048, L0055, and L0152 tier X) is named in `why_suspect`.

## Files changed
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-452.csv` (created by the First action, filled)
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-452.csv` (created by the First action, 6 questions)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-452.md`
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-452.md`

## Commands executed
- Preconditions loop: printed `checked`, with no MISSING line.
- First action: branch `audit-T-AUD-446`; porcelain showed only the files of the parallel rows; printed `wrote RULING_T-AUD-452.csv (25 facts) and QUESTIONS_T-AUD-452.csv (header only)` (P0).
- 21 paired searches, each run as `$PY -I $CG find "<regex>" --max 15|20` and `$PY -I $CG --corpus $DELTA find "<regex>" ...`. Each row's `searches` cell lists the regexes of that row. Reads: `show L0056 20`, `show L0056 50`, `show L0936 27`, `show L0048 170`, `show L0055 270`.
- Tier lookups: `grep -h "^L####," labs/gaslab/audit_tasks/wikiaudit/source_tiers/TIERS_T-AUD-*.csv`.
- Fill: three inline `python -` runs that use the `csv` module (only the 8 fill columns changed).
- Verification steps 1 and 2 (below).

## Validation evidence
- Step 1, before the fill: `FAIL QUESTIONS_T-AUD-452.csv: no question rows` and 25 FAIL lines `verdict ''`, exit 1.
- Step 1, after the fill and after the commit: `OK T-AUD-452: 25 facts, CONFIRMED=0 PARTLY=2 CONTRADICTED=0 DESIGN_PARAMETER=0 OPEN=23, questions=6`, exit 0. No FAIL line remains.
- Step 2 (before the commit): `git status --porcelain` showed only my 3 files and the files of rows T-AUD-451 and T-AUD-453 (their RULING_, QUESTIONS_ and notes).

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | step 1 printed P1 and exited 0 (above) |
| 2 | MET (reviewer sample pending) | the verdicts follow R3/R4: PARTLY only on tier D/untiered sources, never on tier X, and no CONFIRMED or CONTRADICTED. Every `searches` cell has the form `main: ...; delta: ...`. The step 1 checker verified both quotes verbatim. |
| 3 | MET | step 2 listed only Files to touch and the files of parallel rows |

## Decisions the task did not specify
- SI/StI are read as slow idle and stress idle (about 2500 rpm), as the wiki tables use them.
- PARTLY only when a source states a value (the checker requires `fix_value`). A direction-only hit (L0055: retarded cams give low vacuum) is used as OPEN near-miss evidence.
- Generic trim bands are treated as a different quantity from a fault-specific trim, so those facts are OPEN, not PARTLY.
- The "example" values (OW0291-OW0293, OW0304, OW0305, OW0330) are not DESIGN_PARAMETER, because the wiki presents them as engine readings.
- Commits were made on the shared branch `audit-T-AUD-446`. The base for the log below is `02b99789`, the HEAD when I committed (other rows had committed after my baseline `f311379a`).

## Pre-existing changes preserved
The untracked files of rows T-AUD-450, T-AUD-451 and T-AUD-453 were not touched or staged. The commits of rows 446 and 450 that landed during the session were not changed.

## Rollback
`git -C repo revert <commit>` for the T-AUD-452 commits on `audit-T-AUD-446` (they only add the four files).

## Remaining risks or uncertainties
- OW0305 rests on an untiered document (L0936), and OW0291 rests on tier D. Both are PARTLY only.
- My regexes may miss phrasings, for example knock retard given as "KR" or vacuum given only in mmHg. The reviewer's re-run sample is the check.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-446
$ git -C repo log --oneline 02b99789..HEAD
c0ce15e7 data(T-AUD-452): local ruling of D08 slice (2 PARTLY, 23 OPEN, 6 questions)
```
The RESULT commit follows this one (it cannot list itself); see `git -C repo log --oneline 02b99789..HEAD`.
