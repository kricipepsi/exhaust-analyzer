# Result

## Status
completed

## Summary
Moved the two COMLab tests that import `apps/wired` (`v7`, `wired`, `fl_tasks`) out of `labs/comlab/tests/unit/` into `apps/wired/tests/` via `git mv`, fixing only their repo-root depth (`parents[4]` -> `parents[3]`) and COMLab test-helper loading path while keeping all assertions unchanged. Lab isolation probe `R0-2.py` dropped from `violations: 4` (exit 1) to `violations: 0` (exit 0); `labs/comlab` dropped by 4 tests (`1091 -> 1087 passed, 5 skipped`) and `apps/wired` rose by 4 tests (`212 -> 216 passed`).

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-13T22:49:42Z | 2026-12-13T22:52:42Z | 3.0 | ABSENT |

## Files changed
- `labs/comlab/tests/unit/test_tunable_reweight.py` -> `apps/wired/tests/test_tunable_reweight.py` (`git mv`; updated `WORKSPACE_ROOT` from `parents[4]` to `parents[3]`)
- `labs/comlab/tests/unit/test_abstain_margin_002.py` -> `apps/wired/tests/test_abstain_margin_002.py` (`git mv`; updated `WORKSPACE_ROOT` from `parents[4]` to `parents[3]` and loaded COMLab test helpers by repo-root path per R2)
- `apps/wired/audit_tasks/progress_notes/T-AUD-724.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-724.md` (created)

## Commands executed
1. Baseline & Preconditions:
   - `git status --porcelain`, `git branch --show-current` (`agy/T-AUD-724`), `git rev-parse --short HEAD` (`f4b8ee25`)
   - Preconditions file check (`checked`)
   - `C:/4DApp/.venv/Scripts/python.exe -X utf8 -B audit/recheck_20261213/probes_D3_R0/R0-2.py` (baseline: `violations: 4`, `isolation.py exit 1`)
   - Baseline `labs/comlab`: `pytest -p no:cacheprovider -q registry tests` (`1091 passed, 5 skipped in 10.25s`) + `git restore labs/comlab/registry/docs/case_library.html`
   - Baseline `apps/wired`: `pytest -p no:cacheprovider -q` (`212 passed in 8.59s`)
2. Moves:
   - `git mv labs/comlab/tests/unit/test_tunable_reweight.py apps/wired/tests/test_tunable_reweight.py`
   - `git mv labs/comlab/tests/unit/test_abstain_margin_002.py apps/wired/tests/test_abstain_margin_002.py`
3. Inner-loop checks:
   - `C:/4DApp/.venv/Scripts/python.exe -m py_compile apps/wired/tests/test_tunable_reweight.py apps/wired/tests/test_abstain_margin_002.py` (exit 0)
   - `py -m ruff check apps/wired/tests/test_abstain_margin_002.py` (`All checks passed!`, exit 0)
   - `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe apps/wired/tests/test_tunable_reweight.py apps/wired/tests/test_abstain_margin_002.py` (`0 errors, 0 warnings, 0 informations`, exit 0)
   - `cd apps/wired && C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -v tests/test_tunable_reweight.py tests/test_abstain_margin_002.py` (`4 passed in 1.64s`)
4. Verification steps 1-4:
   - Step 1: `C:/4DApp/.venv/Scripts/python.exe -X utf8 -B audit/recheck_20261213/probes_D3_R0/R0-2.py` -> `violations: 0`, `isolation.py exit 0`
   - Step 2: `cd labs/comlab && C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q registry tests` + `git restore labs/comlab/registry/docs/case_library.html` -> `1087 passed, 5 skipped in 8.01s`
   - Step 3: `cd apps/wired && C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q` -> `216 passed in 9.54s`
   - Step 4: `git diff HEAD --stat` and `git status --porcelain`

## Validation evidence
- **Previous decisive failure absent:** All 4 baseline P0 violations (`test_abstain_margin_002.py:19`, `test_tunable_reweight.py:23-25`) are gone; `R0-2.py` prints `violations: 0` and `isolation.py exit 0`.
- **Moved tests (4 total, all passing in `apps/wired/tests/`):**
  - `tests/test_tunable_reweight.py::test_tunable_reweight_recovered_cases` (PASSED)
  - `tests/test_tunable_reweight.py::test_tunable_reweight_neighbour_cases` (PASSED)
  - `tests/test_abstain_margin_002.py::test_v2_family_aware_margin_002_boundary` (PASSED)
  - `tests/test_abstain_margin_002.py::test_scoreboard_top3_family_count_ignores_abstain_flag` (PASSED)
- **Suite counts:**
  - `labs/comlab`: `1091 passed, 5 skipped` -> `1087 passed, 5 skipped` (`-4`)
  - `apps/wired`: `212 passed` -> `216 passed` (`+4`)

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Verification Step 1 (`R0-2.py`) prints `violations: 0` (`isolation.py exit 0`). |
| 2 | MET | Verification Step 2 (`labs/comlab`): `1087 passed, 5 skipped in 8.01s` (`-4` from base `1091`); Verification Step 3 (`apps/wired`): `216 passed in 9.54s` (`+4` from base `212`); all 4 moved tests named above. |
| 3 | MET | `git diff HEAD --stat` and `git status --porcelain` list only paths authorised in `### Files to touch ###`. |

## Decisions the task did not specify
1. **R2 COMLab test-helper import mechanism in `apps/wired/tests/test_abstain_margin_002.py`:** Because pytest in `apps/wired` populates `sys.modules["tests"]` with `apps/wired/tests`, importing `tests.unit.test_abstain_family_margin` directly raises `ModuleNotFoundError`. Per R2, `_load_comlab_test_helpers()` loads `WORKSPACE_ROOT / "labs/comlab/tests/unit/test_fault_atlas_router.py"` and `WORKSPACE_ROOT / "labs/comlab/tests/unit/test_abstain_family_margin.py"` via `importlib.util.spec_from_file_location`, temporarily exposing `labs/comlab` on `sys.path` while clearing/restoring `sys.modules["tests*"]` in a `finally:` block so no other `apps/wired` test module is affected.
2. **Base `labs/comlab` count:** Measured base on `f4b8ee25` was `1091 passed, 5 skipped` (vs the spec's parenthetical `1093 passed, 5 skipped`); verified exact `-4` / `+4` conservation (`1091 -> 1087`, `212 -> 216`).
3. **Pre-existing lint warnings in `test_tunable_reweight.py`:** Left untouched lines' pre-existing `I001`/`W293` warnings alone to keep the diff strictly minimal per R1.

## Pre-existing changes preserved
None (worktree started clean at `f4b8ee25`).

## Rollback
In this worktree (before Cowork commits), restore with `git reset --hard HEAD` and remove the two untracked files `apps/wired/audit_tasks/progress_notes/T-AUD-724.md` and `apps/wired/audit_tasks/results/RESULT_T-AUD-724.md`.

## Remaining risks or uncertainties
None.
