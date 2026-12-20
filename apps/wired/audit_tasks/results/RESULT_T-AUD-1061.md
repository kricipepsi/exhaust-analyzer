# Result

## Status
completed

## Summary
Added optional `lambda_combustion` (`0.5–2.5`, Brettschneider lambda with HC left out) to GASLab `GasLabPayload` and `process()`, mirrored it in COMLab `GasLabPayload`, passed it through `apps/wired/wired/composition.py`, added a `"lambda_combustion"` entry with `lambda_chem` fallback to `labs/comlab/registry/integration_shim.py`, switched the MW-009 GATING `ge 0.99` row in `labs/comlab/registry/rules/mechanical_wear.json` to read `lambda_combustion`, added the 3 R6 tests in `apps/wired/tests/test_t_aud_1061_mw009_combustion_lambda.py`, and updated the audit register CSVs and FACTS via `C:/4DApp/recheck/scratch/regfix_T-AUD-1061.sh 5eb8d0fa`. An O2-0 turbine-seal reading (`HC 720, CO 0.07, CO2 14.8, O2 0, NOx 50`, `lambda_chem = 0.96993`, `lambda_combustion = 0.99810`) now routes to `MW-009` instead of `MW-008`. All Verification steps 1–6 pass with pinned counts. No commits were made and git branch/log paste is skipped per lane rules (`T-AUD-1061.go.txt`; Cowork commits at promote).

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement (first-action, baseline, R1-R6, verification 1-6) | 2026-12-20T17:05:00Z | 2026-12-20T17:11:03Z | 6.0 | ABSENT |

## Files changed
Source and test files (7, matching `C:/4DApp/recheck/scratch/T-AUD-1061_rehearsal.patch` byte-for-byte from `@@` onward):
- `labs/gaslab/gaslab/contracts.py` (MODIFY: R1)
- `labs/gaslab/gaslab/process.py` (MODIFY: R2)
- `labs/comlab/comlab/schemas/ingestion.py` (MODIFY: R3)
- `apps/wired/wired/composition.py` (MODIFY: R4)
- `labs/comlab/registry/integration_shim.py` (MODIFY: R5)
- `labs/comlab/registry/rules/mechanical_wear.json` (MODIFY: R5)
- `apps/wired/tests/test_t_aud_1061_mw009_combustion_lambda.py` (CREATE: R6)

Register and FACTS CSVs (11, updated by Verification step 5 `regfix_T-AUD-1061.sh 5eb8d0fa`):
- `apps/wired/audit_tasks/codeaudit/candidates_comlab.csv` (MODIFY: step 5)
- `apps/wired/audit_tasks/codeaudit/candidates_gaslab.csv` (MODIFY: step 5)
- `apps/wired/audit_tasks/codeaudit/candidates_rest.csv` (MODIFY: step 5)
- `apps/wired/audit_tasks/codeaudit/claims_comlab.csv` (MODIFY: step 5)
- `apps/wired/audit_tasks/codeaudit/claims_gaslab.csv` (MODIFY: step 5)
- `apps/wired/audit_tasks/codeaudit/claims_rest.csv` (MODIFY: step 5)
- `apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv` (MODIFY: step 5)
- `apps/wired/audit_tasks/codeaudit/crosscheck_gaslab.csv` (MODIFY: step 5)
- `apps/wired/audit_tasks/codeaudit/crosscheck_wired.csv` (MODIFY: step 5)
- `labs/gaslab/audit_tasks/wikiaudit/FACTS.csv` (MODIFY: step 5)
- `labs/gaslab/audit_tasks/wikiaudit/FACT_MEMBERS.csv` (MODIFY: step 5)

Task records (2):
- `apps/wired/audit_tasks/progress_notes/T-AUD-1061.md` (CREATE)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1061.md` (CREATE)

## Commands executed
All Python/pytest commands used `C:/4DApp/.venv/Scripts/python.exe`, `PYTHONDONTWRITEBYTECODE=1`, `-p no:cacheprovider` (for pytest), and worktree `PYTHONPATH` (`$PWD\labs\gaslab;$PWD\labs\comlab;$PWD\apps\wired;$PWD\labs\obdlab;$PWD\labs\dtclab;$PWD\labs\dnalab;$PWD\labs\vinlab;$PWD\labs\symptomlab` for steps 1, 2, 3, 6; `$PWD\harness;$PWD\labs\gaslab` for step 4).
1. First action (`git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD`), UTC start clock, preconditions check, worktree `PYTHONPATH` import check, P7 derivation/verdict probe on `BASE`, and baseline `apps/wired` suite (P3 before).
2. `git apply --include=apps/wired/tests/test_t_aud_1061_mw009_combustion_lambda.py` from `C:/4DApp/recheck/scratch/T-AUD-1061_rehearsal.patch` + pytest on `BASE` + R6 only (SC2 red gate).
3. `git apply --include=<R1-R4 and R5 shim>` from `C:/4DApp/recheck/scratch/T-AUD-1061_rehearsal.patch` + pytest on R6 with `mechanical_wear.json` at `BASE` (R6 mutant check).
4. `git apply --include=labs/comlab/registry/rules/mechanical_wear.json` from `C:/4DApp/recheck/scratch/T-AUD-1061_rehearsal.patch` + pytest on R6 (`3 passed`).
5. Static checks (`py_compile`, `ruff check`, `ruff check --select S`, `pyright`, `git grep -n "lambda_combustion" labs apps`) and Python hunk comparison of all 7 source/test files against `C:/4DApp/recheck/scratch/T-AUD-1061_rehearsal.patch`.
6. Verification step 1 (`labs/gaslab`), step 2 (`labs/comlab` + `git checkout -- labs/comlab/registry/docs/case_library.html`), step 3 (`apps/wired`), step 4 (`harness/tests` fast part + `git checkout --` on the two T-TH reports), step 5 (`C:\Program Files\Git\bin\bash.exe` running `C:/4DApp/recheck/scratch/regfix_T-AUD-1061.sh 5eb8d0fa`), step 6 (`test_t_aud_654_register_sweep.py`) + UTC end clock and elapsed minutes computation.
7. Verification step 7 (`git status --porcelain`).

## Validation evidence
- Worktree import check:
  - `C:\4DApp\.agy\T-AUD-1061\labs\gaslab\gaslab\__init__.py`
  - `C:\4DApp\.agy\T-AUD-1061\labs\comlab\comlab\__init__.py`
  - `C:\4DApp\.agy\T-AUD-1061\apps\wired\wired\__init__.py`
- Baseline on `HEAD` (`6da8734e`, code identical to `5eb8d0fa`):
  - `apps/wired`: `346 passed in 80.10s (0:01:20)` (P3 before)
  - P7 on `BASE`: `lambda_chem = 0.96993`, `lambda_combustion = 0.99810`; `load_case("MW-009")` → `MW-009`, O2-0 case → `MW-008`
- SC2 red gate (`BASE` + R6 only):
  - `FAILED tests/test_t_aud_1061_mw009_combustion_lambda.py::test_o2_zero_turbo_seal_routes_mw009` (`AssertionError: assert 'MW-008' == 'MW-009'`)
  - `FAILED tests/test_t_aud_1061_mw009_combustion_lambda.py::test_payload_carries_combustion_lambda` (`AttributeError: 'GasLabPayload' object has no attribute 'lambda_combustion'`)
  - `FAILED tests/test_t_aud_1061_mw009_combustion_lambda.py::test_shim_falls_back_to_lambda_chem` (`AssertionError: assert None == 0.998`)
  - `3 failed in 1.29s`
- R6 mutant check (`mechanical_wear.json` at `BASE`, R1–R4 + R5 shim applied):
  - `FAILED tests/test_t_aud_1061_mw009_combustion_lambda.py::test_o2_zero_turbo_seal_routes_mw009` (`AssertionError: assert 'MW-008' == 'MW-009'`)
  - `1 failed, 2 passed in 1.17s`
- Reference patch diff check (7 source/test files): `checked 7 files, mismatches=0`
- Static checks: `py_compile` exit 0; `ruff check` `All checks passed!`; `ruff check --select S` `All checks passed!`; `pyright` 0 errors on all touched lines (pre-existing errors only on untouched lines of `composition.py` and `integration_shim.py`).
- Verification steps 1–6 after R1–R6:
  - Step 1 (`labs/gaslab`): `699 passed, 1 skipped, 5 deselected in 36.45s` (`STEP1_RC=0`)
  - Step 2 (`labs/comlab`): `1374 passed, 5 skipped in 14.09s` (`STEP2_RC=0 RESTORE_RC=0`)
  - Step 3 (`apps/wired`): `349 passed in 90.77s (0:01:30)` (`STEP3_RC=0`)
  - Step 4 (`harness/tests` fast part): `60 passed, 1 skipped, 2 deselected in 84.26s (0:01:24)` (`STEP4_RC=0 RESTORE_RC=0`)
  - Step 5 (`regfix_T-AUD-1061.sh 5eb8d0fa`, `STEP5_RC=0`):
    - `RESYNC gaslab-code base=5eb8d0fa moved 1 changed 0 gone 0 claims re-keyed 1 crosscheck rows 1`
    - `RESYNC comlab-code base=5eb8d0fa moved 115 changed 0 gone 0 claims re-keyed 96 crosscheck rows 61`
    - `RESYNC rest-code base=5eb8d0fa moved 10 changed 0 gone 0 claims re-keyed 7 crosscheck rows 5`
    - `ADD comlab K3863 labs/comlab/comlab/schemas/ingestion.py 205 default=None, ge=0.5, le=2.5  # wiki: 02_lab_input_contract.`
    - `ADD gaslab K0238 labs/gaslab/gaslab/contracts.py 227 default=None, ge=0.5, le=2.5`
    - `ADD gaslab K0239 labs/gaslab/gaslab/process.py 68 lambda_comb = min(max(lambda_combustion(reading), 0.5), 2.5)`
    - `OK facts: 2225 facts, 4027 claims; domain code claims 964 each in one fact; status CONFIRMED 594, DESIGN_PARAMETER 821, PARTLY 810`
  - Step 6 (`test_t_aud_654_register_sweep.py`): `49 passed in 14.67s` (`STEP6_RC=0`)

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Verification steps 1–6 match P1 (`699 passed, 1 skipped, 5 deselected`), P2 (`1374 passed, 5 skipped`, `case_library.html` restored), P3 after (`349 passed`), P4 (`60 passed, 1 skipped, 2 deselected`, two T-TH reports restored), P5 (`gaslab-code moved 1`, `comlab-code moved 115`, `rest-code moved 10`, all `changed 0 gone 0`, 3 `ADD` lines, `OK facts`), and P6 (`49 passed`). Step 7 (`git status --porcelain`) lists only the 20 write-scope paths (uncommitted per lane rule). |
| 2 | MET | On `BASE` + R6 only, `test_o2_zero_turbo_seal_routes_mw009` failed with `AssertionError: assert 'MW-008' == 'MW-009'` (`3 failed in 1.29s`). On the R6 mutant (`mechanical_wear.json` at `BASE`, R1–R4 + R5 shim applied), `test_o2_zero_turbo_seal_routes_mw009` failed with `AssertionError: assert 'MW-008' == 'MW-009'` while (b) and (c) passed (`1 failed, 2 passed in 1.17s`). |
| 3 | NOT RUN | Skipped per `T-AUD-1061.go.txt` lane rule ("Success criterion 3 (git apply -R --check) is Cowork's at review: skip it"). All 7 source/test diffs were verified byte-for-byte from `@@` onward against `C:/4DApp/recheck/scratch/T-AUD-1061_rehearsal.patch` (`checked 7 files, mismatches=0`). |
| 4 | MET | Only the 20 paths in `### Files to touch ###` are modified or created in the worktree (no commits made in this lane; Cowork commits at promote). |

## Decisions the task did not specify
- Invoked `C:\Program Files\Git\bin\bash.exe` with `/c/4DApp/.venv/Scripts:/usr/bin` prepended on `PATH` for Verification step 5 because bare `bash` on Windows `PATH` resolves to WSL (`C:\Windows\system32\bash.exe`) instead of Git Bash (`pwd -W`).
- Per `T-AUD-1061.go.txt` lane overrides: ran in worktree `agy/T-AUD-1061` with `BASE=5eb8d0fa` (below docs-only `HEAD=6da8734e`), set worktree `PYTHONPATH`, skipped commits / SC3 / RESULT git branch+log paste, and used the allowed `git checkout --` restores in steps 2 and 4.

## Pre-existing changes preserved
None; worktree started clean at `6da8734e`.

## Rollback
Cowork promotes or discards the uncommitted changes in this worktree (`agy/T-AUD-1061`). To discard locally: `git restore -- <17 modified paths>` and remove the 3 created files (`apps/wired/tests/test_t_aud_1061_mw009_combustion_lambda.py`, `apps/wired/audit_tasks/progress_notes/T-AUD-1061.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-1061.md`).

## Remaining risks or uncertainties
- `apps/wired/wired/composition.py` (7 lines) and `labs/comlab/registry/integration_shim.py` (1 line) carry pre-existing `pyright` errors on untouched lines; none are introduced by this task.
- The `resync_register.py` identical-line defect in `ingestion.py` remains tracked separately under `T-AUD-1066` (out of scope here; handled in step 5 by `regfix_T-AUD-1061.sh`).
