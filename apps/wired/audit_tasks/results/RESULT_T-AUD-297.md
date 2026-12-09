# Result

## Status
completed

## Summary
Ruled all 23 claims of slice `T-AUD-297` in `labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-297.csv` against the cited local-literature documents (`CONFIRMED=1`, `PARTLY=17`, `CONTRADICTED=0`, `OPEN=5`), with verbatim quotes, source values, and one-sentence condition notes per R1-R6.

## Files changed
- `labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-297.csv` (created by `ruling.py build T-AUD-297`, filled via Python `csv`)
- `labs/gaslab/audit_tasks/wikiaudit/local_ruling/EVIDENCE_T-AUD-297.md` (created by `ruling.py build T-AUD-297`; unedited)
- `apps/wired/audit_tasks/progress_notes/T-AUD-297.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-297.md` (created)

## Commands executed
- `C:/4DApp/.venv/Scripts/python.exe -I ruling.py build T-AUD-297` -> `wrote RULING_T-AUD-297.csv and EVIDENCE_T-AUD-297.md: 23 claims`
- `C:/4DApp/.venv/Scripts/python.exe -I ruling.py check T-AUD-297` -> `OK T-AUD-297: 23 claims, CONFIRMED=1 PARTLY=17 CONTRADICTED=0 OPEN=5`
- `git status --porcelain` -> only the four files listed in `### Files to touch ###`

## Validation evidence
- P0: `wrote RULING_T-AUD-297.csv and EVIDENCE_T-AUD-297.md: 23 claims` (with clean `git status --porcelain` before build).
- P1: `OK T-AUD-297: 23 claims, CONFIRMED=1 PARTLY=17 CONTRADICTED=0 OPEN=5` (exit 0).

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | `C:/4DApp/.venv/Scripts/python.exe -I ruling.py check T-AUD-297` printed `OK T-AUD-297: 23 claims, CONFIRMED=1 PARTLY=17 CONTRADICTED=0 OPEN=5` and exited 0. |
| 2 | MET | Each verdict follows R2-R3 (`CONFIRMED` only on tier B petrol `L0681`; `NON-PETROL` `L0665` and condition-mismatched claims ruled `PARTLY` or `OPEN`) and each note names the source condition. |
| 3 | MET | `git status --porcelain` lists only the four paths in `### Files to touch ###`. |

## Decisions the task did not specify
- `CK1494` (`HC delta = +297 %`, TWC melting/cruise): `L0665` (`01165489.txt:183`) reports `+131 %` HC delta for a `TWC` fault in a `NON-PETROL` (LPG taxi) study without cruise/melting specifics; ruled `PARTLY` rather than `OPEN` because it agrees on the direction of HC increase for a TWC fault under a different fuel/condition (R2/R3).
- `CK0039` (`engine-out CO baseline = 0.65 % vol`, `pre-cat lambda <= 1.000`): `L0526` (`6af0bb72.txt:2959, 2971`) reports `0.6 % vol` before catalyst at `lambda = 1.00` and `2.5 % vol` at `lambda = 0.96`; ruled `PARTLY` using the `lambda = 1.00` row (`0.6 % vol`, nearby value) while noting the steep rise at `lambda = 0.96`.

## Pre-existing changes preserved
- None (`git status --porcelain` was empty at start).

## Rollback
- Delete the four untracked files listed in `## Files changed` (`RULING_T-AUD-297.csv`, `EVIDENCE_T-AUD-297.md`, `progress_notes/T-AUD-297.md`, `results/RESULT_T-AUD-297.md`).

## Remaining risks or uncertainties
- None; all 23 claims are ruled and verified by `ruling.py check T-AUD-297`.
