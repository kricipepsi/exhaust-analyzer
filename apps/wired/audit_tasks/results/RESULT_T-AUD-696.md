# Result

## Status
completed

## Summary
Removed the unused `enable_ctxmod` parameter, `self._enable_ctxmod`, and both `if self._enable_ctxmod:` branches (keeping the `else`/default path `weight = self._prior_weight` and `boosted = min(old_score + weight, 1.0)` unchanged) from `FaultAtlasRouter` in `labs/comlab/comlab/core/fault_atlas_router.py`. Appended the required removal bullet to `labs/comlab/docs/adr/ADR-0012_retire_the_v1_triage_path.md` § Consequences. Deleted the True-branch-only test `test_ctxmod_v2_path` in `labs/comlab/tests/unit/test_symptom_prior.py` and updated `test_l3_symptom_prior_reported_at_ceiling` in `labs/comlab/tests/unit/test_t_aud_364_router_ceiling.py` in place to drop the `ctxmod=True` parametrize case and `enable_ctxmod` argument while keeping every False-branch assertion.

Deleted / updated tests:
- Deleted: `labs/comlab/tests/unit/test_symptom_prior.py::test_ctxmod_v2_path` (only exercised `enable_ctxmod=True`)
- Updated in place: `labs/comlab/tests/unit/test_t_aud_364_router_ceiling.py::test_l3_symptom_prior_reported_at_ceiling` (removed `@pytest.mark.parametrize("ctxmod", [False, True])`, `enable_ctxmod=ctxmod`, and the `True` case `test_l3_symptom_prior_reported_at_ceiling[True]`; kept the `False` case and all assertions)

## Files changed
- `labs/comlab/comlab/core/fault_atlas_router.py` (modified: R1)
- `labs/comlab/docs/adr/ADR-0012_retire_the_v1_triage_path.md` (modified: R2)
- `labs/comlab/tests/unit/test_symptom_prior.py` (modified: R1)
- `labs/comlab/tests/unit/test_t_aud_364_router_ceiling.py` (modified: R1/R4)
- `apps/wired/audit_tasks/progress_notes/T-AUD-696.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-696.md` (created)

## Commands executed
- First action & preconditions: `git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD`, file existence checks, `enable_ctxmod` search across `labs/` and `apps/` `.py` files, baseline `F-C1-8.py`.
- Inner loop: `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe labs/comlab/comlab/core/fault_atlas_router.py`, post-edit `enable_ctxmod` search across `labs/` and `apps/` `.py` files.
- Verification step 1: `PYTHONPATH=C:/4DApp/.agy/T-AUD-696/labs/comlab PYTHONUTF8=1 C:/4DApp/.venv/Scripts/python.exe -X utf8 -B audit/recheck_20261213/probes_C1/F-C1-8.py`
- Verification step 2: `(cd labs/comlab && PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q registry tests)` + `git restore labs/comlab/registry/docs/case_library.html`
- Verification step 3: `(cd apps/wired && PYTHONPATH=C:/4DApp/.agy/T-AUD-696/labs/comlab PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q)`
- Verification step 4: `git diff HEAD --stat` and `git status --porcelain`

## Validation evidence
- Step 1 (`F-C1-8.py`, exit 0):
  ```text
  CL -> LC-001 lean_condition 0.95
  OL_FAULT -> OPTIMAL_HEALTH no_fault 0.0
  router enable_* params: ['enable_delta_v2']
  production aggregator router flags: {'enable_delta_v2': False}
  ```
- Step 2 (`labs/comlab` `registry tests`, exit 0): `1091 passed, 5 skipped in 9.60s` (base `1093 passed, 5 skipped`; exact drop of 2 for `test_ctxmod_v2_path` and `test_l3_symptom_prior_reported_at_ceiling[True]`).
- Step 3 (`apps/wired`, exit 0): `212 passed in 8.03s` (matches base `212 passed`).
- `enable_ctxmod` search across `labs/` and `apps/` `.py` files: zero hits.
- `py_compile` (exit 0), `ruff check` (`All checks passed!`, exit 0), `pyright` on `fault_atlas_router.py` (`0 errors, 0 warnings, 0 informations`, exit 0).
- `git diff HEAD --stat`:
  ```text
   labs/comlab/comlab/core/fault_atlas_router.py      | 19 +------------
   .../docs/adr/ADR-0012_retire_the_v1_triage_path.md |  1 +
   labs/comlab/tests/unit/test_symptom_prior.py       | 31 ----------------------
   .../tests/unit/test_t_aud_364_router_ceiling.py    | 10 +++----
   4 files changed, 6 insertions(+), 55 deletions(-)
  ```

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | `enable_ctxmod` search across `labs/` and `apps/` `*.py` returned zero hits. |
| 2 | MET | Step 1 `F-C1-8.py` printed output is recorded above (`router enable_* params: ['enable_delta_v2']`, `production aggregator router flags: {'enable_delta_v2': False}`). |
| 3 | MET | Step 2 `1091 passed, 5 skipped in 9.60s` (drop of 2 from base `1093 passed, 5 skipped`: `test_ctxmod_v2_path` and `test_l3_symptom_prior_reported_at_ceiling[True]`); Step 3 `212 passed in 8.03s` (matches base `212 passed`). |
| 4 | MET | `git diff HEAD --stat` and `git status --porcelain` list only paths named in `### Files to touch ###`. |

## Decisions the task did not specify
- Left `self._max_symptom_prior_weight` in `FaultAtlasRouter.__init__` and `_load_prior_table` untouched because R1 specifies removing `enable_ctxmod`, `self._enable_ctxmod`, and each `if self._enable_ctxmod:` block, and adjacent code must not be modified.
- Left `_make_request` in `labs/comlab/tests/unit/test_symptom_prior.py` untouched after deleting `test_ctxmod_v2_path` to keep the diff strictly minimal.

## Pre-existing changes preserved
none (clean worktree at `e03bc7b6`).

## Rollback
`git restore labs/comlab/comlab/core/fault_atlas_router.py labs/comlab/docs/adr/ADR-0012_retire_the_v1_triage_path.md labs/comlab/tests/unit/test_symptom_prior.py labs/comlab/tests/unit/test_t_aud_364_router_ceiling.py` and remove the two untracked note/result files.

## Remaining risks or uncertainties
- `self._max_symptom_prior_weight` is still loaded from `symptom_prior.yaml` and logged in `_load_prior_table()`, though no longer read in `route()`. Worth a separate cleanup row if desired; left untouched as out of scope for T-AUD-696.
