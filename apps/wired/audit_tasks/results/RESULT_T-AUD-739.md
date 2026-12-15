# Result

## Status
completed

## Summary
Added unit tests in `labs/comlab/tests/unit/test_t_aud_739_router_guards.py` (tests-only, no changes to `fault_atlas_router.py`) covering both COMLab router guards:
1. **F-P4-2 (R1):** `test_unmapped_routing_tag_is_neutral` passes unmapped routing tag `INJECTOR_HISTORY` through `FaultAtlasRouter.route()` and asserts that the scored candidates (`scored_rules`) and verdict equal those of the same request without the tag.
2. **F-P4-6 (R2):** `test_discriminator_lift_caps_score_at_one` and `test_discriminator_lift_cap_does_not_outrank_one_point_zero_winner` drive a discriminator lift (`0.95 + 0.10`) through `FaultAtlasRouter.route()` and assert that the lift-site score in `scored_rules` is capped at exactly `1.0` (and does not outrank a `1.0` winner).

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-13T22:54:40Z | 2026-12-13T22:57:24Z | 2.7 | ABSENT |

## Files changed
- `labs/comlab/tests/unit/test_t_aud_739_router_guards.py` (created)
- `apps/wired/audit_tasks/progress_notes/T-AUD-739.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-739.md` (created)

## Commands executed
- Baseline & preconditions:
  - `git status --porcelain; git branch --show-current; git rev-parse --short HEAD`
  - Precondition existence check on `fault_atlas_router.py`, `F-P4-2.py`, `F-P4-6.py`
  - `$env:PYTHONUTF8="1"; C:/4DApp/.venv/Scripts/python.exe -B audit/recheck_20261213/probes_P1-P5/F-P4-2.py` (base)
  - `$env:PYTHONUTF8="1"; C:/4DApp/.venv/Scripts/python.exe -B audit/recheck_20261213/probes_P1-P5/F-P4-6.py` (base)
- Inner loop:
  - `C:/4DApp/.venv/Scripts/python.exe -m py_compile labs/comlab/tests/unit/test_t_aud_739_router_guards.py`
  - `py -m ruff check labs/comlab/tests/unit/test_t_aud_739_router_guards.py`
  - `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe labs/comlab/tests/unit/test_t_aud_739_router_guards.py`
  - `C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q tests/unit/test_t_aud_739_router_guards.py` (from `labs/comlab` with `PYTHONPATH=$PWD`)
- Verification:
  - Step 1: `$env:PYTHONUTF8="1"; C:/4DApp/.venv/Scripts/python.exe -B audit/recheck_20261213/probes_P1-P5/F-P4-2.py 2>&1 | Select-Object -Last 12`
  - Step 2: `$env:PYTHONUTF8="1"; C:/4DApp/.venv/Scripts/python.exe -B audit/recheck_20261213/probes_P1-P5/F-P4-6.py 2>&1 | Select-Object -Last 12`
  - Step 3: `Set-Location labs/comlab; $env:PYTHONDONTWRITEBYTECODE="1"; $env:PYTHONPATH="$PWD"; C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q registry tests 2>&1 | Select-Object -Last 5` + `git restore labs/comlab/registry/docs/case_library.html`
  - Step 4: `git diff HEAD --stat; git status --porcelain`

## Validation evidence
- Step 1 (`F-P4-2.py`):
  `ORIGINAL copy: 5 failed, 401 passed in 7.28s | MUTANT F-P4-2: 7 failed, 399 passed in 7.65s | failing only under the mutant: 2 {'TypeError': 2} ['tests/unit/test_t_aud_739_router_guards.py::test_unmapped_routing_tag_is_neutral', 'tests/unit/test_tunable_reweight.py::test_tunable_reweight_recovered_cases']`
  `comlab tests naming INJECTOR_HISTORY (a DTCLab tag the table does not map): 0` *(untracked until Cowork commits; `git grep` searches tracked files only)*
- Step 2 (`F-P4-6.py`):
  `ORIGINAL copy: 5 failed, 401 passed in 7.47s | MUTANT F-P4-6: 7 failed, 399 passed in 7.79s | failing only under the mutant: 2 {'?': 2} ['tests/unit/test_t_aud_739_router_guards.py::test_discriminator_lift_cap_does_not_outrank_one_point_zero_winner', 'tests/unit/test_t_aud_739_router_guards.py::test_discriminator_lift_caps_score_at_one']`
- Step 3 (`labs/comlab` pytest `registry tests`):
  `1094 passed, 5 skipped in 11.04s` (0 failed, 0 errors; `case_library.html` restored via `git restore`).
- Static checks: `py_compile` exit 0, `ruff check` `All checks passed!`, `pyright` `0 errors, 0 warnings, 0 informations`.

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Probe F-P4-2 reports `failing only under the mutant: 2` naming `tests/unit/test_t_aud_739_router_guards.py::test_unmapped_routing_tag_is_neutral`; Probe F-P4-6 reports `failing only under the mutant: 2` naming both cap tests in `tests/unit/test_t_aud_739_router_guards.py`. |
| 2 | MET | `labs/comlab` pytest `registry tests` returned `1094 passed, 5 skipped in 11.04s` with 0 failed and 0 errors. |
| 3 | MET | `git diff HEAD --stat` is empty (no tracked files modified) and `git status --porcelain` lists only the three created paths in `### Files to touch ###`. |

## Decisions the task did not specify
- Wrapped `registry.integration_shim.route_case_with_diagnostics` via `monkeypatch` in the unit test to inspect `diagnostics["scored_rules"]` directly after `FaultAtlasRouter.route()` mutates it in place, because `_reported_score()` also clamps reported confidence to `1.0` and would otherwise mask the F-P4-6 lift-site cap mutant on `diagnostic_verdict.confidence_score`.
- Used `INJECTOR_HISTORY` as the unmapped routing tag in R1 (a real DTCLab tag absent from `tag_discriminator.yaml`, matching the grep check in `F-P4-2.py`).
- Used `git restore labs/comlab/registry/docs/case_library.html` instead of `git checkout --` per lane rule prohibiting `git checkout`.

## Pre-existing changes preserved
None (worktree started clean at `f4b8ee25`).

## Rollback
Remove the three untracked files created by this task:
- `labs/comlab/tests/unit/test_t_aud_739_router_guards.py`
- `apps/wired/audit_tasks/progress_notes/T-AUD-739.md`
- `apps/wired/audit_tasks/results/RESULT_T-AUD-739.md`

## Remaining risks or uncertainties
None.
