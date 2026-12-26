# Result

## Status
completed

## Summary
Completed survey `T-AUD-1151` mapping viable v7 petrol cases to `HIGH`-decoding VINs from the VINLab test pool.
`0` of `293` viable cases name make, model, and a `1990-2010` year (`cases_petrol_v7.csv` lacks those columns, and `VinDNA` has no `model` attribute).
`0` of `293` viable cases match any of the `5` `HIGH`-decoding VINLab test-pool VINs on make and year.
Reconciled `REPORT.md:44` (`257 PARTIAL, 37 NONE`) against `seeds_repo.json` (`295` seeds: `258 PARTIAL, 37 NONE`; viable only: `258 PARTIAL, 35 NONE`, `0 HIGH`).
Documented `run_suite.py` and `load_corpus.py` integration points (including the `16` `obd_pid_oxygen_sensor_volts == 0.0` rows that fail `_OBD_WIDEBAND_LAMBDA_MIN = 0.7` on wideband VINs and the `3` bank-2 rows) and authored one `Proposed row:` block (tier 2).

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-26T01:33:17Z | 2026-12-26T01:36:40Z | 3.4 | ABSENT |

## Files changed
- `apps/wired/audit_tasks/surveys/T-AUD-1151_full_mode_vin_map.md` (CREATE)
- `apps/wired/audit_tasks/surveys/T-AUD-1151_full_mode_vins.csv` (CREATE)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1151.md` (CREATE)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1151.md` (CREATE)

## Commands executed
- Baseline and preconditions check (PowerShell): `git status --porcelain`, `git branch --show-current` (`agy/T-AUD-1151`), `git rev-parse --short HEAD` (`826d2f40`), `Test-Path` on survey dir, `cases_petrol_v7.csv`, and `probe.py`.
- P1 lookup and reconciliation against `apps/wired/audit_tasks/PROGRESS.md:69`, `C:/4DApp/recheck/scratch/comlab_20261224/REPORT.md:44`, `seeds_repo.json`, and `seeds_main.json`.
- Inline Python scans (`C:/4DApp/.venv/Scripts/python.exe -` with worktree `PYTHONPATH`):
  - decoded all `7` unique v7 corpus VINs and scanned text columns for make/model/year/chassis keywords;
  - scanned `labs/vinlab/**/*.py` (`97` tokens, `5` `HIGH`), all non-graph/non-db `labs/vinlab/**/*` (`1622` tokens, `5` `HIGH`), and repo-wide `apps/` + `labs/` (`1927` tokens, `13` `HIGH`);
  - checked `obd_pid_oxygen_sensor_volts` against `_OBD_WIDEBAND_LAMBDA_MIN = 0.7` / `_OBD_WIDEBAND_LAMBDA_MAX = 1.3` (`16` rows at `0.0`), `obd_number_of_banks == 2` (`3` rows), and `override_upstream_o2_type` (`0` rows);
  - generated `apps/wired/audit_tasks/surveys/T-AUD-1151_full_mode_vins.csv` (`293` viable rows + header).
- `### Verification ###` steps 1-4 (PowerShell equivalents) and `ste_check.py`.

## Validation evidence
- Step 1 (`Test-Path apps/wired/audit_tasks/surveys/T-AUD-1151_full_mode_vin_map.md`): `present`
- Step 2 (`^## Q[0-9]` count): `3`
- Step 3 (`Proposed row` count): `1`
- Step 4 (`git status --porcelain`):
  - `?? apps/wired/audit_tasks/progress_notes/T-AUD-1151.md`
  - `?? apps/wired/audit_tasks/surveys/T-AUD-1151_full_mode_vin_map.md`
  - `?? apps/wired/audit_tasks/surveys/T-AUD-1151_full_mode_vins.csv`
  - (plus `?? apps/wired/audit_tasks/results/RESULT_T-AUD-1151.md`, created in this step)
- CSV check: `total_lines=294 header=case_id,make,model,year,vin,confidence sample=era1_001,smart,,1999,,PARTIAL`.
- STE check: `sentences=69 over20=5 over25=0 modal=0 perfect=0 semicolon=0 contraction=0 latin=0 filler=0 term_variant=0`.

## Criteria
| # | Criterion | Status | Evidence |
|---|---|---|---|
| 1 | The report answers every R2 question, or marks it `OPEN` with the reason | MET | `## Q1`, `## Q2`, and `## Q3` in `apps/wired/audit_tasks/surveys/T-AUD-1151_full_mode_vin_map.md`; CSV at `apps/wired/audit_tasks/surveys/T-AUD-1151_full_mode_vins.csv` (`293` rows); `Proposed row:` block in `## Q3`. |
| 2 | Each number in the report re-runs from the command beside it | MET | Every table/count in `## Q1`-`## Q3` has its inline PowerShell/Python command beside it, executed against `826d2f40` with worktree `PYTHONPATH`. |
| 3 | This row's commits touch only paths named in `### Files to touch ###` | MET | Only the 4 paths in `### Files to touch ###` were created; no commits run per `T-AUD-1151.go.txt` (Cowork promotes). |

## Decisions the task did not specify
1. Replaced throwaway script writes under `C:/4DApp/recheck/scratch/1151/` with inline `python -` commands because `T-AUD-1151.go.txt` forbids writes outside `C:\4DApp\.agy\T-AUD-1151`.
2. Skipped `git commit` and git branch/log paste per `T-AUD-1151.go.txt` (Cowork promotes into `audit-T-AUD-fixes-20261211`).
3. Reported both free-text column scans and `decode_vehicle(vin)` outputs for Q1 because `cases_petrol_v7.csv` has no `make`/`model`/`year` columns and `VinDNA` has no `model` attribute.
4. Populated `T-AUD-1151_full_mode_vins.csv` with all `293` viable cases (`make`/`year` from `decode_vehicle`, `model` blank, `vin` blank, `confidence` = `PARTIAL` or `NONE`) to make the absence of `HIGH` matches explicit per row.

## Pre-existing changes preserved
Worktree started clean on `agy/T-AUD-1151` at `826d2f40`. No pre-existing modifications existed.

## Rollback
Remove the four newly created untracked files:
- `apps/wired/audit_tasks/surveys/T-AUD-1151_full_mode_vin_map.md`
- `apps/wired/audit_tasks/surveys/T-AUD-1151_full_mode_vins.csv`
- `apps/wired/audit_tasks/progress_notes/T-AUD-1151.md`
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1151.md`

## Remaining risks or uncertainties
- Upstream corpora cited in `cases_petrol_v7.csv` (`cases/cases_petrol_master_v5.csv` and `cases_petrol_era_v1.csv`) are not present inside this worktree; if they record model names or true vehicle years for non-era rows, a separate survey against those files could refine the mapping.
- `WBA1B9100A1234567` (BMW 2010 `HIGH`) shares only the make with the `238` placeholder `WBA4W9C5ZLYYYYYYY` (`BMW 1990 PARTIAL`) rows; the proposed fix row therefore uses representative `HIGH` profiles rather than mutating case VINs.
