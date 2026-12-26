# Result

## Status
completed

## Summary
Added `"LC-003"` to `_CODE_ALONE_NOT_ENOUGH` in `labs/comlab/registry/integration_shim.py` (line 1065) and added `"_CODE_ALONE_NOT_ENOUGH"` (sorted) to `LC-003`'s `shim_conditions` in `labs/comlab/registry/rules/lean_condition.json` (line 165). On healthy gas with no airflow comparison and normal trims, `P0101` and `P0102` alone no longer fire `LC-003` and instead abstain with the stored code named in the headline; `P0101` with `longft1=12.0` keeps `LC-003`.

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| baseline + red gate + R1 + verify | 2026-12-26T02:12:51Z | 2026-12-26T02:15:19Z | 2.5 | ABSENT |

## Files changed
- `labs/comlab/registry/integration_shim.py` (modified: added `"LC-003"` to `_CODE_ALONE_NOT_ENOUGH`)
- `labs/comlab/registry/rules/lean_condition.json` (modified: added `"_CODE_ALONE_NOT_ENOUGH"` sorted to `LC-003`'s `shim_conditions`)
- `labs/comlab/registry/tests/test_t_aud_1138_p0101_alone.py` (created: 2 NEW + 1 PIN)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1138.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1138.md` (created)

Register CSVs (`candidates_comlab.csv`, `claims_comlab.csv`, `crosscheck_comlab.csv`) were untouched because `resync_register.py` reported `moved 0 changed 0 gone 0` across all three registers.

## Commands executed
- Baseline & preconditions: `git status --porcelain`, `git branch --show-current` (`agy/T-AUD-1138`), `git rev-parse --short HEAD` (`cc042483`), precondition existence check (`checked`).
- Import check: `registry.__file__` -> `C:\4DApp\.agy\T-AUD-1138\labs\comlab\registry\__init__.py`.
- P1 before (`probe.py`): `r1138a LC-003 0.90 banner=warning | Air flow sensor dirty or reading low (lean mixture)`.
- Red gate on `BASE`: `pytest -p no:cacheprovider -q registry/tests/test_t_aud_1138_p0101_alone.py` -> `2 failed, 1 passed in 0.44s` (exit `1`).
- Inner loop: `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`.
- Verification steps 1–9 (PowerShell, `PYTHONDONTWRITEBYTECODE=1`, `PYTHONPATH` set to worktree `labs/comlab`, `labs/obdlab`, `apps/wired`, `apps/ui`, `PY=C:\4DApp\.venv\Scripts\python.exe`).

## Validation evidence
- **Step 1 (`test_t_aud_1138_p0101_alone.py`):** `3 passed in 0.37s` (`STEP1_EXIT=0`; was `2 failed, 1 passed in 0.44s` on `BASE`).
- **Step 2 (`labs/comlab` + `git restore labs/comlab/registry/docs/case_library.html`):** `1702 passed, 5 skipped in 14.27s` (`STEP2_EXIT=0`).
- **Step 3 (`apps/wired`):** `393 passed in 90.48s (0:01:30)` (`STEP3_EXIT=0`).
- **Step 4 (`apps/wired/v7/run_suite.py`):** `Accuracy Cases: 128/270 passed (47.41%)` (`STEP4_EXIT=0`).
- **Step 5 (`resync_register.py`):**
  - `RESYNC gaslab-code base=cc042483d20d42850ee046c315151f1703c343e7 moved 0 changed 0 gone 0 claims re-keyed 0 crosscheck rows 0`
  - `RESYNC comlab-code base=cc042483d20d42850ee046c315151f1703c343e7 moved 0 changed 0 gone 0 claims re-keyed 0 crosscheck rows 0`
  - `RESYNC rest-code base=cc042483d20d42850ee046c315151f1703c343e7 moved 0 changed 0 gone 0 claims re-keyed 0 crosscheck rows 0`
- **Step 6 (`test_t_aud_654_register_sweep.py`):** `49 passed in 12.04s` (`STEP6_EXIT=0`).
- **Step 7 (`git status --porcelain`):**
  ```
   M labs/comlab/registry/integration_shim.py
   M labs/comlab/registry/rules/lean_condition.json
  ?? apps/wired/audit_tasks/progress_notes/T-AUD-1138.md
  ?? labs/comlab/registry/tests/test_t_aud_1138_p0101_alone.py
  ```
  (plus this `RESULT_T-AUD-1138.md` written immediately after).
- **Step 8 (`apps/ui`):** `210 passed in 31.95s` (`STEP8_EXIT=0`).
- **Step 9 (`probe.py r1138 healthy`):**
  ```
  shim: C:\4DApp\.agy\T-AUD-1138/labs\comlab\registry\integration_shim.py
  healthy                        NF-001          0.93      banner=success | No fault found: clean combustion
  r1138a                         OPTIMAL_HEALTH  0.00 ABST banner=info | The readings match no known fault or healthy pattern, but the ECU stored P0101
  ```
  (`STEP9_EXIT=0`).
- **Inner loop:** `py_compile` exit `0`; `ruff check` `All checks passed!` (exit `0`); `ruff check --select S` clean on `integration_shim.py`, 6 `S101` (`assert`) pytest findings only in `test_t_aud_1138_p0101_alone.py`; `pyright` `0` errors in touched lines and test file (`1` pre-existing error at `integration_shim.py:1409:38`, `reportOperatorIssue`).

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Verification steps 1–9 all match expected after-states (P1–P7). |
| 2 | MET | `test_t_aud_1138_p0101_alone.py`: `2 failed, 1 passed` on `BASE` (both NEW cases failed, PIN passed) -> `3 passed` after. |
| 3 | MET | `git status --porcelain` shows only paths in `### Files to touch ###` (no commits made per lane override; Cowork commits on promote). |

## Decisions the task did not specify
- Recorded `BASE` as `cc042483` (worktree HEAD) rather than `c5930e09` cited in the pinned-values table.
- Skipped git commits and RESULT branch/log paste per lane override (`T-AUD-1138.go.txt`); Cowork promotes into `audit-T-AUD-fixes-20261211`.
- Did not alter the existing comment on `_CODE_ALONE_NOT_ENOUGH` in `integration_shim.py` per R1 ("Nothing else in the shim").

## Pre-existing changes preserved
None (`git status --porcelain` was empty at baseline). Pre-existing pyright error at `integration_shim.py:1409:38` (`reportOperatorIssue`) was left untouched.

## Rollback
`git restore labs/comlab/registry/integration_shim.py labs/comlab/registry/rules/lean_condition.json` and remove the three created untracked files (`labs/comlab/registry/tests/test_t_aud_1138_p0101_alone.py`, `apps/wired/audit_tasks/progress_notes/T-AUD-1138.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-1138.md`).

## Remaining risks or uncertainties
None in scope. Register resync returned zero moves/changes/gone rows; `PROGRESS.md` remains `pending` as expected.
