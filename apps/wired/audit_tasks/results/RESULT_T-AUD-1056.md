# Result

## Status
completed

## Summary
Added `lambda_combustion(reading: GasReading, hcv: float | None = None) -> float` in `labs/gaslab/gaslab/brettschneider.py` (R1) delegating to `lambda_chem(dataclasses.replace(reading, hc=0), hcv)`, updated the two stoichiometric lambda checks in the forced-induction turbo-seal arm of `labs/gaslab/gaslab/resolution.py::apply_differentiators` (R2) to accept either `lchem` or `lambda_combustion` in `[0.995, 1.005]`, added the 7 unit tests in `labs/gaslab/tests/unit/test_t_aud_1056_turbo_seal_combustion_lambda.py` (R3), and resynced the `gaslab-code` register (R4). Confirmed red gate on `BASE` (`68727d0e`), mutant check with R2 absent, static checks (`py_compile`, `ruff`, `pyright`), full `labs/gaslab` suite (`682 passed, 1 skipped, 5 deselected`), register resync (`moved 11 changed 2 gone 0`), and register sweep (`49 passed`).

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| baseline + implement + verify | 2026-12-20T14:39:39Z | 2026-12-20T14:43:27Z | 3.8 | ABSENT (CLI session does not expose context %) |

## Files changed
- `labs/gaslab/gaslab/brettschneider.py` (MODIFIED: R1 — added `import dataclasses` and `lambda_combustion`)
- `labs/gaslab/gaslab/resolution.py` (MODIFIED: R2 — imported `lambda_combustion` and OR'd it into the two forced-induction turbo-seal lambda checks)
- `labs/gaslab/tests/unit/test_t_aud_1056_turbo_seal_combustion_lambda.py` (CREATED: R3 — 7 unit test cases (a)–(e))
- `apps/wired/audit_tasks/codeaudit/candidates_gaslab.csv` (MODIFIED: R4 — written by `resync_register.py --apply` only)
- `apps/wired/audit_tasks/codeaudit/claims_gaslab.csv` (MODIFIED: R4 — written by `resync_register.py --apply` only)
- `apps/wired/audit_tasks/codeaudit/crosscheck_gaslab.csv` (MODIFIED: R4 — written by `resync_register.py --apply` only)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1056.md` (CREATED: baseline, readiness, implementation, verification gate, code review, time)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1056.md` (CREATED: this result)

## Commands executed
1. First action, preconditions, and worktree import check (`git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD`, existence check on the 5 precondition paths, `import gaslab; print(gaslab.__file__)` with `PYTHONPATH=$PWD\labs\gaslab`).
2. `git log -n 5 --oneline`, `git diff --stat 4d240e82..HEAD -- labs/gaslab/gaslab/brettschneider.py labs/gaslab/gaslab/resolution.py apps/wired/audit_tasks/codeaudit/`, and baseline Step 1 (`labs/gaslab` `pytest -p no:cacheprovider -q`).
3. Read-only P2 / independent expected-value check via `C:/4DApp/.venv/Scripts/python.exe -c ...` and candidate inspection on `candidates_gaslab.csv`.
4. Red-gate test on `BASE` (`68727d0e`): `labs/gaslab` `pytest -p no:cacheprovider -q --tb=line tests/unit/test_t_aud_1056_turbo_seal_combustion_lambda.py`.
5. Mutant check (R1 + R3 with R2 absent): `labs/gaslab` `pytest -p no:cacheprovider -q --tb=line tests/unit/test_t_aud_1056_turbo_seal_combustion_lambda.py`.
6. Static & hygiene checks (`py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`, scoped pytest, anti-orphan search, `resync_register.py` dry run, `git diff`).
7. Verification steps 1–4:
   - Step 1: `labs/gaslab` `C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q`
   - Step 2: `C:/4DApp/.venv/Scripts/python.exe apps/wired/audit_tasks/codeaudit/resync_register.py --register gaslab-code --base 4d240e82 --apply`
   - Step 3: `C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q apps/wired/audit_tasks/test_t_aud_654_register_sweep.py`
   - Step 4: `git status --porcelain`

## Validation evidence
- Red gate on `BASE` (`68727d0e`): `4 failed, 3 passed in 1.06s` (rc=1) — (a) failed with `AttributeError: module 'gaslab.brettschneider' has no attribute 'lambda_combustion'`; all three (b) cases failed returning `UNCLASSIFIED` instead of `POA_SIGNATURE`; (c), (d), (e) passed.
- Mutant check (R1 only, R2 absent): `3 failed, 4 passed in 1.03s` (rc=1) — only the three (b) cases failed (`UNCLASSIFIED == POA_SIGNATURE`).
- Step 1 (`labs/gaslab`):
  - Base: `675 passed, 1 skipped, 5 deselected in 29.74s` (rc=0; P1).
  - After: `682 passed, 1 skipped, 5 deselected in 30.45s` (rc=0; P1 + 7 NEW test cases).
- Step 2 (`resync_register.py --register gaslab-code --base 4d240e82 --apply`):
  - `RESYNC gaslab-code base=4d240e82 moved 11 changed 2 gone 0 claims re-keyed 11 crosscheck rows 6` (rc=0; P4).
- Step 3 (`test_t_aud_654_register_sweep.py`):
  - `49 passed in 14.01s` (rc=0; P3).
- Step 4 (`git status --porcelain`): shows only the 8 authorised paths in `### Files to touch ###` (no commits per lane rules).
- Static checks: `py_compile` rc=0, `ruff check` rc=0, `pyright` `0 errors, 0 warnings, 0 informations` (rc=0), anti-orphan confirmed `lambda_combustion` read in `resolution.py` and the new unit test.

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | All 4 Verification steps matched expected after-state: Step 1 `682 passed, 1 skipped, 5 deselected in 30.45s` (rc=0); Step 2 `RESYNC gaslab-code base=4d240e82 moved 11 changed 2 gone 0 claims re-keyed 11 crosscheck rows 6` (rc=0); Step 3 `49 passed in 14.01s` (rc=0); Step 4 lists only the 8 authorised paths (uncommitted per lane rules). |
| 2 | MET | On `BASE` (`68727d0e`), `pytest -p no:cacheprovider -q --tb=line tests/unit/test_t_aud_1056_turbo_seal_combustion_lambda.py` returned `4 failed, 3 passed in 1.06s` (rc=1): (a) failed for missing `lambda_combustion`, all three (b) cases failed returning `UNCLASSIFIED` (failure lines recorded in `T-AUD-1056.md`), and (c), (d), (e) passed. |
| 3 | MET | `git status --porcelain` shows only the 8 paths listed in `### Files to touch ###`; Cowork commits on promotion per lane rules. |

## Decisions the task did not specify
- Imported `from gaslab import brettschneider` at module top level in `test_t_aud_1056_turbo_seal_combustion_lambda.py` (calling `brettschneider.lambda_combustion(reading)` in test (a)) rather than `from gaslab.brettschneider import lambda_combustion` so that pytest collects all 7 tests on `BASE` and directly demonstrates Success Criterion 2 ((a) fails for missing `lambda_combustion`, (b) fails returning `UNCLASSIFIED`, (c)/(d)/(e) pass).
- Passed `--base 4d240e82` to `resync_register.py` per the Verification block; confirmed via `git diff --stat 4d240e82..HEAD` that `HEAD` (`68727d0e`) and `4d240e82` are identical on `brettschneider.py`, `resolution.py`, and `codeaudit/`.

## Pre-existing changes preserved
None (working tree was clean at `HEAD` `68727d0e`).

## Rollback
Restore `labs/gaslab/gaslab/brettschneider.py`, `labs/gaslab/gaslab/resolution.py`, and `apps/wired/audit_tasks/codeaudit/{candidates,claims,crosscheck}_gaslab.csv` from `HEAD` (`68727d0e`), and remove `labs/gaslab/tests/unit/test_t_aud_1056_turbo_seal_combustion_lambda.py`, `apps/wired/audit_tasks/progress_notes/T-AUD-1056.md`, and `apps/wired/audit_tasks/results/RESULT_T-AUD-1056.md`.

## Remaining risks or uncertainties
None. Out-of-scope items (COMLab MW-009 / `GasLabPayload` under T-AUD-1061, GASLab wiki pages, and `Vault/`) remain untouched.
