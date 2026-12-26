# Result

## Status
blocked

## Summary
Implemented R1/R2 in `labs/comlab/registry/integration_shim.py` (`_OVERHEAT_DEFINITIVE_C = 115.0`, `_health_contradicted`, `_open_signs` reusing `_c3_ef_gates(obs)` without repeating rule IDs so `test_t_aud_1116` passes), added `labs/comlab/registry/tests/test_t_aud_1132_own_fault_state.py` (Red gate `8 failed, 4 passed` on `BASE`, `12 passed` after), and ran Verification step 5 once cleanly (`gone 0` on all 3 registers).

**Blocked (hard `CONTRADICTION`):** R1 requires `ect_c > 115.0` to withhold `NF-001` via `_health_contradicted`, which breaks existing PIN test `labs/comlab/registry/tests/test_t_aud_1130_c9_needs_own_gates.py::test_c9_ect_just_below_gate_boosts` (`assert _score_rule(nf001, _obs({"ect_c": 119.0})) == pytest.approx(1.0)`). That test is outside `### Files to touch ###`, so P3 (`labs/comlab` no `failed`) cannot pass without updating that test or revising R1.

**Soft finding (B137):** Verification step 6 flags only the newly added constant `MISSING labs/comlab/registry/integration_shim.py:236 _OVERHEAT_DEFINITIVE_C: float = 115.0` / `COVERAGE GAP code/comlab missing 1`, authorised as a soft finding for Cowork to register after promote.

Blocker record: `apps/wired/audit_tasks/progress_notes/T-AUD-1132.blocker.json`.

## Files changed
- `labs/comlab/registry/integration_shim.py` (modified: `_OVERHEAT_DEFINITIVE_C`, `_health_contradicted`, `_open_signs`)
- `labs/comlab/registry/tests/test_t_aud_1132_own_fault_state.py` (created: 12 tests)
- `apps/wired/audit_tasks/codeaudit/candidates_comlab.csv` (modified by Verification step 5)
- `apps/wired/audit_tasks/codeaudit/claims_comlab.csv` (modified by Verification step 5)
- `apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv` (modified by Verification step 5)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1132.md` (created)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1132.blocker.json` (created, header-authorised)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1132.md` (created)

*(Lane override: no `git commit`, `git switch`, `git checkout`, or `git push` run; branch/log paste skipped.)*

## Commands executed
- Baseline: clock (`2026-12-26T01:44:10Z`), `git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD` (`6c7a72eb`), preconditions check, `registry.__file__` import check, `probe.py <worktree> r1132 healthy` (P1 before).
- Red gate on `BASE`: `pytest -p no:cacheprovider -q --tb=line registry/tests/test_t_aud_1132_own_fault_state.py` from `labs/comlab`.
- Inner loop: `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`, line-length check (`> 120`).
- Verification steps 1–9 (steps 1, 2, 5, 6, 7, 9 re-run after the AST-safe `_open_signs` fix; CSVs restored via `git restore` before the final single Step 5 run; `case_library.html` restored via `git restore` after every Step 2 run).
- Blocker validation: `validate_blocker_record.py apps/wired/audit_tasks/progress_notes/T-AUD-1132.blocker.json` with `FOURDAPP_REPO=<worktree>`.

## Validation evidence
- **Step 1 (`test_t_aud_1132_own_fault_state.py`):** Red gate on `BASE`: `8 failed, 4 passed in 0.39s`. After: `12 passed in 0.40s` (exit `0`).
- **Step 2 (`labs/comlab` + `case_library.html` restored):** `1 failed, 1686 passed, 5 skipped in 10.12s` (exit `1`). Sole failure: `registry/tests/test_t_aud_1130_c9_needs_own_gates.py::test_c9_ect_just_below_gate_boosts` (`assert None == 1.0 ± 1.0e-06`).
- **Step 3 (`apps/wired`):** `393 passed in 81.58s (0:01:21)` (exit `0`). *(Ran before the AST-safe `_open_signs` refactor; behavior unchanged.)*
- **Step 4 (`apps/wired/v7/run_suite.py`):** `Accuracy Cases: 128/270 passed (47.41%)` (exit `0`). *(Same note as Step 3.)*
- **Step 5 (`resync_register.py --base 6c7a72eb7a66b318916c76615b678cc3f0c632cf --apply`):**
  - `RESYNC gaslab-code base=6c7a72eb7a66b318916c76615b678cc3f0c632cf moved 0 changed 0 gone 0 claims re-keyed 0 crosscheck rows 0`
  - `RESYNC comlab-code base=6c7a72eb7a66b318916c76615b678cc3f0c632cf moved 69 changed 0 gone 0 claims re-keyed 58 crosscheck rows 41`
  - `RESYNC rest-code base=6c7a72eb7a66b318916c76615b678cc3f0c632cf moved 0 changed 0 gone 0 claims re-keyed 0 crosscheck rows 0`
- **Step 6 (`test_t_aud_654_register_sweep.py`):** `1 failed, 48 passed in 9.62s` (exit `1`). Only `MISSING labs/comlab/registry/integration_shim.py:236 _OVERHEAT_DEFINITIVE_C: float = 115.0` / `COVERAGE GAP code/comlab missing 1` (soft finding under Exception B137).
- **Step 7 (`git status --porcelain`):** Only paths in `### Files to touch ###` plus `T-AUD-1132.blocker.json` (and this RESULT file).
- **Step 8 (`apps/ui`):** `210 passed in 32.35s` (exit `0`). *(Same note as Step 3.)*
- **Step 9 (`probe.py <worktree> r1132 healthy`):**
  - Base: `healthy`, `r1132a`, `r1132b`, `r1132c`, `r1132d` all `NF-001 0.93 banner=success`.
  - After:
    - `healthy                        NF-001          0.93      banner=success | No fault found: clean combustion`
    - `r1132a                         OV-001          0.85      banner=warning | Overheating: thermostat stuck closed`
    - `r1132b                         EF-001          0.90      banner=warning | ECU adding maximum fuel, but the gas reading is not lean`
    - `r1132c                         NF-001          0.93      banner=success | No fault found: clean combustion`
    - `r1132d                         EF-002          0.90      banner=warning | ECU removing maximum fuel, but the gas reading is not rich`
- **Inner loop:** `py_compile` exit `0`; `ruff check` `All checks passed!`; `ruff --select S` `All checks passed!` on shim (12 `S101` asserts in test file); `pyright` 0 new errors (1 pre-existing error at `integration_shim.py:1395`); 0 lines `> 120` chars.

## Criteria
| # | Criterion | Status | Evidence |
|---|---|---|---|
| 1 | Every Verification step prints the after-state it names | NOT MET | Step 2 fails on `test_t_aud_1130_c9_needs_own_gates.py::test_c9_ect_just_below_gate_boosts` (`1 failed, 1686 passed, 5 skipped`); Step 6 is B137 soft finding (`_OVERHEAT_DEFINITIVE_C: float = 115.0`); Steps 1, 3, 4, 5, 7, 8, 9 pass |
| 2 | NEW cases of the R-test file fail on `BASE` and pass after; PIN cases pass on both | MET | `test_t_aud_1132_own_fault_state.py`: `8 failed, 4 passed` on `BASE` (note: `bidir_fail_11_5` router check already passed on `BASE` via T-AUD-1127 `< 12.0 V`, while its `_open_signs` check failed on `BASE`); `12 passed` after |
| 3 | This row's commits touch only paths named in `### Files to touch ###` | MET (pending Cowork commit) | `git status --porcelain` shows only `### Files to touch ###` paths plus header-authorised `T-AUD-1132.blocker.json` |

## Decisions the task did not specify
- **Avoiding rule-ID duplication in `_open_signs`:** Used `zip(_c3_ef_gates(obs).values(), ef_signs, strict=True)` so `test_t_aud_1116_shim_conditions_named.py` passes without modifying `labs/comlab/registry/rules/ecu_fault.json`.
- **Keeping `_translate_to_output`'s `else:` branch untouched:** On `route_case()` / `probe.py`, `OV-001` (`0.85`), `EF-001` (`0.90`), `EF-002` (`0.90`), and `EF-003` (`0.85`) win once `NF-001` steps back, so `_translate_to_output` ignores `open_signs` and renders each rule's `display_name`. We did not modify that branch (unruled by R1); R2 wording is verified via `_open_signs` and `_translate_to_output(None, ...)`, matching `test_t_aud_1259_open_sign_named.py`.
- **Did not edit `test_t_aud_1130_c9_needs_own_gates.py`:** Outside `### Files to touch ###`; recorded as a hard `CONTRADICTION` blocker for Cowork.
- **Did not hand-edit comlab register CSVs:** Recorded the B137 coverage gap on `_OVERHEAT_DEFINITIVE_C: float = 115.0` as a soft finding for Cowork after promote.
- **Note on `BASE`:** Pinned table mentions `c5930e09`; worktree `BASE` is `6c7a72eb`.

## Pre-existing changes preserved
Worktree was clean at start (`git status --porcelain` empty). No pre-existing modifications existed.

## Rollback
No commits were made (Cowork promotes). To discard all changes in this worktree: restore `labs/comlab/registry/integration_shim.py` and the three `apps/wired/audit_tasks/codeaudit/*_comlab.csv` files via `git restore`, and remove the untracked test, progress note, blocker JSON, and RESULT files.

## Remaining risks or uncertainties
- Cowork must decide whether to update `labs/comlab/registry/tests/test_t_aud_1130_c9_needs_own_gates.py::test_c9_ect_just_below_gate_boosts` (e.g., to `115.0 C` or remove the assumption that `119.0 C` boosts `NF-001`) or revise R1's ECT cutoff.
- Cowork must register `_OVERHEAT_DEFINITIVE_C: float = 115.0` (`integration_shim.py:236`) in the `comlab-code` register after promote (B137).
- On full `route_case()` / `probe.py`, the winning rules (`OV-001`, `EF-001`, `EF-002`, `EF-003`) display their rule `display_name` rather than the `_open_signs` R2 wording because `_translate_to_output` only consumes `open_signs` when `winner is None`.
- Steps 3, 4, and 8 ran prior to the AST-safe `_open_signs` refactor (`zip(..., strict=True)`); behavior of `_open_signs` is identical, and Steps 1, 2, 5, 6, 7, 9 were re-run after that edit.
