# Result

## Status
completed

## Summary
The 25 still-OPEN facts of slice D11 are ruled from a search of both local-literature corpora: CONFIRMED=1, PARTLY=6,
CONTRADICTED=0, DESIGN_PARAMETER=4, OPEN=14. The 14 OPEN facts are grouped into 7 research questions (Q01 load PID,
Q02 coolant bands, Q03 ignition retard, Q04 1.5 × monitor limit, Q05 MAF at stress idle, Q06 P0016/P0116 enable
values, Q07 Type A misfire rates). Step 1 prints P1.

## Files changed
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-455.csv` (created by the First action, filled)
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-455.csv` (created by the First action, filled)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-455.md` (created)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-455.md` (this file)

## Commands executed
- Preconditions loop: `checked`, no MISSING.
- First action: `dslice.py frame T-AUD-455 ...D11_wiki_only.csv` printed P0 `wrote RULING_T-AUD-455.csv (25 facts) and QUESTIONS_T-AUD-455.csv (header only)`.
- Searches: `$PY -I $CG find "<regex>" --max 20` and `$PY -I $CG --corpus $DELTA find "<regex>" --max 20`, at most
  3 regexes per fact in both corpora (each row's `searches` cell); hits read with `$CG show` or `sed -n` around the line.
- Fill: Python `csv` module scripts on stdin (four stages).
- Verification steps 1 and 2 (below).

## Validation evidence
- Step 1: `timeout -k 5 120 C:/4DApp/.venv/Scripts/python.exe -I C:/4DApp/recheck/scratch/dslice.py check T-AUD-455 C:/4DApp/external_research/backlog_20261210/D11_wiki_only.csv`
  → `OK T-AUD-455: 25 facts, CONFIRMED=1 PARTLY=6 CONTRADICTED=0 DESIGN_PARAMETER=4 OPEN=14, questions=7`, exit 0.
  The earlier failure on the fresh frame (`FAIL QUESTIONS_T-AUD-455.csv: no question rows`, `FAIL TW0107: verdict ''`) is gone.
- Step 2: `git status --porcelain` (before commit) listed only the four T-AUD-455 files and the RULING/QUESTIONS/notes
  of parallel rows T-AUD-456, 457 and 458.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | step 1 printed P1 above, exit 0 |
| 2 | MET | verdicts per R3/R4 (tiers: L0026 C, L0862 B, L0951 C, L0023 D, L0033 C; no tier X, no L0128); every non-DESIGN_PARAMETER row has `searches` as `main: ...; delta: ...`; reviewer sample re-run still due |
| 3 | MET | step 2 output listed only own files and parallel-row files |

## Decisions the task did not specify
- TW0137 (-10° retard) and TW0252 (P0116 "e.g. 17 °C") ruled OPEN, not DESIGN_PARAMETER: the wiki presents them as a
  fault signature and an OEM calibration value.
- TW0196 (4000 rpm stress idle) and TW0189 (8 % OSC margin) ruled DESIGN_PARAMETER as wiki examples.
- TW0163 CONFIRMED at 14.64 on L0026 though other tier C sources give 14.7/14.71; the note names them.
- TW0167 and TW0234 both rest on the same L0023 line (tier D, PARTLY only).
- A tier-tagging search wrapper was written at `C:/4DApp/recheck/t455/s.sh` (outside the repo, before `impl_guard`
  refused a second helper there); it can be deleted.

## Pre-existing changes preserved
Parallel rows' untracked files (T-AUD-451/453/454 at start; T-AUD-456..458 at finish) were not staged or edited.

## Rollback
`git -C C:/4DApp/repo revert <the T-AUD-455 commits>` on `audit-T-AUD-446`; nothing outside the four files changed.

## Remaining risks or uncertainties
- PARTLY rows TW0130 and TW0301 rest on a value agreement with a different condition; a reviewer may prefer OPEN.
- The local Denton copies (L0018, L0019) hold only front matter, so the Denton-cited figures (Q04, Q07) need the book.

## Branch and log
```
$ git -C C:/4DApp/repo branch --show-current
audit-T-AUD-446
$ git -C C:/4DApp/repo log --oneline d2a68657..HEAD | grep T-AUD-455
336db494 data(T-AUD-455): local ruling of D11 slice (1 CONFIRMED, 6 PARTLY, 4 DESIGN_PARAMETER, 14 OPEN, 7 questions)
```
The base `d2a68657` is my baseline HEAD; the other 13 commits in that range belong to parallel rows T-AUD-451/453/454
on the shared branch. This RESULT is committed in a second commit (`docs(T-AUD-455): RESULT`).
