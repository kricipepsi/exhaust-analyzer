# Result

## Status
completed

## Summary
Ruled all 23 claims of slice `T-AUD-300` in `labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-300.csv` against the cited local documents in `EVIDENCE_T-AUD-300.md` per R1-R6 (`CONFIRMED=0 PARTLY=7 CONTRADICTED=0 OPEN=16`).

## Files changed
- `labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-300.csv` (created by `ruling.py build`, then populated via Python `csv` module)
- `labs/gaslab/audit_tasks/wikiaudit/local_ruling/EVIDENCE_T-AUD-300.md` (created by `ruling.py build`, unedited)
- `apps/wired/audit_tasks/progress_notes/T-AUD-300.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-300.md` (created)

## Commands executed
- `git branch --show-current; git status --porcelain` + preconditions check
- `C:\4DApp\.venv\Scripts\python.exe -I ruling.py build T-AUD-300`
- `C:\4DApp\.venv\Scripts\python.exe -I ruling.py check T-AUD-300` (initial baseline fail, then final pass)
- Python `csv` script to populate `RULING_T-AUD-300.csv`
- `C:\4DApp\.venv\Scripts\python.exe -I ruling.py check T-AUD-300` and `git status --porcelain`

## Validation evidence
- `ruling.py check T-AUD-300`: exit 0, `OK T-AUD-300: 23 claims, CONFIRMED=0 PARTLY=7 CONTRADICTED=0 OPEN=16`.
- `git status --porcelain`: only the four files in `### Files to touch ###`.

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | `ruling.py check T-AUD-300` exited 0 and printed `OK T-AUD-300: 23 claims, CONFIRMED=0 PARTLY=7 CONTRADICTED=0 OPEN=16` (P1). |
| 2 | MET | All 23 verdicts follow R2/R3 and every note names the source condition and any condition difference. |
| 3 | MET | `git status --porcelain` lists only the four paths of `### Files to touch ###`. |

## Decisions the task did not specify
- For `W1482`, `W1483`, `W1485`, `W1486`, `W1487`, `W1506`, and `W1508`, ruled `PARTLY` because the cited sources speak to the named mixture/misfire/combustion-problem condition but give a point value, narrower/wider range, or omit the idle baseline qualifier (or are tier D in `W1508`).
- For `W1495`, `W1510`, `W1519`, `W1520`, `W1521`, `W1546`, `W1548`, `W1549`, `W1550`, `W1557`, `W1558`, `W1559`, `W1564`, `W1565`, `W1566`, and `W1567`, ruled `OPEN` because the cited passages report normal idle, 2800 m altitude adapted ECU maps, statutory inspection limits, converter-table ranges, or LPG/petrol differences without speaking to the claim's named fault condition.

## Pre-existing changes preserved
Working tree was clean before `### First action ###`.

## Rollback
Remove the four newly created untracked files (`RULING_T-AUD-300.csv`, `EVIDENCE_T-AUD-300.md`, `apps/wired/audit_tasks/progress_notes/T-AUD-300.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-300.md`).

## Remaining risks or uncertainties
None.
