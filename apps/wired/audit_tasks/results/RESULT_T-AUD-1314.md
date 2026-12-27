# Result

## Status
completed

## Summary
Consolidated COMLab's health-withholding checks into `_open_signs` by applying `g2.diff` (R1), making failed Mode $06 detection null-safe via `m.get("state") == "CRITICAL_FAIL"` (R2), adding `pids.get("miles_since_clear") == 0` to the cleared-memory check (R3), updating the 7 known R4.1 test failures (with T-AUD-1314 comments), and adding the four R5 tests in `labs/comlab/registry/tests/test_t_aud_1314_open_signs.py`. All four `1187`/`1238` probe lines flipped from `FAIL` to `PASS`, all suites passed with zero failures, and v7 accuracy stayed `125/270` (`46.30%`).

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-27T20:39:06Z | 2026-12-27T20:45:59Z | 6.9 | ABSENT |

## Files changed
- `labs/comlab/registry/integration_shim.py` (modified: R1 `g2.diff`, R2 `m.get("state") == "CRITICAL_FAIL"`, R3 `or pids.get("miles_since_clear") == 0`)
- `labs/comlab/registry/tests/test_t_aud_1132_own_fault_state.py` (modified: R4.1 deleted `assert shim._health_contradicted(obs) is True` with T-AUD-1314 comment)
- `labs/comlab/registry/tests/test_t_aud_1281_block_test_open_sign.py` (modified: R4.1 deleted `assert nf_pruned[0]["prune_reason"] == "family_gate"` and `test_block_test_positive_strict_bool_and_object_or_dict` with T-AUD-1314 comments, plus unused `SimpleNamespace` import)
- `labs/comlab/registry/tests/test_t_aud_1314_open_signs.py` (created: R5 four tests)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1314.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1314.md` (created)

## Commands executed
- First action & preconditions in `C:/4DApp/.agy/T-AUD-1314`: `git status --porcelain`, `git branch --show-current` (`agy/T-AUD-1314`), `git rev-parse --short HEAD` (`e23cc293`), `git apply -p2 --check` (exit 0), `git apply -p2 --stat` (`1 file changed, 23 insertions(+), 64 deletions(-)`), `DIFF_OK`, `def _health_contradicted` count (`1`).
- Baseline steps 1-5 on `e23cc293` (with `PYTHONDONTWRITEBYTECODE=1` and `PYTHONPATH` pointing to the worktree's lab folders and `apps/wired`).
- `git apply -p2 C:/4DApp/recheck/scratch/simp_comlab_20261226/g2.diff` (exit 0).
- Post-R1-R3 `comlab` pytest (`--tb=short`) to collect R4 failures (`7 failed, 1559 passed, 5 skipped in 11.29s`).
- `py_compile`, `ruff check`, `ruff check --select S`, `pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`, Criterion 3 grep, anti-orphan grep on touched `.py` files.
- Final `### Verification ###` steps 1-6 (with `members_simp.py` given `C:/4DApp/.agy/T-AUD-1314`).
- Elapsed minutes calculation via `C:/4DApp/.venv-loop/Scripts/python.exe`.

## Validation evidence
- **Step 1 (`members_simp.py C:/4DApp/.agy/T-AUD-1314 1187,1238`):**
  - BASE: 4 `FAIL` (`1187` BASIC_NONE/FULL_CITROEN `NF-001 0.93 GREEN`; `1238` BASIC_NONE/FULL_CITROEN `OPTIMAL_HEALTH~ 0.0 | ... | []`).
  - AFTER:
    - `1187 PASS [BASIC_NONE] four failed Mode 06 rows, healthy gas: OPTIMAL_HEALTH~ 0.0 | The readings match no known fault or healthy pattern, but the car reports fail | []`
    - `1187 PASS [FULL_CITROEN] four failed Mode 06 rows, healthy gas: OPTIMAL_HEALTH~ 0.0 | The readings match no known fault or healthy pattern, but the car reports fail | []`
    - `1238 PASS [BASIC_NONE] OL_FAULT, trims 12/13: reason named: OPTIMAL_HEALTH~ 0.0 | The readings match no known fault or healthy pattern, but the car reports fuel | []`
    - `1238 PASS [FULL_CITROEN] OL_FAULT, trims 12/13: reason named: OPTIMAL_HEALTH~ 0.0 | The readings match no known fault or healthy pattern, but the car reports fuel | []`
- **Step 2 (`labs/comlab` pytest):** BASE `1566 passed, 5 skipped in 11.27s`; AFTER `1569 passed, 5 skipped in 11.55s` (`case_library.html` restored).
- **Step 3 (`apps/wired` pytest):** BASE `402 passed in 68.72s (0:01:08)`; AFTER `402 passed in 72.35s (0:01:12)`.
- **Step 4 (`apps/ui` pytest `tests`):** BASE `214 passed in 33.59s`; AFTER `214 passed in 34.23s`.
- **Step 5 (`apps/wired/v7/run_suite.py`):** BASE `Accuracy Cases: 125/270 passed (46.30%)`; AFTER `Accuracy Cases: 125/270 passed (46.30%)`.
- **Step 6 (`git status --porcelain`):**
  - `M labs/comlab/registry/integration_shim.py`
  - `M labs/comlab/registry/tests/test_t_aud_1132_own_fault_state.py`
  - `M labs/comlab/registry/tests/test_t_aud_1281_block_test_open_sign.py`
  - `?? apps/wired/audit_tasks/progress_notes/T-AUD-1314.md`
  - `?? labs/comlab/registry/tests/test_t_aud_1314_open_signs.py`
  (followed by writing this `RESULT_T-AUD-1314.md`).
- **Static checks:** `py_compile` exit 0; `ruff check` `All checks passed!`; `ruff check --select S` 0 findings on `integration_shim.py` (only S101 `assert` in the 3 pytest files); `pyright` 0 errors on all 3 test files, 1 pre-existing error at `integration_shim.py:1465:38` (`reportOperatorIssue`).
- **Anti-orphan:** `block_test_passed` (L351, L739, L1257), `codes_cleared` (L352, L740, L1277), `failed_monitors` (L353, L741, L1275-1276).

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1 (P5): all four `1187`/`1238` lines flipped from `FAIL` to `PASS`. |
| 2 | MET | Steps 2-4 (P2, P3): comlab `1569 passed, 5 skipped`, wired `402 passed`, ui `214 passed`. Step 5 (P4): v7 `Accuracy Cases: 125/270 passed (46.30%)`. |
| 3 | MET | `Select-String -Path labs/comlab/registry/integration_shim.py -Pattern "_health_contradicted|_block_test_positive"` count = `0`. |
| 4 | MET | Every R4 edit follows R4.1 with a `T-AUD-1314` comment; no R4.2 failures occurred; all four R5 tests pass in step 2. |
| 5 | MET | Step 6 `git status --porcelain` shows only paths in `### Files to touch ###`. |

## Decisions the task did not specify
- Removed the now-unused `from types import SimpleNamespace` import in `labs/comlab/registry/tests/test_t_aud_1281_block_test_open_sign.py` after deleting `test_block_test_positive_strict_bool_and_object_or_dict`, so `ruff check` passes cleanly.
- Used `typing.cast(dict[str, object], payload["dtc_lab_output"])` in `labs/comlab/registry/tests/test_t_aud_1314_open_signs.py` so `pyright` reports 0 errors while keeping the copied `_clean_payload` return signature unchanged.

## Pre-existing changes preserved
None (`git status --porcelain` was empty at start).

## Rollback
No commits were made (lane rule). Roll back via `git restore` on the three modified files and removing the three untracked files (`test_t_aud_1314_open_signs.py`, `progress_notes/T-AUD-1314.md`, `results/RESULT_T-AUD-1314.md`).

## Remaining risks or uncertainties
- Pre-existing `pyright` error at untouched line `labs/comlab/registry/integration_shim.py:1465:38` (`reportOperatorIssue`).
- Cleared-memory path from the UI form with no code typed remains tracked separately under T-AUD-1382 (out of scope here).

*(Git branch/log paste skipped per lane rules in `T-AUD-1314.go.txt`.)*
