# Result

## Status
completed

## Summary
Updated `_sensor_dynamics_state` in `labs/comlab/registry/integration_shim.py` to derive `maf_delta_idle` and `maf_delta_2500` from `(maf_gps_<speed> - calc_airflow_gps_<speed>) / calc_airflow_gps_<speed> * 100.0` whenever `maf_actual_calc_delta_pct_<speed>` is `None` and both raw and positive calculated airflows are present, keeping the `-15.0` comparison and `O2_LAZY_OR_BIASED` branch unchanged. Added four unit tests in `labs/comlab/registry/tests/test_integration_shim.py` covering R3(a)-(d).

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | `2026-12-14T13:39:06Z` | `2026-12-14T13:41:38Z` | `2.5` | `ABSENT` |

## Files changed
- `labs/comlab/registry/integration_shim.py` (MODIFY: `_sensor_dynamics_state` derives `maf_delta_idle` and `maf_delta_2500` from raw/calculated airflow when percentage is `None` and `calc_airflow_gps_<speed> > 0`)
- `labs/comlab/registry/tests/test_integration_shim.py` (MODIFY: added 4 NEW tests: `test_sensor_dynamics_derives_maf_underread_from_raw_airflow`, `test_sensor_dynamics_equal_raw_and_calc_airflow_abstains`, `test_sensor_dynamics_zero_calc_airflow_does_not_divide_or_underread`, `test_sensor_dynamics_given_delta_pct_wins_over_raw_airflow`)
- `apps/wired/audit_tasks/progress_notes/T-AUD-802.md` (CREATE)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-802.md` (CREATE)

## Commands executed
1. First action & preconditions: `git status --porcelain`, `git branch --show-current` (`agy/T-AUD-802`), `git rev-parse --short HEAD` (`9fc1754c`), precondition file checks (`checked`).
2. Baseline Verification steps 1-2:
   - `C:/4DApp/.venv/Scripts/python.exe -X utf8 -I -B audit/logic_20261213/probes/T-AUD-672/D11.py`
   - `cd labs/comlab && PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q`
   - `git status --porcelain labs/comlab/registry/docs/`
3. Red gate: `cd labs/comlab && PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q registry/tests/test_integration_shim.py -k test_sensor_dynamics_`
4. Static checks: `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`, `git diff 9fc1754c --stat`.
5. After-edit Verification steps 1-3 (D11 probe, full COMLab pytest + docs status, `git status --porcelain`).

## Validation evidence
- **Baseline (before edits):**
  - Step 1: `REPRO D11 raw_maf_calc_only=NF-001(no_fault) vs with_delta_pct=SF-001(sensor_fault)`
  - Step 2: `1146 passed, 5 skipped in 8.72s`; `git status --porcelain labs/comlab/registry/docs/` empty
  - Red gate (new tests before R1): `FAILED registry/tests/test_integration_shim.py::test_sensor_dynamics_derives_maf_underread_from_raw_airflow` (`1 failed, 3 passed, 47 deselected in 0.47s`)
- **After edits:**
  - Step 1: `NOREPRO D11`
  - Step 2: `1150 passed, 5 skipped in 9.38s`; `git status --porcelain labs/comlab/registry/docs/` empty
  - `git diff 9fc1754c --stat`: only `labs/comlab/registry/integration_shim.py` and `labs/comlab/registry/tests/test_integration_shim.py` (83 insertions, 4 deletions).
  - Static checks: `py_compile` exit 0; `ruff check` `All checks passed!`; `ruff check --select S` `All checks passed!` on `integration_shim.py`; `pyright` 0 errors on changed lines and `test_integration_shim.py` (1 pre-existing error on untouched `integration_shim.py:1146`, previously line 1128).

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Step 1: `NOREPRO D11` (was `REPRO D11 raw_maf_calc_only=NF-001(no_fault) vs with_delta_pct=SF-001(sensor_fault)`); Step 2: `1150 passed, 5 skipped in 9.38s` and empty `labs/comlab/registry/docs/` status (was `1146 passed, 5 skipped`). |
| 2 | MET | `git diff 9fc1754c --stat` lists only `labs/comlab/registry/integration_shim.py` and `labs/comlab/registry/tests/test_integration_shim.py`; `git status --porcelain` shows only the 4 files in `### Files to touch ###`. |

## Decisions the task did not specify
- In `test_sensor_dynamics_given_delta_pct_wins_over_raw_airflow` (R3(d)), verified explicit `0.0` winning over raw `-50 %` independently for both `maf_actual_calc_delta_pct_idle` and `maf_actual_calc_delta_pct_2500` within the single test function so both speed branches are guarded against falsy-zero regressions while keeping the new test count at 4 (`1150 passed`).

## Pre-existing changes preserved
none (clean worktree at `9fc1754c`).

## Rollback
No commits were made in this worktree (per lane rule; Cowork commits on promotion). Restore edited tracked files with `git restore labs/comlab/registry/integration_shim.py labs/comlab/registry/tests/test_integration_shim.py` and remove the untracked note and result files if needed.

## Remaining risks or uncertainties
none
