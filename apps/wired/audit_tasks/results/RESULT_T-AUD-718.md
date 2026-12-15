# Result

## Status
completed

## Summary
Resolved all 8 orphan COMLab BDD scenarios in `labs/comlab/docs/COMLab_BDD.md` lines 172–250 (finding F-D2-16):

- **:172 `A rule not targeting the resolved horizon is pruned`** — `retired` (v1 `execute_triage_loop`, `target_horizons`, and `global_fault_registry.json` deleted in T-AUD-163 / T-AUD-171, ADR-0012; missing module `labs/comlab/tests/unit/test_fault_atlas_router_registry_select.py` deleted in T-AUD-148; v2 shim has no horizon-list gate per `labs/comlab/registry/integration_shim.py:165`).
- **:178 `The same request always produces the same verdict`** — `tested test_same_request_run_twice_produces_same_verdict` in `labs/comlab/tests/unit/test_t_aud_718_bdd_orphans.py` (trace key `"twice"`; Feature `*Tests:` line updated to point to `unit/test_t_aud_718_bdd_orphans.py`).
- **:183 `No rule clearing the confidence floor yields no fault`** — `retired` (v1 `MIN_CONFIDENCE_THRESHOLD = 0.70` and `execute_triage_loop` deleted in T-AUD-163 / T-AUD-167 `95123b38` / ADR-0012; missing symbol `MIN_CONFIDENCE_THRESHOLD` and deleted `unit/test_fault_atlas_router_registry_select.py`).
- **:188 `A POA chemistry state injects the POA routing tag`** — `retired` (v1 `execute_triage_loop` `POA_SIGNATURE` → `POA_HISTORY` routing-tag injection deleted in T-AUD-163 `471180d1`; missing v1 triage code path and deleted `unit/test_fault_atlas_router_registry_select.py`).
- **:225 `Every registry fault has a KG node and vice versa`** — `retired` (v1 KG and `global_fault_registry.json` deleted in T-AUD-171 / T-AUD-172 / T-AUD-173, ADR-0012; missing modules `labs/comlab/comlab/core/fault_atlas_kg.py`, `labs/comlab/comlab/config/kg/`, `labs/comlab/tests/unit/test_fault_atlas_kg.py`, `labs/comlab/tests/e2e/test_kg_registry_consistency.py`).
- **:231 `A duplicate fault_id across KG files fails at boot`** — `retired` (v1 KG loader deleted in T-AUD-172 / T-AUD-173, ADR-0012; missing modules `labs/comlab/comlab/core/fault_atlas_kg.py`, `labs/comlab/comlab/config/kg/`, `labs/comlab/tests/unit/test_fault_atlas_kg.py`, `labs/comlab/tests/unit/test_kg_schema.py`).
- **:243 `Runtime runner-ups and editor-curated siblings are merged`** — `retired` (v1 `_merge_differential_siblings` and KG `editor_curated` siblings deleted in T-AUD-163 `471180d1`, T-AUD-170, T-AUD-172, T-AUD-173; missing helper `_merge_differential_siblings` and KG modules `labs/comlab/comlab/core/fault_atlas_kg.py`, `labs/comlab/comlab/config/kg/`).
- **:250 `An editor-curated sibling that did not fire has no score`** — `retired` (v1 KG `editor_curated` siblings and `_merge_differential_siblings` deleted in T-AUD-163 `471180d1`, T-AUD-170, T-AUD-172, T-AUD-173; missing helper `_merge_differential_siblings` and KG modules `labs/comlab/comlab/core/fault_atlas_kg.py`, `labs/comlab/comlab/config/kg/`).

## Files changed
- `labs/comlab/docs/COMLab_BDD.md` (MODIFIED: retired 7 dead v1/KG scenarios; pointed Feature `*Tests:` at `unit/test_t_aud_718_bdd_orphans.py` for scenario :178)
- `labs/comlab/tests/unit/test_t_aud_718_bdd_orphans.py` (CREATED: determinism test for scenario :178)
- `apps/wired/audit_tasks/progress_notes/T-AUD-718.md` (CREATED)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-718.md` (CREATED)

## Commands executed
- Baseline First action & Preconditions: `git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD` (`0af4a30d`), precondition file checks.
- Baseline Step 1: `C:/4DApp/.venv/Scripts/python.exe -X utf8 -I -B audit/scratch/D2/d2_bdd_trace.py comlab` (20 orphans including all 8 in-scope scenarios).
- Static checks: `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on `labs/comlab/tests/unit/test_t_aud_718_bdd_orphans.py`.
- R4 mutation check: mutated `fault_code` assertion in `test_same_request_run_twice_produces_same_verdict`, ran scoped pytest (confirmed `AssertionError: assert 'MF-001' == 'MUTATED_FAULT_CODE'`), restored assertion.
- Verification Step 1: `C:/4DApp/.venv/Scripts/python.exe -X utf8 -I -B audit/scratch/D2/d2_bdd_trace.py comlab`.
- Verification Step 2: `cd labs/comlab && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=<worktree>/labs/comlab C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q registry tests` + `git restore labs/comlab/registry/docs/case_library.html`.
- Verification Step 3: `git status --porcelain` and `git diff HEAD --stat`.

## Validation evidence
- **Step 1 (`d2_bdd_trace.py comlab`)**:
  - Zero `ORPHAN` lines for all 8 in-scope scenarios (:172, :178, :183, :188, :225, :231, :243, :250).
  - `COVERED   COMLab_BDD.md:172 'The same request always produces the same verdict' keys=['twice'] live=1 e.g. unit/test_t_aud_718_bdd_orphans.py:97::test_same_request_run_twice_produces_same_verdict`
  - `scenarios=33 orphans=12` (down from `orphans=20`; only out-of-scope scenarios :58, :64, :98, :130, and :223–:300 [formerly :262–:339] remain).
- **Step 2 (COMLab pytest suite)**:
  - `1101 passed, 5 skipped in 8.22s` (exit code 0; base 1093+ plus new test; 0 failed, 0 errors).
- **Static checks (`test_t_aud_718_bdd_orphans.py`)**:
  - `py_compile`: exit 0
  - `ruff check`: `All checks passed!` (exit 0)
  - `ruff check --select S`: only `S101` (`assert` in pytest test), 0 other findings
  - `pyright`: `0 errors, 0 warnings, 0 informations` (exit 0)

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Verification step 1 prints after-state with 0 `ORPHAN` lines for all 8 in-scope scenarios and `COVERED` for `The same request always produces the same verdict`. |
| 2 | MET | All 8 scenarios are listed under `## Summary` with `tested <test name>` (1) or `retired <reason>` + missing modules (7). |
| 3 | MET | Verification step 2 passes: `1101 passed, 5 skipped in 8.22s` (exit code 0, 0 failed, 0 errors). |
| 4 | MET | `git diff HEAD --stat` and `git status --porcelain` list only the 4 paths in `### Files to touch ###`. |

## Decisions the task did not specify
- Replaced the deleted `unit/test_fault_atlas_router_registry_select.py` reference on `COMLab_BDD.md:169` with `unit/test_t_aud_718_bdd_orphans.py` (while keeping `unit/test_fault_atlas_router.py` and `e2e/test_real_routing.py`) so `d2_bdd_trace.py` reports `COVERED` with no `MISSING_MODULES` for scenario :178.
- Replaced the empty `gherkin` fence under `## Feature: Differential siblings panel` (where both scenarios :243 and :250 were retired) with a single-line retirement note citing T-AUD-163/170/172/173 and `_build_v2_differential_siblings`.

## Pre-existing changes preserved
None (`git status --porcelain` was clean at BASE `0af4a30d`).

## Rollback
In this worktree (no commits made per lane rules):
- `git restore labs/comlab/docs/COMLab_BDD.md`
- Remove untracked files `labs/comlab/tests/unit/test_t_aud_718_bdd_orphans.py`, `apps/wired/audit_tasks/progress_notes/T-AUD-718.md`, and `apps/wired/audit_tasks/results/RESULT_T-AUD-718.md`.

## Remaining risks or uncertainties
None.
