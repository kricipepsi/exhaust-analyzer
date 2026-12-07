# Result

## Status
completed

## Summary
Removed the readerless `decel_co_pct` input from the Streamlit UI (`apps/ui/app.py`) and `build_diagnose_payload` / `FIELD_HELP` (`apps/ui/ui_payload.py`), and updated `apps/ui/tests/test_ui.py` to verify that a stale `decel_co_pct` widget value is dropped and 35 advanced signals (2 gas + 33 obd) are mapped.

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-07T17:35:04Z | 2026-12-07T17:36:09Z | 1.1 | ABSENT |

## Files changed
- `apps/ui/ui_payload.py` (MODIFIED — R1)
- `apps/ui/app.py` (MODIFIED — R2)
- `apps/ui/tests/test_ui.py` (MODIFIED — R3)
- `apps/wired/audit_tasks/progress_notes/T-AUD-204.md` (CREATED)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-204.md` (CREATED)

## Commands executed
1. First action & preconditions: `git branch --show-current; git status --porcelain; (Select-String ... decel_co ...).Count`
2. R4 red gate: `$env:PYTHONDONTWRITEBYTECODE="1"; Push-Location apps/ui; C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q; Pop-Location`
3. Verification step 1:
   - `Push-Location apps/ui; C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q | Select-Object -Last 1; Pop-Location`
   - `C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q apps/wired/tests | Select-Object -Last 1`
4. Verification step 2:
   - `C:/4DApp/.venv-loop/Scripts/ruff.exe check --no-cache apps/ui/app.py apps/ui/ui_payload.py apps/ui/tests/test_ui.py`
   - `(Select-String -Path apps/ui/app.py -Pattern "decel_co" -AllMatches).Count`
   - `(Select-String -Path apps/ui/ui_payload.py -Pattern "decel_co" -AllMatches).Count`
   - `git status --porcelain`

## Validation evidence
- R4 red gate (before R1): `FAILED tests/test_ui.py::test_advanced_fields_mapping - AssertionError: assert 'decel_co_pct' not in {'decel_co_pct': 0.05, 'pre_post_cat_hc_delta_ppm': 90.0, 'pre_post_cat_co_delta_pct': 0.8}` (`1 failed, 79 passed in 8.00s`).
- Step 1 UI: `80 passed in 7.32s`
- Step 1 wired: `195 passed in 10.21s`
- Step 2 ruff: `All checks passed!`
- Step 2 `decel_co` counts: `0` (`apps/ui/app.py`), `0` (`apps/ui/ui_payload.py`)

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Step 1 printed `80 passed in 7.32s` (UI) and `195 passed in 10.21s` (wired), matching P1. |
| 2 | MET | Step 2 printed `All checks passed!` and `0`, `0` (P3) for `apps/ui/app.py` and `apps/ui/ui_payload.py`. |
| 3 | MET | `apps/wired/audit_tasks/progress_notes/T-AUD-204.md` records the R4 failure output and step 1-2 lines. |

## Decisions the task did not specify
- Left `# 36 columns / Advanced expander` comment at `apps/ui/app.py:835` untouched because R2 specified an exact list of 4 deletions and "Change no other widget or layout."

## Pre-existing changes preserved
None (`git status --porcelain` was empty at start).

## Rollback
`git restore apps/ui/app.py apps/ui/ui_payload.py apps/ui/tests/test_ui.py` and remove the untracked note and result files.

## Remaining risks or uncertainties
None for this slice; schema/composition/corpus/PID cleanup remains in T-AUD-205.
