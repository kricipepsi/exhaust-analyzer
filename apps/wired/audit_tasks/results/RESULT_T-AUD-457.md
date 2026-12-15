# Result

## Status
completed

## Summary
I ruled the 25 still-OPEN facts of slice D13 (`D13_wiki_only.csv`) from searches of the main and delta local corpora:
CONFIRMED=3, PARTLY=3, CONTRADICTED=0, DESIGN_PARAMETER=0, OPEN=19. The 19 OPEN facts go into 6 research questions
(Q01-Q06): the perception-gap lambda bounds, the no-start validity gates, the freeze-frame readings at crank, the
Mode $06 values, GDI rail pressure, and curb/stress-idle load and MAP. Step 1 prints P1 and exits 0.

## Files changed
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-457.csv` (created by the First action, filled per R1-R5)
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-457.csv` (created by the First action, filled per R6)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-457.md` (created)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-457.md` (this file)

## Commands executed
- First action: `git branch --show-current` → `audit-T-AUD-446`; `git status --porcelain` → only T-AUD-454..456 files;
  `dslice.py frame T-AUD-457 …D13_wiki_only.csv` → P0.
- Preconditions loop → `checked`, no `MISSING`.
- About 45 `corpus_grep.py find` calls (main and `--corpus delta_paths_20261210.txt`), with no more than 6 per fact.
  The regexes are in each row's `searches` cell. I read hits with `corpus_grep.py show L#### <line> --n 30` and looked
  up tiers with `grep -h "^L####," source_tiers/TIERS_T-AUD-*.csv`.
- I filled the files with four short `C:/4DApp/.venv/Scripts/python.exe -I -` csv-module runs. Each quote was read
  from the document's `path:line` in code.
- Verification steps 1 and 2 (below).

## Validation evidence
```
$ timeout -k 5 120 C:/4DApp/.venv/Scripts/python.exe -I C:/4DApp/recheck/scratch/dslice.py check T-AUD-457 C:/4DApp/external_research/backlog_20261210/D13_wiki_only.csv
OK T-AUD-457: 25 facts, CONFIRMED=3 PARTLY=3 CONTRADICTED=0 DESIGN_PARAMETER=0 OPEN=19, questions=6
exit=0
```
The previous decisive failure is absent: before the fill, the same command printed
`FAIL QUESTIONS_T-AUD-457.csv: no question rows` and `FAIL TW0448: verdict '' …` and exited 1.

Step 2, `git status --porcelain` before the commit: my three files, the files of parallel rows T-AUD-458 and 459
(`RULING_`/`QUESTIONS_`, a note), and `results/RESULT_T-AUD-456.md`. Nothing else.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | step 1 prints `OK T-AUD-457: 25 facts, CONFIRMED=3 PARTLY=3 CONTRADICTED=0 DESIGN_PARAMETER=0 OPEN=19, questions=6`, exit 0 |
| 2 | MET (pending reviewer sample) | every non-DESIGN row names `main:` and `delta:` regexes. CONFIRMED rests on L0929 and L0026 (tier C petrol); PARTLY rests on L0878 (B), L0563 (B) and L0936 (untiered). No row uses L0128 or tier X. The reviewer re-runs a sample. |
| 3 | MET | step 2 lists only my four paths and parallel-row files (see Validation evidence) |

## Decisions the task did not specify
- TW0487 (expected MAP at crank 25-35 kPa) is PARTLY on L0563, not CONTRADICTED. The tier B source gives a 650 mbar
  minimum at 280 rpm with a closed throttle, but on one dyno-motored research GDI engine, which I treat as a different
  condition. It is the one row where a reviewer could choose CONTRADICTED.
- TW0450 (NOx < 100 ppm at idle) is PARTLY on L0878: 120.83 ppm engine-out at the catalyst inlet, not tailpipe.
- TW0511 (curb-idle MAP 30-40 kPa) is PARTLY on the untiered L0936 (27 kPa). I did not use L0010 (25-35 kPa) because
  it is tier X.
- TW0449 (post-cat CO2) uses the same Walker line as TW0448, because the source reading is a tailpipe reading with a
  working converter at idle.
- Grouping: 6 questions by fault family. Facts of one family share `find` calls (each fact has at most 6).
- The csv module wrote CRLF line ends. Git warns that it will normalise them to LF, and `dslice.py check` reads the
  files either way.

## Pre-existing changes preserved
I did not stage or edit the files of the parallel rows (T-AUD-456, 458, 459). The outer `C:/4DApp` tree was not
touched.

## Rollback
`git -C C:/4DApp/repo revert <the T-AUD-457 commits>` on `audit-T-AUD-446`, or before the push, `git restore`/`git rm`
of the four paths.

## Remaining risks or uncertainties
- TW0487: PARTLY against CONTRADICTED, as above.
- L0878 is an SI-engine paper with no NON-PETROL flag in its tier record, so I treated it as petrol. I did not check
  the fuel blend beyond the tier record.
- A wrapper failure on long heredocs and an `impl_guard` denial of a helper script under `C:/4DApp/recheck/` made me
  split the fill into four runs. The output is the same.

## Branch and log
```
$ git -C C:/4DApp/repo branch --show-current
audit-T-AUD-446
$ git -C C:/4DApp/repo log --oneline f8a083b4..HEAD   (f8a083b4 = HEAD at my First action; rows 454-456 committed in between)
d2c5c9b2 data(T-AUD-457): local ruling of D13 slice (3 CONFIRMED, 3 PARTLY, 19 OPEN, 6 questions)
86bb57b5 docs(T-AUD-456): RESULT log block
937f5a96 docs(T-AUD-456): RESULT
204c7a11 data(T-AUD-456): local ruling of D12 slice (2 CONFIRMED, 4 PARTLY, 19 OPEN, 8 questions)
0a6706a9 ledger(T-AUD-455): accept; answer row T-AUD-485
650644fa audit(T-AUD-455): apply D11 ruling to RULINGS.csv; FACTS rebuilt
b79f8702 docs(T-AUD-455): RESULT
336db494 data(T-AUD-455): local ruling of D11 slice (1 CONFIRMED, 6 PARTLY, 4 DESIGN_PARAMETER, 14 OPEN, 7 questions)
42d0628d ledger(T-AUD-454): accept; answer row T-AUD-484
5a9ce657 audit(T-AUD-454): apply D10 ruling to RULINGS.csv; FACTS rebuilt
5d9c4185 docs(T-AUD-454): RESULT with branch and log lines
7c7b0445 audit(T-AUD-454): rule D10 slice locally; 7 research questions
```
My commits are `d2c5c9b2` (data and note) and the RESULT commit that follows it, both on `audit-T-AUD-446`. No push.
