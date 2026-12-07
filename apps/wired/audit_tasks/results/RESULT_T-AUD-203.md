# Result

## Status
completed

## Summary
Removed the `c2_decel_co > 0.8` arm from `is_cat_fail` in `labs/comlab/registry/integration_shim.py::_score_rule` so only `catalyst_index_ratio > 0.20` marks the catalyst as failed, and added `labs/comlab/tests/unit/test_t_aud_203_decel_co_not_cat.py` (8 cases across CF-001, CF-002, CF-006, CF-007).

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-07T17:26:49Z | 2026-12-07T17:28:20Z | 1.5 | ABSENT |

## Files changed
- `labs/comlab/registry/integration_shim.py` (MODIFY)
- `labs/comlab/tests/unit/test_t_aud_203_decel_co_not_cat.py` (CREATE)
- `apps/wired/audit_tasks/progress_notes/T-AUD-203.md` (CREATE)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-203.md` (CREATE)

## Commands executed
- First action & preconditions: `git branch --show-current`, `git status --porcelain`, `Select-String -Pattern "c2_decel_co > 0.8" -Path "labs/comlab/registry/integration_shim.py"`, `Test-Path` on preconditions.
- R3 red run (before R1 edit): `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="<worktree>\labs\comlab" C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q tests/unit/test_t_aud_203_decel_co_not_cat.py` -> `4 failed, 4 passed in 0.53s`.
- Verification step 1: `(cd labs/comlab && timeout -k 5 120 $PY -m pytest -p no:cacheprovider -q tests/unit/test_t_aud_203_decel_co_not_cat.py | tail -1)` -> `8 passed in 0.47s`.
- Verification step 2: COMLab (`tests registry`), wired (`apps/wired/tests`), UI (`apps/ui`), plus `git checkout -- labs/comlab/registry/docs/case_library.html`.
- Verification step 3: `ruff.exe check --no-cache`, `grep -c "decel_co" labs/comlab/registry/integration_shim.py`, `git status --porcelain`.

## Validation evidence
- R3 failure (before R1 edit): `4 failed, 4 passed in 0.53s` (`CF-001` `0.951`, `CF-002` `0.8009999999999999`, `CF-006` `0.85`, `CF-007` `0.7` at `index=0.10`, `decel_co_pct=1.5`).
- Step 1: `8 passed in 0.47s`
- Step 2:
  - COMLab: `929 passed, 5 skipped in 12.23s`
  - Wired: `195 passed in 11.05s`
  - UI: `80 passed in 8.65s`
- Step 3: `All checks passed!`, `1`

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | `8 passed in 0.47s` (`tests/unit/test_t_aud_203_decel_co_not_cat.py`) |
| 2 | MET | COMLab `929 passed, 5 skipped in 12.23s`, wired `195 passed in 11.05s`, UI `80 passed in 8.65s` |
| 3 | MET | `All checks passed!` (`ruff.exe check --no-cache`) |
| 4 | MET | `grep -c "decel_co" labs/comlab/registry/integration_shim.py` -> `1` |
| 5 | MET | `apps/wired/audit_tasks/progress_notes/T-AUD-203.md` records R3 failure output and steps 1-3 |

## Decisions the task did not specify
- Used stacked `@pytest.mark.parametrize` on the single test function in `test_t_aud_203_decel_co_not_cat.py` (4 rule tuples × 2 index cases) to satisfy both R2 ("One test, parametrized over the four rule ids") and Success criterion 1 (8 cases).

## Pre-existing changes preserved
None (working tree was clean at start).

## Rollback
`git checkout -- labs/comlab/registry/integration_shim.py` and remove the 3 created files (`labs/comlab/tests/unit/test_t_aud_203_decel_co_not_cat.py`, `apps/wired/audit_tasks/progress_notes/T-AUD-203.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-203.md`).

## Remaining risks or uncertainties
None.
