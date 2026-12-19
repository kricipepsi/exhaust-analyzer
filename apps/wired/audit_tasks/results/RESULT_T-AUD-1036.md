# Result

## Status
completed

## Summary
Raised `POA_SIGNATURE.signature.co2.max` from `14.5` to `16.0` in `labs/gaslab/gaslab/data/gas_lab_ontology.yaml` per R1 (so warm-idle CO2 up to 16.0 % at stoichiometric analyser lambda reaches `POA_SIGNATURE`), and added 3 unit tests in `labs/gaslab/tests/unit/test_t_aud_1036_poa_co2_max.py` per R2 covering (a) decisive CO2 14.8 %, (b) edge CO2 16.0 %, and (c) guard CO2 16.2 %. Confirmed red gate on `BASE` (`03b3dc5d`) and green across all in-scope suites (`gaslab`, `comlab`, `wired`).

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| baseline + implement + verify | 2026-12-19T19:35:42Z | 2026-12-19T19:40:41Z | 5.0 | ABSENT (CLI session does not expose context %) |

## Files changed
- `labs/gaslab/gaslab/data/gas_lab_ontology.yaml` (MODIFIED: line 449, `POA_SIGNATURE` `co2` bound only)
- `labs/gaslab/tests/unit/test_t_aud_1036_poa_co2_max.py` (CREATED: 3 unit tests per R2)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1036.md` (CREATED: baseline, readiness, verification gate, code review, time)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1036.md` (CREATED: this result)

## Commands executed
1. First action & preconditions: `git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD`, existence check on the 5 precondition paths.
2. Baseline verification steps 2–4 on `BASE` (`03b3dc5d`):
   - `labs/gaslab`: `C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q`
   - `labs/comlab`: `C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q` + `git checkout -- labs/comlab/registry/docs/case_library.html`
   - `apps/wired`: `C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q`
3. P1/P2 read-only checks via `C:/4DApp/.venv/Scripts/python.exe -c ...` (`lambda_chem` and `classify`).
4. Red-gate test on `BASE`: `labs/gaslab` `C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q tests/unit/test_t_aud_1036_poa_co2_max.py`.
5. Static checks on `labs/gaslab/tests/unit/test_t_aud_1036_poa_co2_max.py`: `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`, and `git diff -- labs/gaslab/gaslab/data/gas_lab_ontology.yaml`.
6. Post-edit verification steps 1–5 (with `PYTHONPATH=C:\4DApp\.agy\T-AUD-1036\labs\gaslab` for Step 4 `apps/wired`).

## Validation evidence
- Step 1 (new test):
  - Red gate on `BASE`: `2 failed, 1 passed in 0.65s` (rc=1; (a) and (b) returned `UNCLASSIFIED`, (c) passed).
  - After R1: `3 passed in 0.59s` (rc=0).
- Step 2 (`labs/gaslab`):
  - Base: `672 passed, 1 skipped, 5 deselected in 26.79s` (rc=0).
  - After: `675 passed, 1 skipped, 5 deselected in 27.28s` (rc=0).
- Step 3 (`labs/comlab` + `git checkout -- labs/comlab/registry/docs/case_library.html`):
  - Base: `1366 passed, 5 skipped in 11.07s` (rc=0).
  - After: `1366 passed, 5 skipped in 8.95s` (rc=0).
- Step 4 (`apps/wired`, with `PYTHONPATH=C:\4DApp\.agy\T-AUD-1036\labs\gaslab`):
  - Base: `342 passed in 76.24s (0:01:16)` (rc=0).
  - After: `342 passed in 70.43s (0:01:10)` (rc=0).
- Step 5 (`git status --porcelain`): shows only the 4 authorised paths in `### Files to touch ###` (no commits per lane rules).
- Static checks: `py_compile` rc=0, `ruff check` rc=0, `pyright` 0 errors (rc=0).

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Every Verification step printed the expected after-state: Step 1 `3 passed in 0.59s`; Step 2 `675 passed, 1 skipped, 5 deselected in 27.28s`; Step 3 `1366 passed, 5 skipped in 8.95s` (`case_library.html` restored); Step 4 `342 passed in 70.43s (0:01:10)`; Step 5 lists only the 4 authorised paths (uncommitted per lane rules). |
| 2 | MET | On `BASE` (`03b3dc5d`), `pytest -p no:cacheprovider -q tests/unit/test_t_aud_1036_poa_co2_max.py` returned `2 failed, 1 passed in 0.65s` (rc=1), with (a) and (b) failing with `UNCLASSIFIED` and (c) passing. |
| 3 | MET | `git status --porcelain` shows only the 4 paths listed in `### Files to touch ###` (`labs/gaslab/gaslab/data/gas_lab_ontology.yaml`, `labs/gaslab/tests/unit/test_t_aud_1036_poa_co2_max.py`, `apps/wired/audit_tasks/progress_notes/T-AUD-1036.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-1036.md`); Cowork commits on promotion per lane rules. |

## Decisions the task did not specify
- Set `PYTHONPATH=C:\4DApp\.agy\T-AUD-1036\labs\gaslab` for Verification Step 4 (`apps/wired`) because the shared venv editable install points `gaslab` to `C:\4DApp\repo\labs\gaslab` when invoked outside `labs/gaslab`; setting `PYTHONPATH` ensured `apps/wired` exercised this worktree's edited `gas_lab_ontology.yaml`.

## Pre-existing changes preserved
None (working tree was clean at `BASE` `03b3dc5d`).

## Rollback
Revert the single line in `labs/gaslab/gaslab/data/gas_lab_ontology.yaml` (line 449 back to `max: 14.5`) and remove `labs/gaslab/tests/unit/test_t_aud_1036_poa_co2_max.py`, `apps/wired/audit_tasks/progress_notes/T-AUD-1036.md`, and `apps/wired/audit_tasks/results/RESULT_T-AUD-1036.md`.

## Remaining risks or uncertainties
None. Out-of-scope items (`resolution.py::apply_differentiators` turbo-seal lambda window under T-AUD-1056 and `06a_fault_atlas_oil_mechanical.md` wiki resync by Cowork) remain untouched as specified.
