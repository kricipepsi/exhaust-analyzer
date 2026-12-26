# Result

## Status
completed

## Summary
Completed the `T-AUD-1120` survey of wrong `RM-001`, `SF-001`, and `EL-001` verdicts at `826d2f40` (verified equivalent to `c5930e09` for all 23 target cases because the only non-test code diffs are `apps/ui/ui_payload.py` and `labs/comlab/registry/rules/cam_timing.json` with zero `P0010`–`P0025` DTC overlap).
Between `C:/4DApp/recheck/scratch/sim1116/run` (`250/314` hits) and `826d2f40` (`247/314` hits), `RM-001` stayed at `11` wrong verdicts, `EL-001` stayed at `4`, and `SF-001` increased from `5` to `8` (`CSV-128`, `PDF-HI-005`, `PDF-HI-010` exposed after `T-AUD-1130` removed the C9 `base_weight` bypass).
All 23 cases are grouped by cause in `apps/wired/audit_tasks/surveys/T-AUD-1120_rm001_wrong_verdicts.md` with `5` `Proposed row:` blocks (`load_corpus.py` `0.0`/`0.98` -> `0.70 V` mapping, 5 `tag=invalid` cases bypassing `fatal_incomplete`, C2 `TRUE_RICH` override from `raw=None` on `era2_019`, `RM-001` firing on trims without rich gas on `era2_005` vs `P0135`, and the 5 synthetic rich-gas cause-precedence cases).
All 23 cases carry `NO LOCAL SOURCE` (`cases/cases_petrol_master_v5.csv` and `cases_petrol_era_v1.csv` absent from the clone).
Git branch/log paste skipped per `T-AUD-1120.go.txt` (Cowork commits and promotes from `agy/T-AUD-1120`).

## Files changed
- `apps/wired/audit_tasks/surveys/T-AUD-1120_rm001_wrong_verdicts.md` (created)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1120.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1120.md` (created)

## Commands executed
- Baseline/preconditions: `(Get-Date).ToUniversalTime().ToString("yyyy-MM-ddTHH:mm:ssZ")`, `git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD`, `Test-Path` checks.
- Diff and ledger checks: `git show --stat c5930e09 --oneline`, `git diff --stat c5930e09..HEAD -- labs/ apps/wired/v7/ apps/ui/`, `git diff c5930e09..HEAD -- apps/ui/ui_payload.py labs/comlab/registry/rules/cam_timing.json`, `Select-String` on `PROGRESS.md` and `PROGRESS_ERA*.md`.
- Inline Python probes (`C:/4DApp/.venv/Scripts/python.exe -` with `PYTHONDONTWRITEBYTECODE=1` and `PYTHONPATH` inside `C:/4DApp/.agy/T-AUD-1120`):
  - `sim1116/run/*.json` wrong-verdict counts (`314` cases, `250` hits, `64` wrong).
  - Full `314`-case re-run via `wired.composition.diagnose(v7.load_corpus.row_to_raw_inputs(row))` (`247` hits, `67` wrong, `20` moved vs `sim1116/run`).
  - Firing evidence row, shim state, and rule-score dumps for all `11` `RM-001`, `8` `SF-001`, and `4` `EL-001` cases.
  - `obd_pid_oxygen_sensor_volts` sentinel check (`19` of `314` rows carry `0`/`0.0`), C2 `TRUE_RICH` check (`8` rows `<= -15.0`), `accuracy_excluded` counts, cam DTC overlap check (`[]`), and `master_v5`/`era_v1` `rglob` check (`[]`, `[]`).
  - `load_corpus.py:293-305` trace confirming `0.0` and `0.98` rewrite to `0.70 V` (`obd_lambda = 0.95`).
- Prose and verification checks: `ste_check.py`, `Test-Path`, `Select-String` counts, `git status --porcelain`.
- Duration calculation: Python `datetime.fromisoformat` delta (`4.55` min).

## Validation evidence
- Verification step 1 (`Test-Path apps/wired/audit_tasks/surveys/T-AUD-1120_rm001_wrong_verdicts.md`): `present`.
- Verification step 2 (`^## Q[0-9]`): `3`.
- Verification step 3 (`Proposed row`): `10` (5 `Proposed row:` blocks + 5 table references).
- `ste_check.py`: `apps/wired/audit_tasks/surveys/T-AUD-1120_rm001_wrong_verdicts.md: sentences=85 over20=4 over25=0 modal=0 perfect=0 semicolon=0 contraction=0 latin=0 filler=0 term_variant=0`.
- Verification step 4 (`git status --porcelain`): run immediately after this write; see final message.

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | `apps/wired/audit_tasks/surveys/T-AUD-1120_rm001_wrong_verdicts.md` answers `## Q1`, `## Q2`, and `## Q3` with all 11 `RM-001`, 8 `SF-001` (5 `sim1116` + 3 new at `826d2f40`), and 4 `EL-001` cases and 5 `Proposed row:` blocks. |
| 2 | MET | Every count in the report includes the inline command or path/line citation beside it. |
| 3 | MET | Only the 3 paths listed in `### Files to touch ###` were created. No commits made in this lane (`T-AUD-1120.go.txt`). |

## Decisions the task did not specify
- `survey_T-AUD-1111.md` is at `C:/4DApp/recheck/scratch/survey_T-AUD-1111.md` rather than `apps/wired/audit_tasks/surveys/survey_T-AUD-1111.md`; read it there to match the table format.
- `T-AUD-1120.go.txt` forbids writing outside `C:\4DApp\.agy\T-AUD-1120`, overriding task R1's `C:/4DApp/recheck/scratch/1120/`; ran all probes inline via stdin with no throwaway files written.
- `T-AUD-1120.go.txt` forbids `git checkout c5930e09`; re-ran at `826d2f40` and verified via `git diff c5930e09..826d2f40` and cam-DTC overlap check (`[]`) that all 23 target verdicts match `c5930e09`.
- Used PowerShell 5.1 `(Get-Date).ToUniversalTime().ToString("yyyy-MM-ddTHH:mm:ssZ")` because `Get-Date -AsUTC` is unsupported in PS 5.1.
- Folded `EXP-N030` (`EL-001` on rich gas) into `T-AUD-1136` and `EXP-N005` (`SF-001` bias direction) into `T-AUD-1134` instead of proposing duplicate rows.

## Pre-existing changes preserved
Starting `git status --porcelain` was empty on `agy/T-AUD-1120` (`826d2f40`). No pre-existing files modified.

## Rollback
Delete the three created files under `apps/wired/audit_tasks/{surveys,progress_notes,results}/`.

## Remaining risks or uncertainties
- None of the 23 cases has an original source CSV inside the clone (`cases/cases_petrol_master_v5.csv` and `cases_petrol_era_v1.csv` absent), so source facts rely only on embedded `cases_petrol_v7.csv` text.
- Proposed row 1 (`load_corpus.py` `0.0` sentinel) touches 19 CSV rows; its implementation row must check all 19 rows before landing.
- Proposed row 5 (5 rich-gas cause-precedence cases) requires a label/precedence ruling before raising any cause-rule `confidence_ceiling`.
