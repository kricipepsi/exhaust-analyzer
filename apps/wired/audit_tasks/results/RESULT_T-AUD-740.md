# Result

## Status
completed

## Summary
Added `labs/gaslab/tests/unit/test_t_aud_740_mutants.py` with 5 unit tests killing both surviving GASLab mutants from `FINDINGS_BASELINE_20261213.md` (`F-P4-3` and `F-P4-4`):
- `test_f_p4_3_has_weak_delta_requires_both_operands` (2 parametrized cases: `idle_weak_only`, `high_working_only`) kills the `and -> or` mutant on `has_weak_delta` in `labs/gaslab/gaslab/resolution.py`, plus `test_f_p4_3_has_weak_delta_keeps_candidate_when_both_operands_true` as a positive control.
- `test_f_p4_4_collision_triangle_arm_returns_rich_misfire_with_low_hc` (2 parametrized cases: `sum_15_0_low_hc`, `sum_16_0_edge_hc_100`) kills the deleted `volumetric_sum <= 16.0` arm mutant in `labs/gaslab/gaslab/rule_engine.py` by supplying `hc <= 100` inside the 14–16 % triangle band so deleting the arm falls through to `EXHAUST_AIR_LEAK`.

No production code under `labs/gaslab/gaslab/` was modified (R3), and no existing test needed modification.

## Files changed
- `labs/gaslab/tests/unit/test_t_aud_740_mutants.py` (CREATED)
- `apps/wired/audit_tasks/progress_notes/T-AUD-740.md` (CREATED)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-740.md` (CREATED)

## Commands executed
1. First action & preconditions:
   - `git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD` (`agy/T-AUD-740`, `e03bc7b6`)
   - Existence check for `labs/gaslab/gaslab/resolution.py`, `labs/gaslab/gaslab/rule_engine.py`, `audit/recheck_20261213/probes_P1-P5/F-P4-3.py`, `audit/recheck_20261213/probes_P1-P5/F-P4-4.py` (`checked`)
2. Baseline probes:
   - `PYTHONUTF8=1 C:/4DApp/.venv/Scripts/python.exe -X utf8 -I -B audit/recheck_20261213/probes_P1-P5/F-P4-3.py`
   - `PYTHONUTF8=1 C:/4DApp/.venv/Scripts/python.exe -X utf8 -I -B audit/recheck_20261213/probes_P1-P5/F-P4-4.py`
3. Inner loop:
   - `C:/4DApp/.venv/Scripts/python.exe -m py_compile labs/gaslab/tests/unit/test_t_aud_740_mutants.py`
   - `py -m ruff check labs/gaslab/tests/unit/test_t_aud_740_mutants.py`
   - `py -m ruff check --select S --ignore S101 labs/gaslab/tests/unit/test_t_aud_740_mutants.py`
   - `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe labs/gaslab/tests/unit/test_t_aud_740_mutants.py`
   - `(cd labs/gaslab && PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -x -q tests/unit/test_t_aud_740_mutants.py)`
4. Verification steps 1–4:
   - Step 1: `PYTHONUTF8=1 C:/4DApp/.venv/Scripts/python.exe -X utf8 -I -B audit/recheck_20261213/probes_P1-P5/F-P4-3.py`
   - Step 2: `PYTHONUTF8=1 C:/4DApp/.venv/Scripts/python.exe -X utf8 -I -B audit/recheck_20261213/probes_P1-P5/F-P4-4.py`
   - Step 3: `(cd labs/gaslab && PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q)`
   - Step 4: `git diff HEAD --stat` and `git status --porcelain`

## Validation evidence
- Baseline (before new tests):
  - `F-P4-3.py`: `ORIGINAL copy: 314 passed, 1 skipped, 4 deselected in 12.47s | MUTANT F-P4-3: 314 passed, 1 skipped, 4 deselected in 12.71s | failing only under the mutant: 0 {} []`
  - `F-P4-4.py`: `ORIGINAL copy: 314 passed, 1 skipped, 4 deselected in 12.97s | MUTANT F-P4-4: 314 passed, 1 skipped, 4 deselected in 12.08s | failing only under the mutant: 0 {} []`
- After adding `labs/gaslab/tests/unit/test_t_aud_740_mutants.py`:
  - Step 1 (`F-P4-3.py`): `ORIGINAL copy: 319 passed, 1 skipped, 4 deselected in 12.51s | MUTANT F-P4-3: 2 failed, 317 passed, 1 skipped, 4 deselected in 12.67s | failing only under the mutant: 2 {'AssertionError': 2} ['tests/unit/test_t_aud_740_mutants.py::test_f_p4_3_has_weak_delta_requires_both_operands[high_working_only]', 'tests/unit/test_t_aud_740_mutants.py::test_f_p4_3_has_weak_delta_requires_both_operands[idle_weak_only]']`
  - Step 2 (`F-P4-4.py`): `ORIGINAL copy: 319 passed, 1 skipped, 4 deselected in 13.64s | MUTANT F-P4-4: 2 failed, 317 passed, 1 skipped, 4 deselected in 12.44s | failing only under the mutant: 2 {'AssertionError': 2} ['tests/unit/test_t_aud_740_mutants.py::test_f_p4_4_collision_triangle_arm_returns_rich_misfire_with_low_hc[sum_15_0_low_hc]', 'tests/unit/test_t_aud_740_mutants.py::test_f_p4_4_collision_triangle_arm_returns_rich_misfire_with_low_hc[sum_16_0_edge_hc_100]']`
  - Step 3 (`labs/gaslab` pytest): `319 passed, 1 skipped, 4 deselected in 12.14s`
  - Static checks: `py_compile` exit 0, `ruff check` 0 issues, `ruff check --select S --ignore S101` 0 issues, `pyright` 0 errors / 0 warnings.

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | `F-P4-3.py` reports `failing only under the mutant: 2` naming `tests/unit/test_t_aud_740_mutants.py::test_f_p4_3_has_weak_delta_requires_both_operands[...]`; `F-P4-4.py` reports `failing only under the mutant: 2` naming `tests/unit/test_t_aud_740_mutants.py::test_f_p4_4_collision_triangle_arm_returns_rich_misfire_with_low_hc[...]`. |
| 2 | MET | `labs/gaslab` pytest reports `319 passed, 1 skipped, 4 deselected in 12.14s` (314 base + 5 new tests, 0 failed, 0 errors). |
| 3 | MET | `git diff HEAD --stat` (empty — all 3 files are newly created) and `git status --porcelain` list only the 3 paths in `### Files to touch ###`. |

## Decisions the task did not specify
- Parametrized F-P4-3 over both asymmetric operand combinations (`idle_weak_only`, `high_working_only`) and added a positive-control test (`both_operands_true`), so either single-operand regression is caught while confirming the `and` path still retains `CATALYST_NOT_LIGHTING_OFF`.
- Parametrized F-P4-4 over both an interior sum (`15.0`, `hc=80`) and the boundary (`16.0`, `hc=100`) with `hc <= 100`, because existing tests in `test_t_gasa_2_collision_validity.py` used `hc >= 300` and therefore fell through to the same `RICH_MISFIRE` return when the arm was deleted.

## Pre-existing changes preserved
None; worktree started clean at `e03bc7b6`.

## Rollback
Remove the three untracked files created by this row (`labs/gaslab/tests/unit/test_t_aud_740_mutants.py`, `apps/wired/audit_tasks/progress_notes/T-AUD-740.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-740.md`).

## Remaining risks or uncertainties
None.
