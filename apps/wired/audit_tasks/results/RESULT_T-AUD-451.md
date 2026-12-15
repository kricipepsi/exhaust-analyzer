# Result

## Status
completed

## Summary
I ruled the 25 still-OPEN facts of slice D07 (OBDLab wiki fault profiles 4-12, `OBDLab_KG_Wiki.md:798-908`) from
searches of the main corpus and the delta corpus. Result: CONFIRMED=1, PARTLY=8, CONTRADICTED=0, DESIGN_PARAMETER=2,
OPEN=14. I grouped the 14 OPEN facts into 8 research questions (Q01-Q08). Step 1 prints P1 and exits 0.

## Files changed
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-451.csv` (CREATE: frame, then R1-R5)
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-451.csv` (CREATE: frame, then R6)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-451.md` (CREATE)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-451.md` (CREATE, this file)

## Commands executed
- Preconditions loop: printed `checked`, no `MISSING`.
- First action: branch `audit-T-AUD-446`; porcelain showed only the T-AUD-446/450 row files; last line P0
  `wrote RULING_T-AUD-451.csv (25 facts) and QUESTIONS_T-AUD-451.csv (header only)`.
- Red gate before filling: `dslice.py check` gave `FAIL QUESTIONS_T-AUD-451.csv: no question rows` and empty-verdict
  FAILs, exit 1.
- `C:/4DApp/.venv/Scripts/python.exe -I C:/4DApp/ops/corpus_grep.py find "<regex>" --max 20` and the same with
  `--corpus C:/4DApp/recheck/scratch/locallit/delta_paths_20261210.txt` (each fact's regexes are in its `searches`
  cell); `corpus_grep.py show L#### <line> --n N` to read hits; `grep -h "^L####," source_tiers/TIERS_T-AUD-*.csv` for tiers.
- Six short inline `python -I -` calls using the `csv` module to fill the two CSVs.
- Verification steps 1 and 2 (below).

## Validation evidence
```
$ timeout -k 5 120 C:/4DApp/.venv/Scripts/python.exe -I C:/4DApp/recheck/scratch/dslice.py check T-AUD-451 C:/4DApp/external_research/backlog_20261210/D07_wiki_only.csv
OK T-AUD-451: 25 facts, CONFIRMED=1 PARTLY=8 CONTRADICTED=0 DESIGN_PARAMETER=2 OPEN=14, questions=8
exit 0
```
I ran it again after the commit and got the same line, exit 0. The earlier failure (`no question rows`, empty
verdicts) is gone.

Step 2 (`git status --porcelain`, before the commit): only the T-AUD-451 note and CSVs, plus the parallel rows'
T-AUD-454/455/456 notes and CSVs. Those were not touched or staged.

```
$ git -C repo branch --show-current
audit-T-AUD-446
$ git -C repo log --oneline 8b74162b..HEAD
538cbfc7 data(T-AUD-451): local ruling of D07 slice (25 facts, 8 questions)
ffe2616e ledger(T-AUD-453): accept; answer row T-AUD-482
... (20 more commits of the parallel rows T-AUD-446/448/450/452/453 and their ledger rows)
```
Base `8b74162b` was HEAD at my First action. The branch is shared, so the range also holds the parallel rows' commits.
Only `538cbfc7` and the RESULT commit that follows it are mine.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | step 1 printed `OK T-AUD-451: 25 facts, CONFIRMED=1 PARTLY=8 CONTRADICTED=0 DESIGN_PARAMETER=2 OPEN=14, questions=8`, exit 0 |
| 2 | MET (reviewer sample pending) | each non-DESIGN_PARAMETER row has `searches` in the `main: ...; delta: ...` form; tiers checked per R4 (CONFIRMED on L0131 tier C petrol; no PARTLY on tier X; no L0128); step 1 checked every quote verbatim. The reviewer still needs to re-run a sample of searches and re-read a sample of quotes |
| 3 | MET | step 2 output above: only this task's paths plus T-AUD-454/455/456 files |

## Decisions the task did not specify
- OW0285/OW0286 (50° and 30°) are DESIGN_PARAMETER because the wiki line marks them `e.g.`. If they are read as
  claims about engines, they are OPEN.
- OW0274 (85 °C, framed as "ECT warm example") is PARTLY on L0889 (tier B, 89 °C on one gasoline engine), not
  DESIGN_PARAMETER, because the wiki line does not mark the value as an example.
- OW0287 reuses OW0265's six knock searches, because the quantity is the same (knock retard 0°).
- OW0272 is PARTLY on L0911, an untiered document that gives the same 2 min as light-off time. The note names L0148
  (tier C), which shows a car with no light-off after 300 s at idle.
- The questions are grouped by quantity/fault family: Q01 misfire lambda, Q02 misfire narrowband voltage, Q03 rich STFT,
  Q04 downstream O2 (air leak, dead cat), Q05 knock retard, Q06 NOx ceiling, Q07 misfire counters, Q08 ambient-air
  sample (lambda > 1.30, CO2 0.04 %).
- Long single heredoc commands were cut by the shell, and the guard refuses a helper script outside the write scope.
  So I made the CSV edits in six short `csv`-module calls.

## Pre-existing changes preserved
The untracked files of the parallel rows (T-AUD-446/450 at the start, T-AUD-454/455/456 at the finish) were not edited
or staged. I committed only by explicit path.

## Rollback
`git -C repo revert 538cbfc7` (and the RESULT commit) on `audit-T-AUD-446`, or drop the four T-AUD-451 files before
Cowork applies them with `dslice.py apply`.

## Remaining risks or uncertainties
- Several PARTLY rulings rest on tier D (L0960 Magneti Marelli manual, L0023 saved web page) or on one engine (L0878,
  L0889). They give the value under a different condition, and each note names that difference.
- The CONFIRMED OW0281 (O2 20.9 %) rests on a tier C analyser guide (L0131). OW0280 (ambient CO2 0.04 %, a
  PHYSICAL_CONSTANT) stays OPEN (Q08), because no local document states it.
- `## Time` in the note: 13 minutes from First action to finish line; context ABSENT (not shown to the session).
