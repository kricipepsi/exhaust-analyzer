# Result

## Status
completed

## Summary
Deleted the retired v1 registry file `labs/comlab/comlab/config/global_fault_registry.json` (R1) and removed or trimmed all 13 test reads of it across COMLab and wired tests (R2-R3). Verification step 1 prints `LEFT 0` and step 3 prints `All checks passed!`.

## Files changed
- `labs/comlab/comlab/config/global_fault_registry.json` (deleted via `rm`)
- `labs/comlab/tests/conftest.py` (modified: removed `registry_path` fixture)
- `labs/comlab/tests/unit/test_fault_atlas_router.py` (modified: removed `TestModernFamiliesAbsentInScope`)
- `labs/comlab/tests/e2e/test_kg_registry_consistency.py` (modified: removed `test_all_registry_gas_lab_states_are_valid_chemical_signatures`)
- `labs/comlab/tests/test_t_aud_116_dead_cat_o2_gate.py` (modified: removed `_cf004_registry`, `test_cf004_downstream_o2_gate_is_mirror_band`, and `ui` part of `test_cf004_texts_say_mirror_not_flat`)
- `labs/comlab/tests/unit/test_t_coma_31_config_text_encoding.py` (modified: dropped `global_fault_registry.json` from `FILES`, docstring, and count `15 -> 14`)
- `labs/comlab/tests/unit/test_t_aud_24c_misfire_range.py` (modified: dropped `global_fault_registry.json` from `_MISFIRE_RULE_FILES` and count `15 -> 7`)
- `labs/comlab/tests/test_t_aud_95_g14_align.py` (modified: removed `global_fault_registry.json` assert)
- `apps/wired/tests/test_t_aud_61_o2_voltage_thresholds.py` (modified: dropped `global_fault_registry.json` from `texts`, count `4 -> 2`, updated docstring)
- `labs/comlab/tests/test_t_aud_87_cranking_co2_text.py` (modified: dropped `global_fault_registry.json` from `texts`, count `4 -> 2`)
- `labs/comlab/tests/test_t_aud_71_dead_cat_gas_texts.py` (modified: dropped `reg`/`ui` from `_cf004_texts` and `test_cf004_texts_use_gaslab_dead_cat_thresholds`)
- `apps/wired/audit_tasks/progress_notes/T-AUD-171.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-171.md` (created)
- `C:/4DApp/recheck/T-AUD-171/after.json` (created)

## Commands executed
- `git branch --show-current && git status --porcelain` + file presence check
- Preconditions check on all 14 required paths
- `C:/4DApp/.venv/Scripts/python.exe -I C:/4DApp/recheck/T-AUD-171/file_check.py` (before and after)
- `pytest -p no:cacheprovider -q` on `labs/comlab/tests`, `apps/wired/tests`, and `apps/ui` (before and after)
- `C:/4DApp/.venv-loop/Scripts/ruff.exe check --no-cache` on all 10 edited Python test files
- `C:/4DApp/.venv/Scripts/python.exe C:/4DApp/recheck/T-COMA-6/verdicts.py` -> `C:/4DApp/recheck/T-AUD-171/after.json`
- `C:/4DApp/.venv/Scripts/python.exe -I C:/4DApp/recheck/T-AUD-148/corpus_delta.py C:/4DApp/recheck/T-AUD-171/after.json`

## Validation evidence
- Step 1 before: `LEFT 14`
- Step 1 after: `LEFT 0`
- Step 2 before: `460 passed in 10.50s` (comlab), `193 passed in 11.25s` (wired), `79 passed in 7.86s` (ui)
- Step 2 after: `454 passed in 10.63s` (comlab), `193 passed in 10.72s` (wired), `79 passed in 7.01s` (ui)
- Step 3 after: `All checks passed!`
- Step 4 after: `changed 0 of 314`, `family accuracy 223 of 314 (before 223)`, `gained 0 lost 0`

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Step 1 printed `LEFT 0` (after `LEFT 14` before edits). |
| 2 | MET | Step 2 printed `454 passed in 10.63s` (comlab), `193 passed in 10.72s` (wired), `79 passed in 7.01s` (ui), with no `failed`, `error`, or `skipped`. |
| 3 | MET | Step 3 printed `All checks passed!`. |
| 4 | MET | Step 4 printed `changed 0 of 314`, `family accuracy 223 of 314 (before 223)`, and `gained 0 lost 0`. |

## Decisions the task did not specify
- In `apps/wired/tests/test_t_aud_61_o2_voltage_thresholds.py`, replaced `the ERR-SF-002 user texts` with `the KG SF-002 text` while keeping the rest of the docstring sentence (`and the SF-003 description state the same 0.85 V as the gate.`).
- Used UTF-8 without BOM when writing `C:/4DApp/recheck/T-AUD-171/after.json` from PowerShell so `corpus_delta.py` (`json.load`) parses it cleanly.

## Pre-existing changes preserved
None (`git status --porcelain` was clean at start).

## Rollback
Run `git restore` on the modified/deleted paths in the worktree (or discard the worktree); no commits were made per lane rules.

## Remaining risks or uncertainties
Per lane rules, Python editable imports in this worktree resolve to `C:\4DApp\repo`; Cowork will re-run steps 2 and 4 after promoting the worktree edits.
