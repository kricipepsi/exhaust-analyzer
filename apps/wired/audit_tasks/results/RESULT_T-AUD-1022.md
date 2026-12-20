# Result

## Status
completed

## Summary
Implemented T-AUD-1022 per the approved plan (`recheck/codex/T-AUD-1022_plan_review.md`, `VERDICT: PROCEED`): in `LabPipelineAggregator.run_fatal_gates_and_routing()`, Stage A `ERR-ABORT-002` now skips sessions whose `obd_live_data.coolant_temp_c` is at or below the SAE J1979 PID 0105 open-circuit floor (`_ECT_OPEN_CIRCUIT_FLOOR_C = -40.0`), while continuing to abort plausible cold readings (e.g. `20.0 °C`) and absent ECT (`None`) with the unchanged `ERR-ABORT-002` message. OBDLab's `engine_warmed` and analytics freeze remain untouched.

All Verification Steps 1–4 pass with exact expected counts (`2 passed`, `1 passed`, `1332 passed, 5 skipped`, `326 passed`). Per the agy worktree lane rule (`T-AUD-1022.go.txt`), no git commits were created and the git branch/log paste is skipped for Cowork promotion.

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| plan | `2026-12-18T22:10:34Z` | `2026-12-18T22:13:20Z` | `2.8` | `ABSENT` |
| implement | `2026-12-18T22:17:54Z` | `2026-12-18T22:20:33Z` | `2.6` | `ABSENT` |

## Files changed
- `labs/comlab/comlab/core/lab_pipeline_aggregator.py` (modified, `+4/-1` lines): added `_ECT_OPEN_CIRCUIT_FLOOR_C = -40.0  # J1979 PID 0105 floor (OBD_VOCABULARY.md)` and guarded `ERR-ABORT-002` with `not is_ect_floor`.
- `labs/comlab/tests/unit/test_t_aud_1022_ect_floor_not_cold.py` (created): unit tests for decisive `-40.0 °C` skip and `20.0 °C` `ERR-ABORT-002` guard.
- `apps/wired/tests/test_t_aud_1022_era2_012_not_aborted.py` (created): v7 `era2_012` integration test verifying default `diagnose()` is not `FATAL_INCOMPLETE` and yields `fault_family == "sensor_fault"`.
- `apps/wired/audit_tasks/progress_notes/T-AUD-1022.md` (updated): added red-gate output, `VERIFICATION GATE`, `CODE REVIEW`, and `implement` row in `## Time`.
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1022.md` (created): this result record.

## Commands executed
All Python/pytest commands ran from `C:\4DApp\.agy\T-AUD-1022` with `PYTHONPATH="$PWD\labs\comlab;$PWD\apps\wired"`, `PYTHONDONTWRITEBYTECODE=1`, and `C:/4DApp/.venv/Scripts/python.exe`.

1. Environment & worktree verification:
   - `python -c "import comlab,wired;print(comlab.__file__,wired.__file__)"` → both resolved inside `C:\4DApp\.agy\T-AUD-1022`.
   - `git status --porcelain`, `git branch --show-current` (`agy/T-AUD-1022`), `git rev-parse --short HEAD` (`4e032ef6`).
2. Red gate on `BASE` (before editing `lab_pipeline_aggregator.py`):
   - `labs/comlab`: `pytest -p no:cacheprovider -q --tb=short tests/unit/test_t_aud_1022_ect_floor_not_cold.py` → exit 1 (`1 failed, 1 passed in 0.55s`).
   - `apps/wired`: `pytest -p no:cacheprovider -q --tb=short tests/test_t_aud_1022_era2_012_not_aborted.py` → exit 1 (`1 failed in 0.94s`).
3. Static checks (after editing `lab_pipeline_aggregator.py` and sorting imports in `test_t_aud_1022_era2_012_not_aborted.py`):
   - `C:/4DApp/.venv/Scripts/python.exe -m py_compile` on all 3 `.py` files → exit 0.
   - `py -m ruff check` on all 3 `.py` files → `All checks passed!` (exit 0).
   - `py -m ruff check --select S labs/comlab/comlab/core/lab_pipeline_aggregator.py` → `All checks passed!` (exit 0).
   - `py -m ruff check --select S --ignore S101` on the 2 new test files → `All checks passed!` (exit 0; without `--ignore S101`, only 5× pytest `S101` assert warnings).
   - `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on all 3 `.py` files → 0 errors on both test files and all changed lines; 1 pre-existing error on untouched `lab_pipeline_aggregator.py:343:47` (`ERR-ABORT-001`, `reportOptionalMemberAccess`).
4. Verification Steps 1–4:
   - Step 1 (`labs/comlab` `pytest -p no:cacheprovider -q tests/unit/test_t_aud_1022_ect_floor_not_cold.py`): `2 passed in 0.47s` (exit 0).
   - Step 2 (`apps/wired` `pytest -p no:cacheprovider -q tests/test_t_aud_1022_era2_012_not_aborted.py`): `1 passed in 0.87s` (exit 0).
   - Step 3 (`labs/comlab` `pytest -p no:cacheprovider -q`): `1332 passed, 5 skipped in 12.83s` (exit 0; `labs/comlab/registry/docs/case_library.html` was not dirtied).
   - Step 4 (`apps/wired` `pytest -p no:cacheprovider -q`): `326 passed in 42.94s` (exit 0).
5. Verification Step 5 (`git status --porcelain`): run as final check to verify only the 5 authorized paths are modified/untracked.

## Validation evidence
- **Red gate / mutant check on `BASE` (`4e032ef6`):**
  - `test_ect_floor_does_not_abort_as_cold_engine`: `FAILED` (`AssertionError: assert 'FATAL_INCOMPLETE' != 'FATAL_INCOMPLETE'`; baseline probe confirmed `ERR-ABORT-002`).
  - `test_plausible_cold_ect_still_aborts_err_abort_002`: `PASSED`.
  - `test_era2_012_ect_floor_not_aborted_and_routes_sensor_fault`: `FAILED` (`AssertionError: assert 'FATAL_INCOMPLETE' != 'FATAL_INCOMPLETE'`; baseline probe confirmed `ERR-ABORT-002`).
- **Post-fix Verification:**
  - Step 1: `2 passed in 0.47s` (absence of previous `FATAL_INCOMPLETE` failure on `-40.0 °C`, plus guard `20.0 °C` still aborts `ERR-ABORT-002`).
  - Step 2: `1 passed in 0.87s` (`era2_012` no longer `FATAL_INCOMPLETE`, routes to `fault_family == "sensor_fault"`).
  - Step 3: `1332 passed, 5 skipped in 12.83s` (base `1330 passed, 5 skipped` + 2 new unit tests; 0 failed, 0 errors; no R3 existing-test regressions).
  - Step 4: `326 passed in 42.94s` (base `325 passed` + 1 new wired test; 0 failed, 0 errors; no R3 existing-test regressions).

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Verification Steps 1–4 printed exact after-states (`2 passed`, `1 passed`, `1332 passed, 5 skipped`, `326 passed`); Step 5 (`git status --porcelain`) lists only the 5 authorized files (no local commits per agy worktree lane rule). |
| 2 | MET | On `BASE` (`4e032ef6`), `test_ect_floor_does_not_abort_as_cold_engine` and `test_era2_012_ect_floor_not_aborted_and_routes_sensor_fault` failed with `FATAL_INCOMPLETE` (`ERR-ABORT-002`), while `test_plausible_cold_ect_still_aborts_err_abort_002` passed; failure lines recorded in `progress_notes/T-AUD-1022.md`. |
| 3 | MET | All 5 modified/created paths are exact members of `### Files to touch ###` (`git status --porcelain`; Cowork commits on promotion per lane rule). |

## Decisions the task did not specify
1. **Gate placement (COMLab vs OBDLab):** Placed the exemption in COMLab `LabPipelineAggregator.run_fatal_gates_and_routing()` so OBDLab's `engine_warmed` and `COLD_OPEN_LOOP_INVALID` analytics freeze remain intact (also aligned with Out of scope).
2. **Absent ECT (`coolant_temp_c is None`):** Guarded with `ect is not None and ect <= _ECT_OPEN_CIRCUIT_FLOOR_C` so `None` still raises `ERR-ABORT-002` (fail-closed, preserving existing `test_fatal_gate_engine_not_warmed`).
3. **Constant naming and provenance comment:** Named `_ECT_OPEN_CIRCUIT_FLOOR_C = -40.0  # J1979 PID 0105 floor (OBD_VOCABULARY.md)` beside `_ENGINE_WARMED_REMEDIATION_TEMP_C` and compared with `<=`.
4. **Test payload & corpus loading:** Used a local `_minimal_valid_payload()` helper in the COMLab unit test (avoiding cross-test imports) and direct `csv.DictReader` lookup of `era2_012` from `v7.load_corpus.DEFAULT_CSV_PATH` passed to `v7.load_corpus.row_to_raw_inputs` in the wired test.
5. **Agy worktree lane rules:** Skipped `git commit` and git branch/log paste in RESULT per `T-AUD-1022.go.txt` (Cowork promotes into `audit-T-AUD-fixes-20261211`).

## Pre-existing changes preserved
Worktree started clean at `BASE` `4e032ef6` with only the prior plan-phase `apps/wired/audit_tasks/progress_notes/T-AUD-1022.md` present; preserved and extended in place.

## Rollback
To undo all changes in this worktree prior to Cowork promotion:
- `git restore -- labs/comlab/comlab/core/lab_pipeline_aggregator.py`
- Remove the 4 newly created files (`labs/comlab/tests/unit/test_t_aud_1022_ect_floor_not_cold.py`, `apps/wired/tests/test_t_aud_1022_era2_012_not_aborted.py`, `apps/wired/audit_tasks/progress_notes/T-AUD-1022.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-1022.md`).

## Remaining risks or uncertainties
- **True `-40.0 °C` ambient cold soak:** Indistinguishable from an open ECT circuit on PID `0105` alone; mitigated because OBDLab still reports `engine_warmed=False` and freezes trim/VE/O2 analytics.
- **Stuck-cold ECT sensors above `-40.0 °C` (`SF-006`, ECT ≤ 60 °C):** Still abort with `ERR-ABORT-002`; explicitly out of scope for T-AUD-1022 (tracked under T-AUD-1018 and later rows).
- **Pre-existing pyright error in `lab_pipeline_aggregator.py:343:47`:** `request.gas_lab_output.sample_validity` (`reportOptionalMemberAccess`) in the untouched `ERR-ABORT-001` block was left unchanged as out of scope.
