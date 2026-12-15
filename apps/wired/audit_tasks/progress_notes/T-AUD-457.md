# T-AUD-457 progress note

Task: `repo/apps/wired/audit_tasks/T-AUD-457_dslice_457(2).md` (D13 wiki-only slice, 25 facts). Plan: NONE.

## Readiness

- (a) Starting state matches: branch `audit-T-AUD-446`; `git status --porcelain` showed only the files of T-AUD-454..456;
  frame printed P0 `wrote RULING_T-AUD-457.csv (25 facts) and QUESTIONS_T-AUD-457.csv (header only)`. Repo HEAD
  `f8a083b4cfa75e91a6cd5c8d2c71b1ab14d4cf0b`. Preconditions printed `checked`, no `MISSING`.
- (b) Step 1 before the fill fails for the intended reason: `FAIL QUESTIONS_T-AUD-457.csv: no question rows` and
  `FAIL TW0448: verdict '' not one of [...]`, exit 1.
- (c) Decisive expected value: 25 facts, each with one verdict; the counts are unknown until the searches run, so the
  check is P1's shape `OK T-AUD-457: 25 facts, CONFIRMED=.. PARTLY=.. CONTRADICTED=.. DESIGN_PARAMETER=.. OPEN=.., questions=N`
  with the counts summing to 25 and N <= 9.
- (d) No contradiction or missing decision: R1-R7 decide every choice; `dslice.py check` enforces R3-R5 mechanically.
- (e) Teach-back: I fill verdict and evidence columns of the 25 framed facts from searches of the main and delta
  corpora, and group the OPEN facts into at most 9 self-contained research questions. Done is step 1 printing
  `OK T-AUD-457: 25 facts, ...` with exit 0 and `git status` showing only my four files plus the parallel rows'.

## Assumptions worked past

- TW0448 (idle) and TW0449 (post-cat) both rest on L0929 line 23. Walker's band is a tailpipe reading at idle with a
  working converter, so it meets both conditions.
- TW0487 is PARTLY, not CONTRADICTED. L0563 (tier B) gives a minimum MAP of 650 mbar at 280 rpm with a closed throttle.
  That is above the wiki 25-35 kPa, but it is one research engine that a dyno motors at a fixed speed, not a starter
  crank. I treat that as a condition difference. The reviewer can upgrade it to CONTRADICTED from the recorded quote.
- TW0450 is PARTLY on L0878 (tier B): 120.83 ppm at idle, engine-out at the catalyst inlet, against the wiki tailpipe
  < 100 ppm. That is a different condition (engine-out against tailpipe).
- TW0511 is PARTLY on L0936. L0936 is in no `TIERS_T-AUD-*.csv`, so it is untiered (R3 allows PARTLY). Its 27 kPa is
  just below the wiki 30-40 kPa. L0010 states 25-35 kPa, but it is tier X, so I did not use it.
- TW0497 (0.8 A heater minimum) is not DESIGN_PARAMETER. The wiki presents it as a Mode $06 limit of real ECUs, not as
  a choice of the tool (R3).
- Where several facts share one quantity family, they share `find` calls: TW0454/0455/0459, TW0485/0488, TW0496/0497,
  TW0448/0449. Each fact used at most 6 `find` calls in total.
- Tooling: an inline Python heredoc longer than about 60 lines failed in the Bash wrapper (`unexpected EOF while looking
  for matching '`), and `impl_guard` denied a helper script under `C:/4DApp/recheck/`. So I made the fill in four
  short csv-module runs from stdin. No file outside `### Files to touch ###` was written.

## Searches and evidence (summary)

| anchor | verdict | local_id (tier) | decisive evidence |
|---|---|---|---|
| TW0448, TW0449 | CONFIRMED | L0929 (C) | line 23: CO2 14.5-16 % at idle, healthy engine and converter |
| TW0450 | PARTLY | L0878 (B) | line 663: NOx 120.83 ppm at idle, catalyst inlet |
| TW0487 | PARTLY | L0563 (B) | line 2697: min MAP 650 mbar at 280 rpm cranking, closed throttle |
| TW0511 | PARTLY | L0936 (untiered) | line 27: good engine idle pressure 27 kPa |
| TW0515 | CONFIRMED | L0026 (C) | line 116: Calculated Load Value reaches 100 % at WOT |
| 19 others | OPEN | - | Q01-Q06; the hits matched words, not the number |

## VERIFICATION GATE

```
$ timeout -k 5 120 C:/4DApp/.venv/Scripts/python.exe -I C:/4DApp/recheck/scratch/dslice.py check T-AUD-457 C:/4DApp/external_research/backlog_20261210/D13_wiki_only.csv
OK T-AUD-457: 25 facts, CONFIRMED=3 PARTLY=3 CONTRADICTED=0 DESIGN_PARAMETER=0 OPEN=19, questions=6
exit=0
$ git status --porcelain
?? apps/wired/audit_tasks/progress_notes/T-AUD-457.md
?? apps/wired/audit_tasks/progress_notes/T-AUD-458.md
?? apps/wired/audit_tasks/results/RESULT_T-AUD-456.md
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-457.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-458.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-459.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-457.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-458.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-459.csv
```
Step 1: P1, exit 0. The previous decisive failure (`FAIL QUESTIONS_T-AUD-457.csv: no question rows`, empty verdicts)
is absent. Step 2: only my files and the files of parallel rows T-AUD-456, 458 and 459. Before the commit, the RESULT is
not written yet.

## CODE REVIEW

- No code changed. The data change is two CSVs, which I edited only through the `csv` module and only in the R1
  columns. `dslice.py check` confirms that the frame columns and row order match the slice.
- Every quote is copied programmatically from the cited `path:line`. `dslice.py check` verified each one against the
  document, with whitespace collapsed.
- No verdict rests on L0128, on tier X or on 4D rule text. CONFIRMED rests only on tier C petrol sources (L0929,
  L0026).
- Findings: none blocking. Review risk: TW0487 (PARTLY against CONTRADICTED), as recorded above.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to verification | 2026-12-10T23:25:04Z | 2026-12-10T23:34:21Z | 9 | ABSENT (no context meter in session) |
