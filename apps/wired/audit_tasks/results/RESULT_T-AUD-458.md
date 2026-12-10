# Result

## Status
completed

## Summary
All 25 still-OPEN facts of slice D14 have a verdict in `RULING_T-AUD-458.csv`: PARTLY=5, DESIGN_PARAMETER=7, OPEN=13, CONFIRMED=0, CONTRADICTED=0. The 13 OPEN facts are grouped into 7 research questions in `QUESTIONS_T-AUD-458.csv`. Step 1 prints P1.

## Files changed
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-458.csv` (created by the frame, filled)
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-458.csv` (created by the frame, filled)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-458.md`
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-458.md`

## Commands executed
- Preconditions loop: printed `checked`, no `MISSING`.
- First action: `audit-T-AUD-446`, and porcelain listed only the T-AUD-455..457 parallel files, then `wrote RULING_T-AUD-458.csv (25 facts) and QUESTIONS_T-AUD-458.csv (header only)` (P0).
- About 15 `corpus_grep.py find` regexes, each run in the main corpus and in `--corpus delta_paths_20261210.txt`. No fact had more than 6 find calls. Plus `show` reads of L0012, L0023, L0517, L0518, L0520, L0531, L0553, L0584 and L0715. Every regex is in the row's `searches` cell.
- Tier lookups: `grep -h "^L####," labs/gaslab/audit_tasks/wikiaudit/source_tiers/TIERS_T-AUD-*.csv`.
- Inline Python `csv` fills (three runs plus one `searches` repair), then step 1 and step 2.

## Validation evidence
- Step 1: `OK T-AUD-458: 25 facts, CONFIRMED=0 PARTLY=5 CONTRADICTED=0 DESIGN_PARAMETER=7 OPEN=13, questions=7`, exit 0, before and after the commit. The earlier failure is absent (`FAIL QUESTIONS_T-AUD-458.csv: no question rows`, and `verdict ''` on every row).
- Step 2: `git status --porcelain` listed only the four T-AUD-458 files and the RULING, QUESTIONS and note files of parallel rows T-AUD-459..461.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1 output above, exit 0 |
| 2 | MET (reviewer sample pending) | Every non-DESIGN_PARAMETER row has `searches` in the form `main: ...; delta: ...`. Every quote was copied by code from the hit line and step 1 found it verbatim. Tiers: L0715 B, L0012 C, L0584/L0517 untiered (PARTLY only). The reviewer re-runs a sample. |
| 3 | MET | Step 2 output above |

## Decisions the task did not specify
- W0045-W0051 (example payload values) are DESIGN_PARAMETER: the wiki line is an illustrative JSON example.
- W0065 (CO > 12 % rail) is OPEN, not DESIGN_PARAMETER: the wiki calls the value "chemically impossible", which is a claim about engines.
- W0077 (~1500 °C) is OPEN: sources state only 1800 K, and a unit conversion is not a document statement.
- TW0615/TW0641 (3500 rpm) are PARTLY, not CONTRADICTED: L0012's 2500 RPM is a different choice of test point, not a refutation.
- VW0100 is PARTLY on L0584 (Euro 3 from 2001 for EOBD, year only). The 2000 dates in L0518/L0520 are read as introduction or type approval, which is a different quantity.

## Pre-existing changes preserved
The parallel rows' untracked files (T-AUD-455..457 at the start, T-AUD-459..461 at the end) were not staged or edited. I committed by explicit path only.

## Rollback
`git -C C:/4DApp/repo revert 988c163a` (data commit) and the RESULT commit, on `audit-T-AUD-446`.

## Remaining risks or uncertainties
- The Bash wrapper collapsed `\\` to `\` in a heredoc, and the first fill wrote backspace characters into 8 `searches` cells. I rewrote those cells with raw strings, and a control-character scan of all cells printed `[]`.
- A throwaway folder `C:/4DApp/recheck/t458` was created empty. impl_guard refused the script write into it, and the folder was removed at once. Nothing else outside the write scope was touched.
- W0051's example lambda_measured 1.02 disagrees with the example lambda_chem 0.82 in the same payload. As a DESIGN_PARAMETER example it is not a fact error, but a reader may find it confusing.

## Branch and log
```
$ git -C C:/4DApp/repo branch --show-current
audit-T-AUD-446
$ git -C C:/4DApp/repo log --oneline 98e900ab..HEAD   (98e900ab = branch HEAD before this row's first commit)
988c163a data(T-AUD-458): local ruling of D14 slice (5 PARTLY, 7 DESIGN_PARAMETER, 13 OPEN, 7 questions)
```
The RESULT commit follows as `docs(T-AUD-458): RESULT`.
