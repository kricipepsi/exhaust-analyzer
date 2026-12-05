# Result

## Status
completed

## Summary
I ruled all 27 P2 RULE rows (RK0092–RK0129) of `apps/wired/audit_tasks/codeaudit/crosscheck_dtclab.csv` against the wiki registers, per R1–R4. Verdicts: MATCH 11, INTERNAL 11, CODE_ONLY 3, MISMATCH 2. The two MISMATCH rows feed fix rows:
- RK0100: the idle-context load ceiling is < 25 % in code. TW0108 gives the CLV idle/light-cruise band as < 30 %.
- RK0102: the high-load context load floor is > 45 % in code. TW0033 gives the CLV high-stress threshold as 70 %.

Both are in `historical_context_classifier.py`. That file cites `docs/DTC_VOCABULARY.md` §9, not the wiki. The full rulings table is in `progress_notes/T-AUD-33.md` § Rulings.

Branch and log:
```
$ git -C repo branch --show-current
fix/T-AUD-33
$ git -C repo log --oneline 8605564..HEAD
fdfaaf4 audit(T-AUD-33): rule the 27 dtclab code-vs-wiki rows
4816bc1 T-AUD-33: author DTCLab code-vs-wiki (27 RULE rows)
```
(`4816bc1` is Cowork's authoring commit and was already on the branch at start. `fdfaaf4` is mine.)

## Files changed
- `repo/apps/wired/audit_tasks/codeaudit/crosscheck_dtclab.csv`: 27 rows; only `wiki_claim`, `wiki_value`, `verdict` and `note` changed (committed `fdfaaf4`).
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-33.md`: created (uncommitted).
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-33.md`: created (uncommitted).

## Commands executed
- First action, Preconditions (`checked`, no `MISSING`), and step 1 before the edit (27 RULE errors, rc=1).
- I ran register searches with a throwaway helper `C:/4DApp/recheck/aud33/s.py`, which applies a regex to `quantity`/`condition`/`value` of W, TW, CW, OW, NW, SW and VW. I read the code lines in `freeze_frame_extractor.py`, `historical_context_classifier.py`, `mode06_evaluator.py`, `ranking.py`, `schemas/vocabulary.py`, `schemas/freeze_frame.py` and `config/mode_06_hex_dictionary.json`. I also read wiki pages `02`, `04`, `07` and `10`.
- I wrote the sheet with Python `csv.DictWriter` (`lineterminator='\n'`) from `C:/4DApp/recheck/aud33/rule.py`. A one-off `csv` patch then fixed the RK0103 note.
- I ran the Verification steps 1 and 2, the R1 field check and `git status --porcelain`.

## Validation evidence
Step 1: `0`, `0`, `CROSSCHECK OK crosscheck_dtclab.csv rows 27` (rc=0; full line `{'CODE_ONLY': 3, 'INTERNAL': 11, 'MATCH': 11, 'MISMATCH': 2}`). The previous decisive failure (27 `verdict 'RULE'` errors, no OK line) is gone.
Step 2: `0`, `27`, `RK0092`, `RK0129`.
R1 field check: `rows 27 27 ids_equal True bad []`. Header unchanged. LF line ends. 0 control characters.
`git status --porcelain` (after commit, before this RESULT): `?? apps/wired/audit_tasks/progress_notes/T-AUD-33.md`. With this file, it also lists `?? apps/wired/audit_tasks/results/RESULT_T-AUD-33.md`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | step 1 prints `0`, `0`, `CROSSCHECK OK crosscheck_dtclab.csv rows 27` (= P6) |
| 2 | MET | step 2 prints `0`, `27` (= P2), `RK0092`, `RK0129` |
| 3 | MET | note § Rulings: 27-row table (claim, quantity, code value, wiki claim, wiki value, verdict) and verdict counts CODE_ONLY 3, INTERNAL 11, MATCH 11, MISMATCH 2 |

## Decisions the task did not specify
- RK0093: `claims_rest.csv` labels the row "extreme cold ambient threshold < -10 °C". Line 105 holds `ignition_advance_deg < -10` (`ff_timing_retard_severe`). I ruled the quantity the line holds, MATCH TW0137, and the note says so. `claims_rest.csv` is not in my write scope. I wrote no blocker JSON: the defect is in an accepted input, not the spec, and no hand-back happened.
- RK0098: I ruled MATCH TW0114. The wiki's ECT < 60 °C "warm-up transition at fault time" is the same engine-state class as COLD_START_TRANSIT_FAULT.
- RK0100 and RK0102: I ruled MISMATCH against the wiki's fault-time CLV classification bands (TW0108 < 30 % and TW0033 > 70 %). Both bands and the classifier classify fault-time load into idle-type and high-load fault classes. The reviewer can downgrade them to CODE_ONLY if the condition is judged different. The wiki band includes light cruise, and the code adds an RPM condition.
- RK0097: I ruled MATCH as the upper end of TW0483, a TYPICAL_RANGE of 150–180 rpm for immobiliser OL-Fault cranking.
- RK0111/RK0112: I ruled MATCH against OBDLab OW0016/OW0024 (0–100 % physical sensor bounds), because no TW or W claim states the range.
- `wiki_value` has no unit, as in the accepted `crosscheck_comlab.csv`.
- I committed only the sheet. The note and RESULT stay uncommitted, as Verification's expected status lists them.
- Pinned values list P5 twice and no P4. I treated both as informational. Context's file counts omit `mode06_evaluator.py` (1 row). The total is still 27.

## Pre-existing changes preserved
none. The tree was clean at start (`git status --porcelain` empty).

## Rollback
`git -C C:/4DApp/repo revert fdfaaf4` (or `git reset --hard 4816bc1` on `fix/T-AUD-33`). Then delete the two untracked files.

## Remaining risks or uncertainties
- RK0098, RK0100, RK0102, RK0097 and RK0128 rest on condition judgements recorded above. The most contestable are the two MISMATCH rows.
- `claims_rest.csv` mislabels RK0093's quantity. A later task may want to correct that register.
- Throwaway scripts remain in `C:/4DApp/recheck/aud33/`, outside the clone.
