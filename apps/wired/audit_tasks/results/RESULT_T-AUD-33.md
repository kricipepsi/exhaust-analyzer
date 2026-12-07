# Result

## Status
completed

## Summary
Run 2 (correction 1, R5). I re-ruled RK0093 and re-checked every other MATCH row of `apps/wired/audit_tasks/codeaudit/crosscheck_dtclab.csv` against R3 (same quantity and condition, not only the same number). Two rows changed:
- **RK0093** MATCH TW0137 → **CODE_ONLY**. The claim is an extreme cold ambient threshold `< -10` °C, and TW0137 is a severe ignition timing retard threshold (another quantity). `grep -i 'ambient'` and `grep -i 'cold'` on all 7 registers find no ambient-temperature threshold. The note also records that `freeze_frame_extractor.py:104-105` holds `ignition_advance_deg < -10`, so the label in `claims_rest.csv` is wrong (not mine to edit).
- **RK0096** MATCH TW0135 → **MISMATCH**. The wiki states signed IAT − ECT `> 30` °C at rpm 0 (`02_freeze_frame_validity.md:132`), but the code tests `abs(iat_c - ect_c) > 30` (line 149). The code therefore also flags ECT above IAT, which is another quantity. `wiki_value` is the wiki's `> 30`.
- The other 9 MATCH rows (RK0092, 0094, 0095, 0097, 0098, 0111, 0112, 0128, 0129) keep the same quantity and condition and stay MATCH. The table is in `progress_notes/T-AUD-33.md` § Re-check.

Verdicts (27): CODE_ONLY 4, INTERNAL 11, MATCH 9, MISMATCH 3 (RK0096, RK0100, RK0102). The full rulings table is in the note under § Rulings (27 P2 rows, run 2).

Branch and log:
```
$ git -C repo branch --show-current
fix/T-AUD-33
$ git -C repo log --oneline 8605564..HEAD
078129c audit(T-AUD-33): re-rule RK0093 CODE_ONLY and RK0096 MISMATCH (correction 1, R5)
653f9b0 T-AUD-33 run 1: note and RESULT (left uncommitted by the implementer)
9b53ec0 T-AUD-33 correction 1: RK0093 false MATCH; re-check MATCH rows (R5)
fdfaaf4 audit(T-AUD-33): rule the 27 dtclab code-vs-wiki rows
4816bc1 T-AUD-33: author DTCLab code-vs-wiki (27 RULE rows)
```
`078129c` is the run-2 sheet commit. One more commit after it holds this note and RESULT (`docs(T-AUD-33): run-2 note and RESULT`). All commits are on `fix/T-AUD-33`. Nothing was pushed.

## Files changed
- `repo/apps/wired/audit_tasks/codeaudit/crosscheck_dtclab.csv`: rows RK0093 and RK0096, fields `wiki_claim`, `wiki_value`, `verdict` and `note` only (`078129c`).
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-33.md`: run-2 sections appended (readiness, assumptions, re-check, rulings, gate, review, time).
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-33.md`: rewritten for run 2.

## Commands executed
- Baseline: `git branch --show-current` → `fix/T-AUD-33`; `git status --porcelain` → empty; `grep -c ',RULE,'` → `0` (run 1 committed, per R5).
- Source reads: `sed -n '90,170p' labs/dtclab/dtclab/core/freeze_frame_extractor.py`, `historical_context_classifier.py` lines 15-60, `mode_06_hex_dictionary.json` lines 5-16.
- Wiki reads: `02_freeze_frame_validity.md` lines 55-66 and 128-134, `10_nonstart_diagnostics.md` lines 50-60, `07_catalyst_egr_evap.md` lines 84-92.
- Register greps on TW, W, CW, OW, NW, SW and VW: `grep -n -i 'ambient'`, `grep -n -i 'cold\|-10\b\|−10'`. Closing file: `grep -cE '^(TW0114|…|OW0024),' wiki_claims_closing.csv` → `0`.
- Edit: Python `csv.DictReader`/`DictWriter` (`lineterminator="\n"`), header unchanged.
- Verification steps 1 and 2 exactly as in `### Verification ###`, plus a Python R1 field check.

## Validation evidence
Step 1: `0`, `0`, `CROSSCHECK OK crosscheck_dtclab.csv rows 27` (rc=0; the full line ends `{'CODE_ONLY': 4, 'INTERNAL': 11, 'MATCH': 9, 'MISMATCH': 3}`).
Step 2: `0`, `27`, `RK0092`, `RK0129`. `git status --porcelain` before the commit showed the sheet and the note modified.
R1 field check: `rows 27 27 ids_equal True bad []`. CR count `0`, control characters `0`.
The previous decisive failure is gone: RK0093 no longer links TW0137, and no MATCH row links a wiki claim for another quantity or condition.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | step 1 prints `0`, `0`, `CROSSCHECK OK crosscheck_dtclab.csv rows 27` |
| 2 | MET | step 2 prints `0`, `27`, `RK0092`, `RK0129` |
| 3 | MET | note § Rulings (27 P2 rows, run 2): table of claim, code value, wiki claim, wiki value and verdict, plus the counts CODE_ONLY 4, INTERNAL 11, MATCH 9, MISMATCH 3 |

## Decisions the task did not specify
- RK0093: R5 rules that the claim's quantity (cold ambient) governs, not what the line holds. I followed R5 and kept the line's true content in the note (B1 in the note).
- RK0096: I treat signed versus absolute difference as another quantity, so MISMATCH, not a MATCH with a caveat. Reason: Context says "a wrong MATCH hides a drift", and the code fires on a case (ECT − IAT > 30) that the wiki does not state.
- RK0097 stays MATCH. The code's ceiling (≤ 180) is the upper end of the wiki's 150–180 cranking band in the OL-Fault no-start freeze frame, which is the section the code's docstring cites.
- RK0098 stays MATCH. The wiki's §2.3 table classes fault-time ECT < 60 °C as the warm-up-transition engine state, which is the state the classifier assigns.
- Starting state `0` RULE, not `27`: SOFT. R5 explains it, so I wrote no blocker JSON.

## Pre-existing changes preserved
The tree was clean at start. Run 1's commits and Cowork's commits are untouched.

## Rollback
`git -C repo revert 078129c` (sheet), or `git -C repo restore --source=fdfaaf4 apps/wired/audit_tasks/codeaudit/crosscheck_dtclab.csv`.

## Remaining risks or uncertainties
- RK0093's label in `claims_rest.csv` (cold ambient) is wrong for line 105 (timing retard). If the claim is relabelled, the row would be MATCH TW0137. That decision belongs to Cowork.
- RK0097 and RK0098 are the closest remaining MATCH calls (a range end, and the classifier versus the flag on the same §2.3 ECT boundary). The reviewer may want to confirm them.
