# Result

## Status
completed

## Summary
Completed the survey for T-AUD-1135 (`apps/wired/audit_tasks/surveys/T-AUD-1135_lc002_c5_states.md`) answering R2 questions Q1–Q4 with `path:line` citations, reproducing commands, corpus counts across `apps/wired/v7/data/cases_petrol_v7.csv` (314 rows), and one `Proposed row:` block for splitting the C5 lean root-cause boost and adding a `tft_load` deadband. No source, rule, test, or ledger files were edited.

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| survey | 2026-12-26T01:22:39Z | 2026-12-26T01:25:22Z | 2.7 | ABSENT |

Note: per lane rule, git branch/log paste is skipped and no commits were made (worktree branch `agy/T-AUD-1135`, base `826d2f40`).

## Files changed
- `apps/wired/audit_tasks/surveys/T-AUD-1135_lc002_c5_states.md` (created)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1135.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1135.md` (created)

## Commands executed
- Baseline, UTC clock, preconditions, and `git diff c5930e09..HEAD` checks in PowerShell 5.1.
- `C:/4DApp/.venv/Scripts/python.exe -c "import registry; print(registry.__file__)"` confirming import resolved inside `C:\4DApp\.agy\T-AUD-1135\labs\comlab\registry\__init__.py`.
- Inline Python probes (`PYTHONDONTWRITEBYTECODE=1`) exercising `ui_payload.build_diagnose_payload` -> `wired.composition.diagnose` with `_build_observation` spy to capture C5 state, chemistry state, raw/boost/cap rule scores, and final verdict for P1 (`A11 rail pressure`, `A11 load trim +0.8`), `VACUUM_LEAK_TRIM_PATTERN`, and boundary values (`+0.01`, `0.0`, `-0.01`, `calc_load=80`, `rail 75%`, `lambda 1.05`).
- Inline Python corpus counts over `apps/wired/v7/data/cases_petrol_v7.csv` (314 rows, 110 columns) and `diagnose()` runs on the 7 `VACUUM_LEAK_TRIM_PATTERN` corpus cases via `load_corpus.load_corpus()`.
- Verification checks 1–3 on `apps/wired/audit_tasks/surveys/T-AUD-1135_lc002_c5_states.md` (and steps 1–4 executed as the closing check).

## Validation evidence
- P1 reproduced on `826d2f40` (zero diff from `c5930e09` on `integration_shim.py`, `lean_condition.json`, `vacuum_leak.json`, and `composition.py`):
  - `A11 rail pressure` -> `c5=FUEL_DELIVERY_SHORTFALL`, `chem=NORMAL_OPERATION`, verdict `LC-002 1.00`.
  - `A11 load trim +0.8` -> `c5=MAF_UNDERREAD`, `chem=NORMAL_OPERATION`, verdict `LC-002 1.00`.
- `VACUUM_LEAK_TRIM_PATTERN` on healthy gas and lean gas (with and without `map_kpa=55`) -> `LC-002 1.00`.
- Corpus counts (314 rows): `None` 278, `SENSOR_HEALTH_UNPROVEN_ABSTAIN` 29, `VACUUM_LEAK_TRIM_PATTERN` 7 (`PDF-HI-007`, `TC-048`, `YAML-CSV95` -> `EL-001 1.00` via `C4=LEAK`; `CASE-022`, `EXP-N011`, `case_003`, `case_016` -> `LC-002 1.00`), `FUEL_DELIVERY_SHORTFALL` 0 (`fuel_rail_pressure_desired_load_kpa` absent from CSV), `MAF_UNDERREAD` 0 (all 10 rows with `calc_load_wot_pct` sit in `86.4`–`94.2 %`).
- Verification steps 1–3 output: `present`, `4`, `1`. Step 4 (`git status --porcelain`) runs as the final command after writing this file.

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | `apps/wired/audit_tasks/surveys/T-AUD-1135_lc002_c5_states.md` answers R2 questions Q1–Q4 (with `NO LOCAL SOURCE` noted for `tft_load > 0.0` and `calc_load < 80.0`). |
| 2 | MET | Every count in the report carries its inline PowerShell/Python command beside it, and all numbers were produced directly by those commands. |
| 3 | MET | Only the three paths in `### Files to touch ###` were created inside `C:\4DApp\.agy\T-AUD-1135`; no commits were made (lane rule). |

## Decisions the task did not specify
- Ran all probes as inline Python (`python -c` / here-string piped to `python -`) with `PYTHONDONTWRITEBYTECODE=1` rather than writing scripts to `C:/4DApp/recheck/scratch/1135/`, because the lane rule forbids writing outside `C:\4DApp\.agy\T-AUD-1135`.
- Proposed `LC-007` in `lean_condition.json` (rather than adding a new `fuel_delivery` `FaultFamily`) as the smallest rule change for running-engine `FUEL_DELIVERY_SHORTFALL`, noting a new family as an alternative if Cowork opens one.
- Suggested `>= 10.0 %` only as an example deadband for `tft_load` in the proposed fix row (flagged as pending owner ruling), because no local source defines a `tft_load` threshold.
- Ran verification checks in PowerShell 5.1 per the lane stall guard rather than Git Bash.

## Pre-existing changes preserved
None (`git status --porcelain` was empty at start).

## Rollback
Delete the three created files (`apps/wired/audit_tasks/surveys/T-AUD-1135_lc002_c5_states.md`, `apps/wired/audit_tasks/progress_notes/T-AUD-1135.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-1135.md`).

## Remaining risks or uncertainties
- `fuel_rail_pressure_desired_load_kpa` is absent from `apps/wired/v7/data/cases_petrol_v7.csv`, so `FUEL_DELIVERY_SHORTFALL` cannot be regression-tested against corpus rows until a data row adds it or synthetic fixtures cover it.
- Splitting `VACUUM_LEAK_TRIM_PATTERN` to `VL-001` will change `EXP-N011` and `case_003` (both listed in `LC-002.passes_cases`) and `CASE-022` from `LC-002` to `VL-001`; Cowork must rule on those corpus expectations in the fix row.
- Existing tests `test_t_aud_588_lean_boost_rich_side.py:83-84` and `test_t_aud_736_c_branch_bodies.py:68-82` pin the current shared C5 boost and must be updated in the fix row.
