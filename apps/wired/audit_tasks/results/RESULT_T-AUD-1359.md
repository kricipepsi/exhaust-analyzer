# Result

## Status
completed

## Summary
Deleted OBDLab G1 slice 8 dead gates (VSS / `Physics_Gate_1`, PG4 / `Physics_Gate_4`, G8 / `SEMANTIC_ERROR` / `gates_passed` / 2 unread `sanitized` keys, and DFCO / `DFCO_ACTIVE` / `dfco_active`) along with the R1c docstring fix in `sensor_signal_translator.py`, updated tests and text-edited `logset.json` (R2), and resynced the `rest-code` register, `crosscheck_obdlab.csv`, `obdlab_docs_claims.csv` (`same_as` cleared on `OD0605`/`OD0606`), `RULINGS.csv` (dropped `RK0031`/`RK0032`/`RK0035`/`RK0036`, re-anchored `RK0035`→`OW0033` and `RK0036`→`OW0034`), `FACTS.csv`, and `FACT_MEMBERS.csv` (R3). No commits were made per lane rules (Cowork commits and promotes from worktree `agy/T-AUD-1359`; git branch/log paste skipped per lane rule).

## Files changed
- `labs/obdlab/obdlab/core/analytics_preconditions.py` (`+1/-11`) — removed `semantic_gates_passed`, Gate 7 (`dfco_active` / `DFCO_ACTIVE`), Gate 8 (`SEMANTIC_ERROR`), and updated docstring.
- `labs/obdlab/obdlab/core/semantic_consistency_checker.py` (`+0/-58`) — removed `_TRIM_MIN`, `_TRIM_MAX`, `_CUTOFF_VSS`, `_CUTOFF_RPM_STALLED`, `gates_passed`, `_physics_gate_1`, `_physics_gate_4`.
- `labs/obdlab/obdlab/core/sensor_signal_translator.py` (`+4/-13`) — removed `gates_passed`, `sanitized["rpm_state_bucket"]` (2 lines), `sanitized["engine_warmed"]`, `semantic_gates_passed=(len(gates_passed) == 3)`; applied R1c docstring edits (lines 69, 76-77, 89).
- `labs/obdlab/obdlab/schemas/vocabulary.py` (`+0/-2`) — removed `DFCO_ACTIVE` and `SEMANTIC_ERROR` from `TrimAnalyticsGate`.
- `labs/obdlab/tests/pid_logset/logset.json` (`+1/-40`) — text-only edit: deleted `pid_case_36_rej_physics_gate_1_violation`, re-pinned `pid_case_30_gate_dfco_active` expected `trim_analytics_gate` to `VALID`.
- `labs/obdlab/tests/pid_logset/test_pid_logset_wiring_gate.py` (`+0/-2`) — dropped `DFCO_ACTIVE` and `Physics_Gate_1` assertions.
- `labs/obdlab/tests/unit/test_analytics_preconditions.py` (`+4/-40`) — deleted 4 tests, removed `semantic_gates_passed` kwargs from 2 tests.
- `labs/obdlab/tests/unit/test_semantic_consistency_checker.py` (`+2/-77`) — deleted 7 tests, removed `gates_passed` assertions from 4 tests.
- `labs/obdlab/tests/unit/test_t_aud_891_trim_suspect.py` (`+0/-5`) — removed `gates_passed` assertion.
- `labs/obdlab/tests/unit/test_vocabulary.py` (`+1/-1`) — dropped `DFCO_ACTIVE` and `SEMANTIC_ERROR` from `DRIFT_CASES`.
- `apps/wired/audit_tasks/codeaudit/candidates_rest.csv` — resynced via `resync_register.py` (`moved 9, changed 0, gone 5`: dropped `K0037`, `K0038`, `K0041`, `K0042`, `K0046`).
- `apps/wired/audit_tasks/codeaudit/claims_rest.csv` — dropped `RK0031`, `RK0032`, `RK0035`, `RK0036`, `RK0040`; re-keyed 5 claims.
- `apps/wired/audit_tasks/codeaudit/crosscheck_obdlab.csv` — 2 lines re-keyed; dropped 4 rows (`RK0031`, `RK0032`, `RK0035`, `RK0036`).
- `apps/wired/audit_tasks/labaudit/obdlab_docs_claims.csv` (`+2/-2`) — cleared `same_as` on `OD0605` (`RK0031`) and `OD0606` (`RK0032`).
- `labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv` (`+2/-4`) — dropped `RK0031`, `RK0032`, `RK0035`, `RK0036`; re-anchored `RK0035`→`OW0033` and `RK0036`→`OW0034` to keep `F0788`/`F0789` ruled.
- `labs/gaslab/audit_tasks/wikiaudit/FACTS.csv` and `FACT_MEMBERS.csv` — rebuilt with `facts.py build`.
- `apps/wired/audit_tasks/progress_notes/T-AUD-1359.md` (created).
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1359.md` (created).

Deleted tests (12 total):
- `unit/test_analytics_preconditions.py`: `test_gate7_not_dfco_pass`, `test_gate7_dfco_fails`, `test_gate8_semantic_pass`, `test_gate8_semantic_fails`
- `unit/test_semantic_consistency_checker.py`: `test_gate1_pass_normal_idle`, `test_gate1_fail_vehicle_moving_engine_stalled`, `test_gate1_pass_missing_vss`, `test_gate4_pass_normal_trims`, `test_gate4_fail_shrtft1_below_min`, `test_gate4_fail_longft1_above_max`, `test_first_failing_gate_stops_processing`
- `pid_logset/logset.json`: `pid_case_36_rej_physics_gate_1_violation`

Re-pinned tests:
- `unit/test_analytics_preconditions.py`: `test_all_gates_pass_returns_valid`, `test_first_failing_gate_wins`
- `unit/test_semantic_consistency_checker.py`: `test_gate2_pass_warm_closed_loop`, `test_gate2_pass_cold_open_loop`, `test_all_gates_pass_healthy_engine`, `test_thermal_gate_before_physics_gates`
- `unit/test_t_aud_891_trim_suspect.py`: `test_warm_ol_fault_has_no_trim_analytics_suspect_key`
- `unit/test_vocabulary.py`: `DRIFT_CASES` (`TrimAnalyticsGate`)
- `pid_logset/logset.json`: `pid_case_30_gate_dfco_active` (`trim_analytics_gate`: `"VALID"`)
- `pid_logset/test_pid_logset_wiring_gate.py`: `test_coverage_matrix_and_aggregate_rate`

## Commands executed
All Python/pytest commands ran with `PYTHONDONTWRITEBYTECODE=1`, `PY=C:\4DApp\.venv\Scripts\python.exe`, and `PYTHONPATH` set to the 7 worktree lab folders + `apps/wired`.
- Baseline verification suite (all 5 Verification steps + `check_code_claims.py --group rest`)
- `py_compile`, `ruff check`, `ruff check --select S`, `pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on edited Python files
- Validator guard check: `SensorSignalTranslator().translate({'engine_rpm':800,'coolant_temp_c':90,'shrtft1':150,'longft1':0,'fuel_system_status':'CL'})`
- `resync_register.py --register rest-code --base c6e9f677 --apply --drop-gone`
- `facts.py build` (twice: once to identify `OPEN` facts `F0788`/`F0789`, once after re-anchoring `OW0033`/`OW0034`)
- Final `### Verification ###` suite + `check_code_claims.py --group rest` + `git diff --stat`

## Validation evidence
- `obdlab`: `492 passed in 1.39s` (baseline: `504 passed in 1.45s`, delta `-12`)
- `wired`: `401 passed in 68.20s (0:01:08)` (baseline: `401 passed in 70.09s (0:01:10)`)
- `ui`: `214 passed in 32.15s` (baseline: `214 passed in 30.13s`)
- `v7`: `Accuracy Cases: 125/270 passed (46.30%)` (baseline: `Accuracy Cases: 125/270 passed (46.30%)`)
- `register sweep`: `49 passed in 12.44s` (baseline: `49 passed in 13.04s`)
- `check_code_claims.py --group rest`: `CLAIMS OK group=rest candidates 347 covered claims 382` (baseline: `352`/`387`, delta `-5`)
- `facts.py build`: `OK facts: 2138 facts, 3796 claims; domain code claims 849 each in one fact; status CONFIRMED 582, DESIGN_PARAMETER 776, PARTLY 780` (`OPEN 0`)
- Guard: `shrtft1=150` raises `PIDValidationError: shrtft1=150 outside bounds [-100.0, 99.22] %`
- Static checks: `py_compile=0`, `ruff=0`, `ruff_S=0`, `pyright=0`
- `git status --porcelain`: 17 modified tracked files + `progress_notes/T-AUD-1359.md` (and this `RESULT_T-AUD-1359.md`), all within `### Files to touch ###`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | `obdlab`: `492 passed in 1.39s` (base `504`, delta `-12`); 12 deleted tests named above; no `failed`. |
| 2 | MET | `wired`: `401 passed` (base `401`); `ui`: `214 passed` (base `214`); no `failed`. |
| 3 | MET | `v7`: `Accuracy Cases: 125/270 passed (46.30%)` (base `125/270`). Per-record diff not separately exported (worktree ran full `v7/run_suite.py` via `PYTHONPATH`). |
| 4 | MET | `test_t_aud_654_register_sweep.py`: `49 passed in 12.44s`; `check_code_claims.py --group rest`: `CLAIMS OK group=rest candidates 347 covered claims 382`. |
| 5 | NOT RUN (lane override) | Lane rules forbid `git commit`; all 17 modified and 2 created files are strictly inside `### Files to touch ###` for Cowork to commit. |

## Decisions the task did not specify
1. Left COMLab's JSON-boundary mirror enum (`labs/comlab/comlab/schemas/vocabulary.py` lines 378-379) and `labs/comlab/registry/tests/test_integration_shim.py` untouched per rule 5 (lab isolation).
2. Left `labs/obdlab/tests/unit/test_t_aud_689_gate_contract.py:22` (`"dfco_active": False` in test helper) and `labs/obdlab/map/map.json` untouched because neither is in `G1_SPLIT.md` row 8 / `rows.py 8` or `### Files to touch ###`.
3. Re-anchored `RK0035`→`OW0033` and `RK0036`→`OW0034` in `RULINGS.csv` following the `T-AUD-1364` / `307c2413` pattern because dropping `RK0035`/`RK0036` left facts `F0788`/`F0789` `OPEN`.
4. Left historical notes in `obdlab_docs_claims.csv` (`OD0611`, `OD0612`, `OD0616`, `OD0617`) referencing `RK0031`/`RK0032` intact; only cleared `same_as` on `OD0605`/`OD0606`.

## Pre-existing changes preserved
None; starting `git status --porcelain` was empty.

## Rollback
In this worktree before promotion: `git restore` the modified tracked files and remove the two created markdown files (`apps/wired/audit_tasks/progress_notes/T-AUD-1359.md` and `apps/wired/audit_tasks/results/RESULT_T-AUD-1359.md`).

## Remaining risks or uncertainties
- `labs/obdlab/wiki/OBDLab_KG_Wiki.md` and `labs/obdlab/docs/` still mention deleted gates/values per R4 (deferred to T-AUD-1360).
- `labs/obdlab/map/map.json` still lists `_physics_gate_1` and `_physics_gate_4` (not in `### Files to touch ###`).
- Criterion 3 per-record 586-record export diff was not separately run; `v7/run_suite.py` matched baseline `125/270 passed (46.30%)`.
- `logset.json` now has 41 non-rejection cases (2 default-shape = 4.88%), keeping the `< 5%` gate green with 1-case margin as planned.
