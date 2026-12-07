# Result

## Status
completed

## Summary
Ruled all 186 `RULE` rows from `CK0002` to `CK0286` (slice 1 of 7) in `apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv` against the COMLab, GASLab, and sibling lab wiki registers (`CW`, `W`, `TW`, `OW`, `NW`, `SW`, `VW`) and `wiki_claims_closing.csv`, and applied R5 (correction 1) re-checking all 90 first-run `MATCH` rows against R3 (79 kept with R3 quantity+condition notes, 11 changed: 8 `INTERNAL`, 3 `CODE_ONLY`). Verdict counts: `MATCH`: 79, `INTERNAL`: 57, `CODE_ONLY`: 43, `MISMATCH`: 7 (total 186).

## Files changed
- `apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv` (MODIFIED: 186 P2 `RULE` rows from `CK0002` to `CK0286`)
- `apps/wired/audit_tasks/progress_notes/T-AUD-30.md` (CREATED)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-30.md` (CREATED)

## Commands executed
- `C:/4DApp/.venv/Scripts/python.exe -I apps/wired/audit_tasks/codeaudit/crosscheck.py check ...` (baseline: 1303 RULE, 0 other ERROR)
- Python ruling script applying 186 verdicts via `csv.DictWriter(..., lineterminator="\n")`
- Python R5 correction script re-checking all 90 first-run `MATCH` rows against R3 (79 kept with quantity+condition notes, 11 re-ruled to `INTERNAL`/`CODE_ONLY`)
- Git Bash Verification step 1 (`crosscheck.py check` -> `/tmp/aud30.txt`): `1117`, `0`
- Git Bash Verification step 2 (`git diff -U0 6504f8f -- crosscheck_comlab.csv`): `0`, `186`, `CK0002`, `CK0286`

## Validation evidence
- Step 1: `1117` (`verdict 'RULE'` remaining), `0` (other `ERROR` lines).
- Step 2: `0` (non-RULE rows changed), `186` (total rows changed), `CK0002` (first changed), `CK0286` (last changed).

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Step 1 printed `1117` (P4) and `0` |
| 2 | MET | Step 2 printed `0`, `186` (P2), `CK0002`, `CK0286` |
| 3 | MET | `apps/wired/audit_tasks/progress_notes/T-AUD-30.md` discloses the 186-row rulings table and verdict counts |

## Decisions the task did not specify
- `CK0054`, `CK0062`, `CK0068`, `CK0071`, `CK0074`, `CK0075`, `CK0076` (fixed rule confidences `0.80`) and `CK0069` (legacy bank-asymmetry confidence cap `0.50`): re-ruled from `MATCH` (`CW0375`/`CW0376`) to `INTERNAL` per R3/R5.
- `CK0245` (`total fuel trim ≤ 10.0 %`, `2500 rpm, vacuum leak trim pattern`), `CK0258` (`CO2 < 12.0 % vol`, `C4 leak detection`), `CK0259` (`elevated O2 > 2.5 % vol`, `C4 leak detection`): re-ruled from `MATCH` to `CODE_ONLY` per R3/R5.
- `CK0009` (`_BACKPRESS_LOW_ABS = +5.0` vs `CW0437` `≈ 0 %`): ruled `MISMATCH` because `CW0437` states `≈ 0 %` for exhaust backpressure idle STFT while code uses `|trim| ≤ 5.0 %`.
- `CK0056` (`MIN_CONFIDENCE_THRESHOLD = 0.70` vs `CW0375` `≳ 0.80`): ruled `MISMATCH` against `CW0375` (`HIGH_ASSURANCE posterior floor`).
- `CK0129` (`_ENGINE_WARMED_REMEDIATION_TEMP_C = 75` vs `CW0184` `70 °C`): ruled `MISMATCH` against `CW0184` (`T-AUD-17`; note records `CW0185` also lists `75 °C`).
- `CK0179`, `CK0208` (`total_trim_correction_delta` `-200.0 – 198.44 %` vs `CW0079` `−200…+200 %`): ruled `MISMATCH` against `CW0079` per R3 (different numeric upper bound).

## Pre-existing changes preserved
- Pre-existing changes on `apps/wired/audit_tasks/T-AUD-30_codeaudit_comlab_code_vs_wiki_s1(2).md` and `apps/wired/audit_tasks/authoring/T-AUD-30.author.md` (correction 1) were preserved untouched.

## Rollback
- `git restore apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv` and remove the created note and result files.

## Remaining risks or uncertainties
- None for slice 1 (`CK0002`–`CK0286`). The 1117 remaining `RULE` rows belong to slices 2–7 (`T-AUD-47..52`).
