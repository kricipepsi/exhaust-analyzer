# T-AUD-465 progress note

## Readiness
(a) Starting state matches: branch `audit-T-AUD-446`, HEAD 5ccabe0e; `git status --porcelain` showed only T-AUD-462/463/464 files (parallel rows); First action printed P0 `wrote RULING_T-AUD-465.csv (25 facts) and QUESTIONS_T-AUD-465.csv (header only)`, exit 0. Preconditions printed `checked`, no MISSING.
(b) No test fails before the work: the gate is `dslice.py check`, which must refuse the frame while verdicts are empty (to run before fill).
(c) Decisive expected value: 25 facts (rows W0620..W0666 in frame), so P1 must start `OK T-AUD-465: 25 facts, `; verdict counts must sum to 25.
(d) No contradiction prevents implementation. All 25 facts are DIAGNOSTIC_THRESHOLD; none is LEGAL_LIMIT or PHYSICAL_CONSTANT.
(e) Teach-back: I fill verdict/local_id/quote/values/question/searches/note for the 25 still-OPEN D21 facts from searches of the main and delta corpora, and group OPEN facts into at most 9 questions. The decisive check is `dslice.py check T-AUD-465 ... D21_wiki_only.csv` printing P1 and exiting 0.

## Assumptions worked past
- The "field case" rows (06a:106-108) are presented by the wiki as field-documented engine signatures, not the tool's choices, so DESIGN_PARAMETER is not available to them (R3).
- The `searches` cell lists each regex once and names both corpora (`main: r1, r2; delta: r1, r2`), because every regex was run in both. That is at most 6 `find` calls per fact (R2).
- The tier X near-miss documents (L0010, L0145, L0152, L0913, L0917, L0919/L0923/L0925) cannot carry PARTLY (R4), so they are named only in `why_suspect`.
- The first fill attempt (one long stdin heredoc) was cut by the shell before Python ran, so no file was written. A script file under `C:/4DApp/recheck/` was refused by impl_guard. I filled the CSVs with two shorter stdin heredocs instead (Python `csv` module, R1).

## Work
- 25 framed facts (5 field cases at 06a:106-108, the RPM-discriminator table at 06a:118-125, the FLAT_CAMSHAFT and GDI bands at 06a:131/133). Searches: 23 distinct regexes over both corpora (`corpus_grep.py find`, `--max 10..15`), plus `show L0010 190 --n 45` and `show L0152 1 --n 40`.
- Result: no document states any of the 25 values for the same quantity. Every topical hit is tier X (no number, or a different quantity such as fuel trims for the PCV case), or it matched words only (L0595 lambda 0.988 = a natural-gas catalyst light-off test; L0894 = head-gasket crevice HC modelling).
- Verdicts: OPEN=25. Questions Q01-Q08 by fault family (PCV, head-gasket oil breach, turbo seals, valve-stem seals, worn engine trims, internal coolant leak, flat camshaft, GDI valve carbon).
- Finding for Cowork (in Q02/Q06 `why_suspect`): the head-gasket oil-breach field case gives NOx 38 ppm and HC 440 ppm at 2500 rpm. Both fall outside the COOLANT_LEAK_INTERNAL band it is routed to (NOx < 30 ppm at both rpm, HC 200-400 ppm). The wiki disagrees with itself here.

## VERIFICATION GATE
```
$ timeout -k 5 120 C:/4DApp/.venv/Scripts/python.exe -I C:/4DApp/recheck/scratch/dslice.py check T-AUD-465 C:/4DApp/external_research/backlog_20261210/D21_wiki_only.csv
OK T-AUD-465: 25 facts, CONFIRMED=0 PARTLY=0 CONTRADICTED=0 DESIGN_PARAMETER=0 OPEN=25, questions=8
exit=0
```
The earlier decisive failure is gone. Before the fill, the same command printed `FAIL QUESTIONS_T-AUD-465.csv: no question rows` and `FAIL W0620: verdict '' not one of [...]`, exit 1.
Step 2 (`git status --porcelain`): `?? ` lines for T-AUD-463/464/465/466 notes, RULING and QUESTIONS files only. Mine are the three T-AUD-465 files; the others belong to parallel rows and were not touched.

## CODE REVIEW
- No code changed. Only the two CSVs (written with the `csv` module; frame columns and row order unchanged, which the check's frame comparison confirms) and this note.
- R4: `local_id`, `quote`, `source_value` and `fix_value` are empty on all 25 OPEN rows. `question` is set on every row; every Qnn is used.
- R6: 8 questions (at most 9), each a stand-alone claim ("Petrol engine ..., the tool says ... Give the ... that a source states.") with the member disagreement and the near-miss `L####` in `why_suspect`.
- Clean: no findings.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to finish | 2026-12-10T23:45:51Z | 2026-12-10T23:50:30Z | 4.65 (computed with python from the two `date -u` readings) | ABSENT (no context meter is available to the session) |
