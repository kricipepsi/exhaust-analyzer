# T-AUD-467 progress note

## Readiness

- (a) Starting state matches, with one soft deviation: branch `audit-T-AUD-446`; preconditions printed `checked`, no MISSING; frame printed P0 `wrote RULING_T-AUD-467.csv (25 facts) and QUESTIONS_T-AUD-467.csv (header only)`. `git status --porcelain` showed the T-AUD-463/466 RULING/QUESTIONS/notes (parallel rows) and also ` M apps/wired/audit_tasks/PROGRESS.md` and `?? apps/wired/audit_tasks/reviews/REVIEW_T-AUD-465.md` (Cowork's ledger and review files, not named in First action). Clone HEAD 9c7efc1. I do not touch those files.
- (b) No test to fail first (data row). Step 1 on the empty frame refuses it for the intended reason: `FAIL QUESTIONS_T-AUD-467.csv: no question rows` and `FAIL W0757: verdict '' not one of [...]`, exit 1.
- (c) Expected decisive value: P1 `OK T-AUD-467: 25 facts, ` plus counts per verdict and `questions=N`. All 25 facts are fault signatures, typical ranges or cat rules of thumb that the wiki presents as true of engines and catalysts, so DESIGN_PARAMETER is excluded for all; I expect mostly OPEN with some PARTLY.
- (d) No contradiction or missing decision: R1-R7 decide every choice.
- (e) Teach-back: fill the verdict/evidence columns of the 25 still-OPEN D23 facts from local-corpus searches (R2-R5) and group the OPEN ones into at most 9 research questions (R6). The decisive check is `dslice.py check T-AUD-467` printing P1 with exit 0.

## Assumptions worked past

- PROGRESS.md (modified) and REVIEW_T-AUD-465.md (untracked) were present at baseline. They are Cowork's files, not mine; I leave them as they are (soft, reviewer can see it in git status).
- W0868 and W0870 are "examples" in the wiki, but the wiki presents them as expected behaviour of a working catalyst, not as the tool's own choice, so they are not DESIGN_PARAMETER (R3).

## Search log

Two searches per family, read hits about 30 lines (R7). Rulings:
- W0867, W0870 CONFIRMED on L0148 (MOTOR, tier C): "Without an air pump, a 2% drop in CO is about the maximum..." and "converting 8% CO to .10% ... AIR".
- W0869 PARTLY on L0148: one test of 8 % to 0.10 % with AIR, not stated as the maximum drop.
- W0856, W0864 PARTLY on L0526 (Chalmers MSc thesis, tier B), Table A-2/A-3: after-cat O2 0.1 % (closed loop); after-cat CO 1.8 % at lambda 0.96 (rich mix).
- 20 OPEN in 8 questions. Near misses that cannot carry a verdict: L0150 (tier X) is the source of the whole wiki 07 catalyst table; L0010, L0152, L0156 tier X; L0158 tier D; L0124/L0122 (tier C) give direction only, no number; L0128 circular.

## Assumptions worked past

- (add) W0789 triangle sum: L0526 uses CO+CO2 < 15 % vol for a dilution correction. That is a different sum (no O2), so I ruled OPEN, not PARTLY (R3: a different quantity is PARTLY or OPEN; I took the stricter one).
- (add) W0801 "VACUUM_REGULATOR_DIAPHRAGM_RUPTURE" read as the vacuum-referenced fuel pressure regulator (the wiki line says unmetered fuel). L0122 gives "high CO" with no number, so OPEN (the hit matched words, not the number).
- (add) Direction-only evidence (no number) is OPEN, as in the accepted sibling rows, which all carry a numeric fix_value.

## Incidents

- A long heredoc (over about 8 KB) was cut by the shell wrapper and failed to parse; nothing was written. I split the fill into four short csv-module passes (searches, OPEN rows, ruled rows, questions).
- One wrong command: `dslice.py frame T-AUD-467X ...` (typo for a help check). It printed the usage line only; `ls local_ruling | grep 467` shows only my two files, so nothing was written.
- A Write of a helper script to `C:/4DApp/recheck/` was refused by impl_guard (not in Files to touch). I did not retry it.

## VERIFICATION GATE

```
$ timeout -k 5 120 .../dslice.py check T-AUD-467 .../D23_wiki_only.csv
OK T-AUD-467: 25 facts, CONFIRMED=2 PARTLY=3 CONTRADICTED=0 DESIGN_PARAMETER=0 OPEN=20, questions=8
exit 0
$ git status --porcelain
?? apps/wired/audit_tasks/progress_notes/T-AUD-467.md (+ 468, 469, 470: parallel rows)
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-467.csv, RULING_T-AUD-467.csv (+ 468-470: parallel rows)
```
Expected P1: met. Previous decisive failure (empty frame: `FAIL QUESTIONS_T-AUD-467.csv: no question rows`, `FAIL W0757: verdict ''`, exit 1): absent.

## CODE REVIEW

No code changed. Data self-review: every CONFIRMED/PARTLY rests on tier B or C (L0526 B, L0148 C), none NON-PETROL; no LEGAL_LIMIT or PHYSICAL_CONSTANT fact in the slice; no DESIGN_PARAMETER (every value is presented as true of engines or catalysts); quotes pass the verbatim check in step 1; each `searches` cell lists the main and delta regexes, at most 6 find calls per fact; the frame columns and row order are as written by frame (csv DictWriter with the same field order). Clean.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to finish | 2026-12-10T23:52:10Z | 2026-12-11T00:02:33Z | 10 | ABSENT (no context meter in this session) |
