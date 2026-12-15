# T-AUD-459 progress note

Task: `repo/apps/wired/audit_tasks/T-AUD-459_dslice_459(2).md` (D15 wiki-only slice, 25 facts). Plan: NONE.

## Readiness

- (a) Starting state matches: branch `audit-T-AUD-446`; `git status --porcelain` showed only the files of T-AUD-457..458
  (RULING_/QUESTIONS_ CSVs and progress notes); frame printed P0 `wrote RULING_T-AUD-459.csv (25 facts) and
  QUESTIONS_T-AUD-459.csv (header only)`. Preconditions printed `checked`, no `MISSING`.
- (b) Step 1 before the fill fails for the intended reason: `FAIL QUESTIONS_T-AUD-459.csv: no question rows` and
  `FAIL W0088: verdict '' not one of [...]`, exit 1.
- (c) Decisive expected value: 25 facts, each with one verdict; the counts are unknown until the searches run, so the
  check is P1's shape `OK T-AUD-459: 25 facts, CONFIRMED=.. PARTLY=.. CONTRADICTED=.. DESIGN_PARAMETER=.. OPEN=.., questions=N`
  with the counts summing to 25 and N <= 9. 9 of the 25 facts are PHYSICAL_CONSTANT, so they cannot be DESIGN_PARAMETER.
- (d) No contradiction or missing decision: R1-R7 decide every choice; `dslice.py check` enforces R3-R5 mechanically.
- (e) Teach-back: I fill the verdict and evidence columns of the 25 framed facts from searches of the main and delta
  corpora, and group the OPEN facts into at most 9 self-contained research questions. Done is step 1 printing
  `OK T-AUD-459: 25 facts, ...` with exit 0 and `git status` showing only my four files plus the parallel rows' files.

## Assumptions worked past

- A source that agrees on the direction only (exhaust leak gives false lean, L0930) is PARTLY under R3 "same direction",
  with a fix_value that says no magnitude is stated (W0101, W0102). OPEN was the alternative; R3 names direction.
- W0091 (Hcv = 4 for methane): L0901 gives 4.000 for CNG, not pure methane: PARTLY (another fuel), not CONFIRMED.
- W0142/W0143: L0206 gives 14.7 % / 0.6 % "before catalyst" in a good system with no rpm; the wiki says healthy warm
  idle: PARTLY (engine-out, rpm not stated).
- W0144/W0147 (chemical efficiency 0.96/0.67): the source gives the inputs (L0206) but not the ratio; computing it is
  not a document statement, so OPEN (R3 "no document speaks to this quantity").
- W0193 (CO > 0.8 % failing cat): L0206's 0.5 % "good system with catalyst" is a different quantity (good-system bound
  against a failure switch point), so OPEN, with the near-miss in Q06.
- W0117 and W0137 are DESIGN_PARAMETER: the wiki presents the 60 s stabilised idle as the tool gate TEST_PRECONDITIONS
  (08_diagnostic_tactics.md:101) and the near-14 % edge as the tool gate SUM_VALID_MIN = 14.0 that gives `INVALID`
  (02_combustion_foundations.md:153, :158). W0137 was not searched (R2 exempts DESIGN_PARAMETER); W0117 was searched.
- Write path: `impl_guard` refused a throwaway fill script under `C:/4DApp/recheck/` (not in Files to touch), so the
  CSVs were filled by inline `python -I -` runs with the `csv` module; quotes were read from the source lines by code.

## VERIFICATION GATE

- Step 1 `timeout -k 5 120 C:/4DApp/.venv/Scripts/python.exe -I C:/4DApp/recheck/scratch/dslice.py check T-AUD-459 C:/4DApp/external_research/backlog_20261210/D15_wiki_only.csv`:
  `OK T-AUD-459: 25 facts, CONFIRMED=1 PARTLY=7 CONTRADICTED=0 DESIGN_PARAMETER=2 OPEN=15, questions=6`, exit 0 (P1).
  The earlier decisive failure (`FAIL QUESTIONS_T-AUD-459.csv: no question rows`, `verdict ''`) is absent.
- Step 2 `git status --porcelain`: my four files plus the RULING_/QUESTIONS_/note files of T-AUD-460..462 only.

## CODE REVIEW

- No code changed. Data review: 25 rows, row order and frame columns unchanged (step 1 frame check passes).
- Every non-DESIGN row names the regexes of both corpora (at most 3 regex pairs, 6 `find` calls, per fact).
- No verdict rests on L0128, a tier X document, or a 4D rule line. CONFIRMED (W0171) rests on L0126 tier C petrol.
- Every OPEN row has a question id; Q01-Q06 are all used; each claim states the petrol condition and the wiki values.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to finish line (one phase; no clock read at the readiness stop) | 2026-12-10T23:33:57Z | 2026-12-10T23:43:20Z | 9 | ABSENT |
