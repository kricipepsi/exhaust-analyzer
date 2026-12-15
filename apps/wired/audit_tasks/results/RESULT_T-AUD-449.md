# Result

## Status
completed

## Summary
The 25 still-OPEN facts of wiki-only slice D05 (OBDLab wiki: STRESS_IDLE load, VE bands, VE-formula constants, narrowband O2 voltage/frequency/rise time, wideband NB-sim, λ mismatch gate, fuel-trim thresholds) are ruled from searches of the main and delta corpora: CONFIRMED=1, PARTLY=11, CONTRADICTED=0, DESIGN_PARAMETER=4, OPEN=9. The 9 OPEN facts are grouped into 5 research questions (Q01 VE at raised idle, Q02 O2 switching-frequency floor, Q03 O2 rise time, Q04 wideband NB-sim output, Q05 +25 % stress-idle trim).

## Files changed
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-449.csv` (created by First action, filled)
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-449.csv` (created by First action, 5 questions)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-449.md`
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-449.md`

## Commands executed
- First action: `git branch --show-current` → `audit-T-AUD-446`; `git status --porcelain` → empty; `dslice.py frame ...` → P0.
- Preconditions loop → `checked`, no MISSING.
- `corpus_grep.py find` (main) and `--corpus delta_paths_20261210.txt find` per fact; regexes recorded in each `searches` cell; `show` on L0133, L0028, L0862, L0960, L0158, L0686, L0025, L0951.
- Tiers: `grep -h "^L####," source_tiers/TIERS_T-AUD-*.csv`.
- Fill: inline `python -I -` (stdin) in three batches using `csv.DictReader`/`DictWriter`.
- Verification steps 1 and 2.

## Validation evidence
- Step 1: `OK T-AUD-449: 25 facts, CONFIRMED=1 PARTLY=11 CONTRADICTED=0 DESIGN_PARAMETER=4 OPEN=9, questions=5`, exit 0. The pre-fill failure (`FAIL QUESTIONS_T-AUD-449.csv: no question rows`, `FAIL OW0102: verdict ''`) is absent.
- Step 2 (before commit): `?? ` lines for my RULING/QUESTIONS/note, plus the T-AUD-446 and T-AUD-448 parallel rows' RULING, QUESTIONS and notes only.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | step 1 prints P1, exit 0 (above) |
| 2 | MET (reviewer sample pending) | every non-DESIGN_PARAMETER row has `searches` as `main: ...; delta: ...`; CONFIRMED on L0804 tier B; PARTLY on tiers B-D; no L0128; quotes verified by `dslice.py check` |
| 3 | MET | step 2 output lists only Files-to-touch paths and parallel rows' files |

## Decisions the task did not specify
- OW0145 (≥ 8 crossings / 10 s at StI): L0133 (tier C) gives the same value at 2500 rpm. I ruled PARTLY, not CONFIRMED, because the wiki's StI is the VIN-specific `stress_idle_rpm_target`, not a fixed 2500 rpm. Upgrade to CONFIRMED if the reviewer reads StI as 2500 rpm (the wiki line 501 says "source: 2500 RPM").
- OW0129 (28.97 g/mol): L0688 (tier C) gives 28.96. I ruled PARTLY (nearby value), not CONTRADICTED.
- OW0130 (273.15): the only same-quantity use (T − 273.15) is in L0565, tier B NON-PETROL, so PARTLY; L0804 (tier B) gives T0 = 273.15 K as a standard temperature, which I treated as a different quantity.
- OW0102, OW0136, OW0140, OW0158 are DESIGN_PARAMETER: tool state-bucket definition, tool voltage-to-lambda zones, and the tool's analyser-vs-ECU mismatch gate. OW0102's member W1285 gives 40–60 % for the same bucket (named in the note).
- OW0124/OW0127: L0158's 95 % "under load" was treated as a different engine state from stress idle, so OPEN rather than PARTLY.
- Long source lines: `quote` is a verbatim span of one line (≥ 15 characters), not the whole line.

## Pre-existing changes preserved
Parallel rows' untracked files (T-AUD-446, T-AUD-448: RULING, QUESTIONS, progress notes) were not touched or staged.

## Rollback
`git -C C:/4DApp/repo revert <commits below>` on `audit-T-AUD-446`, or drop the commits on the task branch.

## Remaining risks or uncertainties
- The PARTLY/CONFIRMED line for OW0145 and the DESIGN_PARAMETER call for OW0158 (which some members tie to O2_SENSOR_BIASED signatures) are judgement calls for the reviewer.
- The CSVs are written with CRLF line endings (csv module default); git warns it will normalise them to LF.

## Branch and log
```
$ git -C C:/4DApp/repo branch --show-current
audit-T-AUD-446
$ git -C C:/4DApp/repo log --oneline 80d5a092..HEAD   (80d5a092 = HEAD at First action)
804e0a51 ledger(T-AUD-447): accept; register answer row T-AUD-476
48f9e8ca docs(T-AUD-449): progress note and RESULT
1ed5e5d2 audit(T-AUD-447): apply D03 ruling (1 PARTLY) to RULINGS.csv; FACTS rebuilt (OPEN 914, PARTLY 313)
f4a1cf8f audit(T-AUD-449): local ruling of D05 wiki-only slice (25 facts, 5 questions)
```
This row's commits are f4a1cf8f, 48f9e8ca and the commit that adds this branch/log update. 1ed5e5d2 and 804e0a51 are Cowork's T-AUD-447 commits on the shared branch. After them, step 1 still prints P1.
