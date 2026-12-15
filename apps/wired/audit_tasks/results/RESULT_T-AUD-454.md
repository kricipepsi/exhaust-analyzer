# Result

## Status
completed

## Summary
All 25 still-OPEN facts of slice D10 have a verdict from a search of both local corpora: CONFIRMED=6, PARTLY=5,
CONTRADICTED=0, DESIGN_PARAMETER=1 and OPEN=13. The 13 OPEN facts are grouped into 7 research questions (Q01-Q07).
Each CONFIRMED rests on a tier C petrol source: L0055 (Underhood Service, Goms 2006: vacuum and IAC), L0113 (Hanatech
fuel-trim paper: LTFT reset) or L0026 (OBD PID article: warm-up cycle). Step 1 prints P1 with exit 0.

## Files changed
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-454.csv` (created by frame, filled R1-R5)
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-454.csv` (created by frame, filled R6)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-454.md` (created)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-454.md` (this file)

## Commands executed
- Preconditions loop: printed `checked`, no `MISSING`.
- First action: branch `audit-T-AUD-446`; status showed only the T-AUD-451..453 files; the frame printed P0
  `wrote RULING_T-AUD-454.csv (25 facts) and QUESTIONS_T-AUD-454.csv (header only)`.
- `$PY -I $CG find ... --max 20` and `$PY -I $CG --corpus $DELTA find ... --max 20`: the regexes are in each row's
  `searches` cell, 6 or fewer per fact. `$PY -I $CG show L0055/L0113/L0023/L0921 <line> --n N` read the hits.
- Tier lookups: `grep -h "^L####," labs/gaslab/audit_tasks/wikiaudit/source_tiers/TIERS_T-AUD-*.csv`.
- Fill: four inline `python -` passes with the `csv` module (searches, OW rows, TW rows, questions).
- Verification steps 1 and 2 (below).

## Validation evidence
```
$ timeout -k 5 120 C:/4DApp/.venv/Scripts/python.exe -I C:/4DApp/recheck/scratch/dslice.py check T-AUD-454 C:/4DApp/external_research/backlog_20261210/D10_wiki_only.csv
OK T-AUD-454: 25 facts, CONFIRMED=6 PARTLY=5 CONTRADICTED=0 DESIGN_PARAMETER=1 OPEN=13, questions=7
exit=0
$ git status --porcelain   (before commit)
?? apps/wired/audit_tasks/progress_notes/T-AUD-454.md
?? apps/wired/audit_tasks/progress_notes/T-AUD-455.md
?? apps/wired/audit_tasks/progress_notes/T-AUD-456.md
?? apps/wired/audit_tasks/progress_notes/T-AUD-457.md
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-454.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-455.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-456.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-457.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-454.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-455.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-456.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-457.csv
```
The previous decisive failure (an unfilled frame, with no verdicts) is gone: the check passes all 25 rows, and the
frame columns and row order still equal the slice.

Branch and log:
```
$ git -C repo branch --show-current
audit-T-AUD-446
$ git -C repo log --oneline f8a083b4..HEAD
7c7b0445 audit(T-AUD-454): rule D10 slice locally; 7 research questions
```
(base `f8a083b4` = the HEAD at First action; this RESULT is committed in a second commit after these lines.)

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | step 1 prints `OK T-AUD-454: 25 facts, CONFIRMED=6 PARTLY=5 CONTRADICTED=0 DESIGN_PARAMETER=1 OPEN=13, questions=7`, exit 0 |
| 2 | MET (pending reviewer sample) | Verdicts follow R3/R4: CONFIRMED only on tier C petrol sources (checked by step 1); tier X documents are used only as near-miss notes; each `searches` cell holds `main: ...; delta: ...` |
| 3 | MET | step 2 lists only this row's files and the T-AUD-455..457 parallel-row files |

## Decisions the task did not specify
- A source scoped to one make (L0055 "typical General Motors vehicle", L0113 Holden VT V8) is still the same
  condition under R3, which lists engine state, rpm, tailpipe/engine-out and fuel. So OW0380 and TW0062 are CONFIRMED,
  with the scope named in the note.
- OW0372 (−1 in Hg per 1,000 ft) is CONFIRMED from the L0055 series (22 in Hg at sea level, then 17/14/12 at
  5,000/8,000/10,000 ft), which gives exactly 1 in Hg per 1,000 ft at each point. OW0373 (the 1,000 ft step) is PARTLY,
  because the source states no 1,000 ft step.
- TW0070 is DESIGN_PARAMETER by its anchor line (4DLab's own ≥ 75 °C read floor). Member TW0093 restates the same
  value as a fuel-system monitor enable; the note names it.
- `grep -n` inside a document that a `find` had already hit (to locate its numbers) counts as R7 reading, not as an R2
  search.
- The fill ran as inline heredoc scripts. `impl_guard` refused a scratch file under `C:/4DApp/recheck/`, which is not
  in `### Files to touch ###`.

## Pre-existing changes preserved
The untracked T-AUD-451..453 files at First action and the T-AUD-455..457 files that appeared later were not
staged, edited or committed. Only the four paths of this row were committed, by explicit path.

## Rollback
`git -C repo revert <commits>` on `audit-T-AUD-446`, or `git -C repo reset --soft f8a083b4` before Cowork applies
the row. The data is not in `RULINGS.csv` or `FACTS.csv` until Cowork runs `dslice.py apply`.

## Remaining risks or uncertainties
- The reviewer may count make scope as a condition difference. If so, OW0380 and TW0062 become PARTLY (with
  fix_value = the same value plus the scope).
- OW0372 rests on arithmetic over the source's points, not on a stated rate.
- Context use was not measured (`ABSENT`). Wall-clock: 9 min, First action to finish line.
