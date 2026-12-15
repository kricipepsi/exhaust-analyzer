# Result

## Status
completed

## Summary
Implemented the load gate on OBDLab's RPM-only fallback pass in `labs/obdlab/obdlab/core/state_bucketing.py` (T-AUD-691 / F-C3-6): when `calculated_engine_load_pct` is present (`is not None`) and outside the matched rule's load band, `compute_bucket` logs `bucket_load_out_of_band` and returns `RpmStateBucket.OFF_TEST_POINT` for every rule instead of the RPM-only match; when load is absent, the RPM-only pass stays unchanged. Updated docstring item 5 accordingly, added unit tests in `labs/obdlab/tests/unit/test_t_aud_691_idle_load.py`, and updated the two existing in-lab tests/fixtures that pinned the old out-of-band behaviour (`test_state_bucketing.py` and `logset.json`).

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-13T21:35:04Z | 2026-12-13T21:38:10Z | 3.1 | ABSENT |

## Files changed
- `labs/obdlab/obdlab/core/state_bucketing.py` (MODIFIED — R1 load gate + R2 docstring item 5)
- `labs/obdlab/tests/unit/test_t_aud_691_idle_load.py` (CREATED — 6 unit tests covering P1/P2 high-load idle, absent load omitted/`None`, and other rules with present out-of-band load including `0.0`)
- `labs/obdlab/tests/unit/test_state_bucketing.py` (MODIFIED in place per R3 & lane rule 18 — `test_out_of_band_load_keeps_rpm_test_point`: expected bucket updated from `STABILIZED_IDLE` / `REGULATORY_HIGH_IDLE` to `OFF_TEST_POINT`; `bucket_load_out_of_band` log assertion preserved)
- `labs/obdlab/tests/pid_logset/logset.json` (MODIFIED in place per R3 & lane rule 18 — `pid_case_17_ve_idle_collapse`: `raw_pids.calculated_engine_load_pct` updated from `35.0` to `25.0` so the warm stabilized idle VE collapse fixture is in-band `< 30%`; all expected signature assertions preserved)
- `apps/wired/audit_tasks/progress_notes/T-AUD-691.md` (CREATED)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-691.md` (CREATED)

## Commands executed
- Baseline First action & Preconditions (`git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD`, `Select-String '# RPM-only pass'`)
- Baseline probe `audit/recheck_20261213/probes_C3/F-C3-6.py`
- Red-gate unit test run: `pytest -p no:cacheprovider -q tests/unit/test_t_aud_691_idle_load.py --tb=short` (on base: `4 failed, 2 passed`)
- Inner loop: `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`
- Verification steps 1–4 (`F-C3-6.py` with worktree `PYTHONPATH=labs/obdlab`, `labs/obdlab` pytest, `apps/wired` pytest with worktree `PYTHONPATH=labs/obdlab`, `git diff HEAD --stat` & `git status --porcelain`)

## Validation evidence
- **Step 1 (`F-C3-6.py` against worktree via `PYTHONPATH=labs/obdlab`):**
  - Before (base): `F-C3-6: report probe FAILED (defect reproduces): ... rpm=800 load=80.0% -> bucket=STABILIZED_IDLE ve=43.5 ve_validity=FAULT_VE_IDLE_COLLAPSE`
  - After: `F-C3-6: report probe PASSED (defect not reproduced)` and `rpm=800 load=80.0% -> bucket=OFF_TEST_POINT ve=43.5 ve_validity=VALID`
  - Note: in this git worktree, `C:/4DApp/.venv` editable `.pth` files point to `C:/4DApp/repo`, so `-I` (isolated mode) imports the unpatched base clone; running without `-I` with `PYTHONPATH=<worktree>/labs/obdlab` tests the worktree code.
- **Step 2 (`labs/obdlab` pytest):** `574 passed` (base `568 passed` + 6 new tests in `test_t_aud_691_idle_load.py`; 0 failed, 0 errors).
- **Step 3 (`apps/wired` pytest with `PYTHONPATH=labs/obdlab`):** `212 passed` (0 failed, 0 errors; no wired test moved).
- **Step 4 (`git diff HEAD --stat` + `git status --porcelain`):** clean, only the 6 listed files.
- **Lint / Typecheck:** `py_compile` 0 errors; `ruff check` `All checks passed!`; `ruff check --select S` 0 errors on `state_bucketing.py`; `pyright` `0 errors, 0 warnings, 0 informations`.

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | `F-C3-6.py` (worktree `PYTHONPATH=labs/obdlab`) prints `F-C3-6: report probe PASSED (defect not reproduced)`; `rpm=800 load=80.0% -> bucket=OFF_TEST_POINT ve=43.5 ve_validity=VALID` (no `FAULT_VE_IDLE_COLLAPSE`). |
| 2 | MET | `labs/obdlab/tests/unit/test_t_aud_691_idle_load.py` failed on base (`4 failed, 2 passed`, `test_idle_rpm_with_high_load_is_off_test_point` failed with `STABILIZED_IDLE == OFF_TEST_POINT`) and passes after (`574 passed`). |
| 3 | MET | `labs/obdlab` pytest: `574 passed`; `apps/wired` pytest (with worktree `PYTHONPATH=labs/obdlab`): `212 passed`. No wired test moved. Two in-lab tests/fixtures (`test_state_bucketing.py`, `logset.json`) updated in place as listed in `## Files changed`. |
| 4 | MET | `git diff HEAD --stat` and `git status --porcelain` list only the task's `### Files to touch ###` plus the two authorised in-lab test/fixture updates (R3 & lane rule 18). |

## Decisions the task did not specify
1. Updated `labs/obdlab/tests/pid_logset/logset.json` (`pid_case_17_ve_idle_collapse`) `raw_pids.calculated_engine_load_pct` from `35.0` to `25.0` (matching the other `800 rpm` `STABILIZED_IDLE` cases in `logset.json`) rather than changing its expected bucket to `OFF_TEST_POINT`, because the case specifically tests `FAULT_VE_IDLE_COLLAPSE` at warm stabilized idle (`OBDLab_KG_Wiki.md §6.4`) and previously only passed via the old RPM-only out-of-band fallback.
2. Checked `sanitized_pids.get("calculated_engine_load_pct") is not None` so a measured load of `0.0%` is treated as present (out-of-band for rules with lower bound `> 0`) rather than absent.
3. Ran `F-C3-6.py` and `apps/wired` pytest with `PYTHONPATH=<worktree>/labs/obdlab` (and without `-I` for the probe) because `.venv` editable installs point to `C:/4DApp/repo` rather than the `agy/T-AUD-691` worktree.

## Pre-existing changes preserved
None (working tree was clean at `BASE` `4bad18b7`).

## Rollback
No commits were made in the worktree (Cowork promotes and commits). To revert: `git restore labs/obdlab/obdlab/core/state_bucketing.py labs/obdlab/tests/unit/test_state_bucketing.py labs/obdlab/tests/pid_logset/logset.json` and remove `labs/obdlab/tests/unit/test_t_aud_691_idle_load.py`, `apps/wired/audit_tasks/progress_notes/T-AUD-691.md`, and `apps/wired/audit_tasks/results/RESULT_T-AUD-691.md`.

## Remaining risks or uncertainties
None. When Cowork promotes these edits into `C:/4DApp/repo`, `python -I -B audit/recheck_20261213/probes_C3/F-C3-6.py` will directly import the updated `C:/4DApp/repo/labs/obdlab` and pass without `PYTHONPATH`.
