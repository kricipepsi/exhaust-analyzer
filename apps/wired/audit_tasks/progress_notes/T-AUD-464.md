# T-AUD-464 progress note

## Readiness
(a) Starting state matches: branch `audit-T-AUD-446`; `git status --porcelain` lists only T-AUD-462/463 files (parallel rows); First action printed P0 `wrote RULING_T-AUD-464.csv (25 facts) and QUESTIONS_T-AUD-464.csv (header only)`; Preconditions printed `checked` with no `MISSING`; repo HEAD bcae528d4c0ffec2884d3f7fd97780d96b102405.
(b) No test to make fail (data row): the framed files are empty, so step 1 must refuse them before the fill; it is run only at the finish.
(c) Expected value derived from the searches: 25 OPEN facts, 0 of the other verdicts, 7 questions -> `OK T-AUD-464: 25 facts, ... OPEN=25, questions=7` (exact wording is the script's).
(d) No contradiction or missing decision: R1-R7 decide every choice; all 25 facts are fault-signature values that the wiki presents as true of engines, so none is DESIGN_PARAMETER.
(e) Teach-back: fill the verdict columns of RULING_T-AUD-464.csv from a search of both local corpora and group the OPEN facts into self-contained research questions in QUESTIONS_T-AUD-464.csv. The decisive check is `dslice.py check T-AUD-464 ...` printing P1 with exit 0.

## Assumptions worked past
- One regex run once in a corpus is counted against each fact it serves; no fact names more than 6 `find` calls.
- Hits in tier-X documents (L0010, L0150, L0152, L0156, L0921) and off-condition hits (misfire HC 2000 ppm in L0154, analyser CO tolerance in L0910) do not decide a fact under R3/R4; they are named as near-miss evidence in `why_suspect`.
- Rows 14-24 ("field case" values) are presented by the wiki as field-documented engine readings, so they are OPEN, not DESIGN_PARAMETER.

## Work
- 19 regexes run with `$CG find` (main corpus) and `$CG --corpus $DELTA find` (PDF extracts); hits read with `$CG show` (L0010:120, L0150:76, L0152:1, L0154:118, L0158:90, L0910:236, L0921:1512). Tiers looked up with `grep -h "^L####," source_tiers/TIERS_T-AUD-*.csv`.
- Result: all 25 facts OPEN. Every numeric hit is tier X (L0010, L0150, L0152, L0156, L0921: PARTLY may not rest on X), or a different quantity or condition (L0154 tier D: 2000 ppm HC for a fouled-plug misfire; L0910 tier B: 3.0 % CO as an analyser tolerance step; L0595/L0735: lambda 0.988 in catalyst bench tests), or has no number (L0158 tier D: plugged PCV gives elevated CO).
- 7 questions: Q01 FPR LTFT (1 fact), Q02 GDI HPFP leak (2), Q03 valve seals at idle (4), Q04 piston rings idle/2500 (6), Q05 catastrophic oil burn HC (1), Q06 ring and valve-seal field cases (8), Q07 stuck-open PCV field case (3).
- Both CSVs edited with Python's `csv` module through stdin (impl_guard refused a scratch script file under `recheck/`, outside Files to touch); only the FILL columns changed; row order kept.

## VERIFICATION GATE
- Step 1: `timeout -k 5 120 C:/4DApp/.venv/Scripts/python.exe -I C:/4DApp/recheck/scratch/dslice.py check T-AUD-464 C:/4DApp/external_research/backlog_20261210/D20_wiki_only.csv` -> `OK T-AUD-464: 25 facts, CONFIRMED=0 PARTLY=0 CONTRADICTED=0 DESIGN_PARAMETER=0 OPEN=25, questions=7`, exit 0 (P1). Previous decisive failure: the check on the empty frame was NOT RUN before the fill; after the fill it prints no fail line.
- Step 2: `git status --porcelain` -> my four paths plus RULING_/QUESTIONS_/progress notes of T-AUD-463, 465, 466 (parallel rows, not touched).

## CODE REVIEW
- No code changed (data row). Self-review of the CSVs: 25 rows, row order and frame columns unchanged (check passes the frame comparison); each OPEN row has a question id used in QUESTIONS; `local_id`, `quote`, `source_value`, `fix_value` empty for OPEN (R4); each `searches` names main and delta regexes, at most 6 `find` calls per fact (R2); every claim names petrol, condition, the wiki value and ends "that a source states" (R6). No findings.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| First action to verification | 2026-12-10T23:45:33Z | 2026-12-10T23:50:54Z | 5 | ABSENT (no context meter in session) |
