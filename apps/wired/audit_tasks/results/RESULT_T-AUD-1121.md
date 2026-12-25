# Result

## Status
completed

## Summary
Implemented the T-AUD-1121 GASLab high-idle health gate so `NORMAL_OPERATION` requires the 2500 RPM reading (when given) to be valid and read normal, and a dropped INVALID 2500 RPM sample turns `NORMAL_OPERATION` into `UNCLASSIFIED` (R2a–R2d). Added the two R3 test files verbatim (`test_t_aud_1121_high_idle_reads_normal.py` and `test_t_aud_1121_high_idle_healthy_verdict.py`) and resynced the `gaslab-code`, `comlab-code`, and `rest-code` registers (R4). All 9 verification gates passed and matched pinned values P1–P6.

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| baseline + edit + verify | 2026-12-25T17:11:39Z | 2026-12-25T17:15:03Z | 3.4 | ABSENT (CLI session does not expose context %) |

## Files changed
- `labs/gaslab/gaslab/rule_engine.py` (modified: R2a–R2c)
- `labs/gaslab/gaslab/process.py` (modified: R2d)
- `labs/gaslab/tests/unit/test_t_aud_1121_high_idle_reads_normal.py` (created: R3a, copied verbatim from `C:/4DApp/recheck/scratch/sim1121/test_t_aud_1121_high_idle_reads_normal.py`)
- `apps/wired/tests/test_t_aud_1121_high_idle_healthy_verdict.py` (created: R3b, copied verbatim from `C:/4DApp/recheck/scratch/sim1121/test_t_aud_1121_high_idle_healthy_verdict.py`)
- `apps/wired/audit_tasks/codeaudit/candidates_gaslab.csv` (modified: Step 6 register resync)
- `apps/wired/audit_tasks/codeaudit/claims_gaslab.csv` (modified: Step 6 register resync)
- `apps/wired/audit_tasks/codeaudit/crosscheck_gaslab.csv` (modified: Step 6 register resync)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1121.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1121.md` (created)

## Commands executed
- Baseline, preconditions, P7 check, UTC start clock, and worktree `PYTHONPATH` import check (`gaslab` and `wired` resolved inside `C:\4DApp\.agy\T-AUD-1121`)
- Copied R3 test files and ran Verification Step 1 on `BASE` (`76e032f9`) -> `6 failed, 3 passed in 1.71s`
- Inner-loop checks (`py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`, anti-orphan grep) and Verification Step 1 after edits -> `9 passed in 1.58s`
- Verification Step 6 (`resync_register.py --register <r> --base 76e032f95dc9ecd359ccf9bc2f740aef03f73d35 --apply` with `-I` and `PYTHONIOENCODING=utf-8` for `gaslab-code`, `comlab-code`, `rest-code`)
- Parallel verification runs: Step 2 (`labs/gaslab` pytest), Step 3 (`labs/comlab` pytest + `git restore labs/comlab/registry/docs/case_library.html`), Step 4 (`apps/wired` pytest), Step 5 (`apps/wired` `v7/run_suite.py`), Step 7 (`apps/wired/audit_tasks/test_t_aud_654_register_sweep.py`), Step 9 (`apps/ui` pytest `tests`)
- Diff review, UTC end clock + duration calculation, and final Verification Step 8 (`git status --porcelain`)

## Validation evidence
- **Before (`BASE` `76e032f9`):**
  - Step 1: `6 failed, 3 passed in 1.71s` (all 6 NEW cases `hc900`, `co4`, `ambient_air` failed; all 3 PIN cases `no_high`, `clean_high` in gaslab and `clean_high` in wired passed)
- **After:**
  - Step 1: `9 passed in 1.58s`
  - Step 2 (P1, `labs/gaslab`): `761 passed, 1 skipped, 5 deselected in 58.49s`
  - Step 3 (P2, `labs/comlab`): `1562 passed, 5 skipped in 15.99s` (`labs/comlab/registry/docs/case_library.html` restored)
  - Step 4 (P3, `apps/wired`): `393 passed in 98.98s (0:01:38)`
  - Step 5 (P4, `apps/wired` `v7/run_suite.py`): `Accuracy Cases: 132/274 passed (48.18%)`
  - Step 6 (`resync_register.py`):
    - `RESYNC gaslab-code base=76e032f95dc9ecd359ccf9bc2f740aef03f73d35 moved 60 changed 0 gone 0 claims re-keyed 60 crosscheck rows 60`
    - `RESYNC comlab-code base=76e032f95dc9ecd359ccf9bc2f740aef03f73d35 moved 0 changed 0 gone 0 claims re-keyed 0 crosscheck rows 0`
    - `RESYNC rest-code base=76e032f95dc9ecd359ccf9bc2f740aef03f73d35 moved 0 changed 0 gone 0 claims re-keyed 0 crosscheck rows 0`
  - Step 7 (P5, register sweep): `49 passed in 14.46s`
  - Step 8 (`git status --porcelain`): shows only the 9 authorised paths in `### Files to touch ###`
  - Step 9 (P6, `apps/ui`): `189 passed in 40.11s`
- **Static checks:** `py_compile` exit `0`; `ruff check` `All checks passed!`; `ruff check --select S` `All checks passed!`; `pyright` `0 errors, 0 warnings, 0 informations` on both edited source files.

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Every Verification step printed its expected after-state: Step 1 `9 passed`, Step 2 `761 passed, 1 skipped, 5 deselected`, Step 3 `1562 passed, 5 skipped` (case library restored), Step 4 `393 passed`, Step 5 `Accuracy Cases: 132/274 passed (48.18%)`, Step 6 `changed 0 gone 0` across all 3 registers, Step 7 `49 passed`, Step 8 only the 9 paths of `### Files to touch ###`, Step 9 `189 passed`. |
| 2 | MET | Step 1 printed `6 failed, 3 passed in 1.71s` on `BASE` (`76e032f9`) and `9 passed in 1.58s` after edits (all 6 NEW cases failed on `BASE` and passed after; all 3 PIN cases passed on both). |
| 3 | MET | `git status --porcelain` (Step 8) lists only the 9 paths named in `### Files to touch ###` (no commits run per worktree lane rules; Cowork commits on promotion). |

## Decisions the task did not specify
none

## Pre-existing changes preserved
None (worktree was clean at `BASE` `76e032f9`).

## Rollback
Restore the 5 modified tracked files with `git restore` (`labs/gaslab/gaslab/{rule_engine,process}.py` and `apps/wired/audit_tasks/codeaudit/{candidates,claims,crosscheck}_gaslab.csv`) and delete the 4 untracked files (`labs/gaslab/tests/unit/test_t_aud_1121_high_idle_reads_normal.py`, `apps/wired/tests/test_t_aud_1121_high_idle_healthy_verdict.py`, `apps/wired/audit_tasks/progress_notes/T-AUD-1121.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-1121.md`).

## Remaining risks or uncertainties
None for this row; high-idle NOx thresholds are owned by T-AUD-1257, blank high-idle field dropping in `composition.py` is owned by T-AUD-1139, and UI messaging for `UNCLASSIFIED` / repeat high-idle sample is out of scope for this row.
