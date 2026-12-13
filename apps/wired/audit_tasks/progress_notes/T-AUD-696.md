# T-AUD-696 — comlab remove ctxmod

## Baseline (First action)

- Start time (UTC): `2026-12-13T22:01:25Z`
- Branch: `agy/T-AUD-696` (worktree lane expected per `T-AUD-696.go.txt`)
- `BASE`: `e03bc7b6`
- `git status --porcelain`: empty
- Preconditions: `checked` (all 3 files present)
- Non-test `enable_ctxmod` grep (`labs/`, `apps/`): only `labs/comlab/comlab/core/fault_atlas_router.py` lines 158, 170, 399, 401, 422 (P0 confirmed; R3 satisfied — zero non-test callers).
- Test `enable_ctxmod` grep (`labs/`, `apps/`):
  - `labs/comlab/tests/unit/test_symptom_prior.py:171` (`test_ctxmod_v2_path`)
  - `labs/comlab/tests/unit/test_t_aud_364_router_ceiling.py:74` (`test_l3_symptom_prior_reported_at_ceiling` parametrized over `[False, True]`)

Baseline Verification step 1 (`F-C1-8.py`, with `PYTHONPATH=C:/4DApp/.agy/T-AUD-696/labs/comlab`):
```text
CL -> LC-001 lean_condition 0.95
OL_FAULT -> OPTIMAL_HEALTH no_fault 0.0
router enable_* params: ['enable_delta_v2', 'enable_ctxmod']
production aggregator router flags: {'enable_delta_v2': False, 'enable_ctxmod': False}
```
P1 confirmed.

## Readiness challenge

- (a) Starting state matches task: clean worktree on `agy/T-AUD-696` at `e03bc7b6`, all 3 precondition files exist, P0 is at `fault_atlas_router.py:158`, P1 matches baseline `F-C1-8.py` output, and no non-test caller passes `enable_ctxmod` (R3 clear).
- (b) Test fails for intended reason: on base `e03bc7b6`, probe `F-C1-8.py` reports `router enable_* params: ['enable_delta_v2', 'enable_ctxmod']` and `production aggregator router flags: {'enable_delta_v2': False, 'enable_ctxmod': False}`, confirming the dead `enable_ctxmod` flag is still present on `FaultAtlasRouter`.
- (c) Independently derived decisive expected value compared with test: removing `enable_ctxmod`, `self._enable_ctxmod`, and both `if self._enable_ctxmod:` blocks leaves only `enable_delta_v2` in `FaultAtlasRouter.__init__`; `F-C1-8.py` will print `router enable_* params: ['enable_delta_v2']` and `production aggregator router flags: {'enable_delta_v2': False}`, `grep` for `enable_ctxmod` will print nothing, and comlab pytest will drop by exactly 2 True-branch tests (`test_ctxmod_v2_path` and `test_l3_symptom_prior_reported_at_ceiling[True]`).
- (d) No contradiction or missing decision prevents implementation: R1–R4, P0–P1, and `### Files to touch ###` are mutually consistent.
- (e) Teach-back: Remove the unused `enable_ctxmod` flag and its gated modifier/ceiling branches from `FaultAtlasRouter`, delete/update the two True-branch unit tests, and append the removal bullet to `ADR-0012`. The decisive checks are zero `enable_ctxmod` hits across `labs/` and `apps/`, `F-C1-8.py` showing only `enable_delta_v2`, and green `labs/comlab` (minus the 2 deleted True-branch tests) and `apps/wired` suites.

## Assumptions worked past

- `self._max_symptom_prior_weight` in `FaultAtlasRouter.__init__` / `_load_prior_table` is left untouched because R1 specifies removing `enable_ctxmod`, `self._enable_ctxmod`, and each `if self._enable_ctxmod:` block, and autonomy rules forbid touching adjacent code.
- In `test_symptom_prior.py`, `_make_request` is left intact after deleting `test_ctxmod_v2_path` to keep the diff strictly minimal.
- Per `T-AUD-696.go.txt`, no `git commit` or `git checkout` is run; `git restore` is used if `test_render_case_library.py` rewrites `case_library.html`, and `PYTHONPATH` points at the worktree's `labs/comlab` for probes and `apps/wired` tests.

## VERIFICATION GATE

- Verdict: `CLEAN`
- Step 1 (`F-C1-8.py` with `PYTHONPATH=C:/4DApp/.agy/T-AUD-696/labs/comlab`, `-X utf8 -B`, exit 0):
  ```text
  CL -> LC-001 lean_condition 0.95
  OL_FAULT -> OPTIMAL_HEALTH no_fault 0.0
  router enable_* params: ['enable_delta_v2']
  production aggregator router flags: {'enable_delta_v2': False}
  ```
  Previous decisive failure absent: `enable_ctxmod` no longer appears in `router enable_* params` or `production aggregator router flags`.
- Step 2 (`labs/comlab` `pytest -p no:cacheprovider -q registry tests`, exit 0): `1091 passed, 5 skipped in 9.60s` (base `1093 passed, 5 skipped`; drop of exactly 2 True-branch tests: `labs/comlab/tests/unit/test_symptom_prior.py::test_ctxmod_v2_path` and `labs/comlab/tests/unit/test_t_aud_364_router_ceiling.py::test_l3_symptom_prior_reported_at_ceiling[True]`). Restored `labs/comlab/registry/docs/case_library.html` via `git restore`.
- Step 3 (`apps/wired` `pytest -p no:cacheprovider -q`, with `PYTHONPATH=C:/4DApp/.agy/T-AUD-696/labs/comlab`, exit 0): `212 passed in 8.03s` (matches base `212 passed`).
- Step 4 (`git diff HEAD --stat` & `git status --porcelain`): only paths authorised in `### Files to touch ###`.
- Grep check (`enable_ctxmod` across `labs/` and `apps/` `.py`): zero hits.
- Inner-loop static checks:
  - `py_compile` on all 3 touched `.py` files: exit 0.
  - `py -m ruff check` on all 3 touched `.py` files: `All checks passed!` (exit 0).
  - `py -m ruff check --select S` on `fault_atlas_router.py`: 0 errors (18 S101 `assert` findings only in the two pytest test files).
  - `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe labs/comlab/comlab/core/fault_atlas_router.py`: `0 errors, 0 warnings, 0 informations` (exit 0).

## CODE REVIEW

- Axis 1 — Scope (BLOCKING): PASS. Every changed line traces to R1/R2/R4 (`fault_atlas_router.py`, `ADR-0012_retire_the_v1_triage_path.md`, `test_symptom_prior.py`, `test_t_aud_364_router_ceiling.py`). `enable_delta_v2` and all out-of-scope files untouched.
- Axis 2 — Contracts (BLOCKING): PASS. No new fields added; only unused `enable_ctxmod` flag and its dead branches removed.
- Axis 3 — Provenance (BLOCKING): PASS. No new numeric literals introduced; default `boosted = min(old_score + weight, 1.0)` preserved identically.
- Axis 4 — Boundaries (BLOCKING): PASS. No cross-lab imports added or altered.
- Axis 5 — Tests: PASS. Deleted `test_ctxmod_v2_path` (exercised only `enable_ctxmod=True`) and updated `test_l3_symptom_prior_reported_at_ceiling` in place to remove `enable_ctxmod` / True branch while keeping all False-branch assertions intact.
- Axis 6 — Structural craft (WARNING): Clean; 6 insertions, 55 deletions across 4 tracked files.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement + verify | 2026-12-13T22:01:25Z | 2026-12-13T22:02:59Z | 1.6 | ABSENT |
