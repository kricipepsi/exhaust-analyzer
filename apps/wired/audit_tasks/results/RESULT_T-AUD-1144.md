# Result

## Status
completed

## Summary
Threaded `closed_loop_proven: bool = False` from `wired.composition._diagnose` (true only when OBDLab ran with `trim_analytics_gate == "VALID"` and `fuel_system_status == "CL"`) through `_run_gaslab`, `GasLabContext`, `process`, `classify`, `rank_candidates`, `classify_top3`, and `_matching_fault_candidates` into `gaslab.rule_engine._is_healthy_without_catalyst` (R2a–R2d). Added the two R3 test suites verbatim, updated the three specified call sites in `test_t_aud_1071_healthy_without_catalyst.py` (R4), and resynced the `gaslab-code`, `comlab-code`, and `rest-code` registers (R5). All 9 verification gates pass and match pinned values P1–P6.

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| baseline + edit + verify | 2026-12-25T07:02:48Z | 2026-12-25T07:06:27Z | 3.6 | ABSENT (CLI session does not expose context %) |

## Files changed
- `labs/gaslab/gaslab/process.py` (modified: R2a)
- `labs/gaslab/gaslab/rule_engine.py` (modified: R2b)
- `labs/gaslab/gaslab/ranking.py` (modified: R2c)
- `apps/wired/wired/composition.py` (modified: R2d)
- `labs/gaslab/tests/unit/test_t_aud_1144_closed_loop_proof.py` (created: R3a, copied verbatim from `C:/4DApp/recheck/scratch/sim1144/test_t_aud_1144_closed_loop_proof.py`)
- `apps/wired/tests/test_t_aud_1144_decat_needs_closed_loop.py` (created: R3b, copied verbatim from `C:/4DApp/recheck/scratch/sim1144/test_t_aud_1144_decat_needs_closed_loop.py`)
- `labs/gaslab/tests/unit/test_t_aud_1071_healthy_without_catalyst.py` (modified: R4)
- `apps/wired/audit_tasks/codeaudit/candidates_gaslab.csv` (modified: Step 6 register resync)
- `apps/wired/audit_tasks/codeaudit/claims_gaslab.csv` (modified: Step 6 register resync)
- `apps/wired/audit_tasks/codeaudit/crosscheck_gaslab.csv` (modified: Step 6 register resync)
- `apps/wired/audit_tasks/codeaudit/candidates_rest.csv` (modified: Step 6 register resync)
- `apps/wired/audit_tasks/codeaudit/claims_rest.csv` (modified: Step 6 register resync)
- `apps/wired/audit_tasks/codeaudit/crosscheck_wired.csv` (modified: Step 6 register resync)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1144.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1144.md` (created)

## Commands executed
- Baseline, preconditions, UTC clock read, and worktree `PYTHONPATH` import check (`wired`, `gaslab`, `comlab`, `obdlab` verified inside `C:\4DApp\.agy\T-AUD-1144`)
- Copied R3 test files and ran Verification Step 1 on `BASE` (`af18ba5b`) -> `7 failed, 1 passed in 1.52s`
- Inner-loop checks: `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`, anti-orphan grep, and Verification Step 1 after edits -> `8 passed in 1.26s`
- Verification Step 6 (`resync_register.py --register <r> --base af18ba5b4222a89082cdf97d05bc5d6875e18572 --apply` for `gaslab-code`, `comlab-code`, `rest-code`) and Step 7 (`test_t_aud_654_register_sweep.py`)
- Parallel verification runs: Step 2 (`labs/gaslab` pytest), Step 3 (`labs/comlab` pytest + `git restore labs/comlab/registry/docs/case_library.html`), Step 4 (`apps/wired` pytest), Step 5 (`apps/wired` `v7/run_suite.py`), Step 9 (`apps/ui` pytest `tests`)
- Diff inspection, UTC end clock + duration calculation, and final Verification Step 8 (`git status --porcelain`)

## Validation evidence
- **Before (`BASE` `af18ba5b`):**
  - Step 1: `7 failed, 1 passed in 1.52s` (4 failed in `test_t_aud_1144_closed_loop_proof.py`, 3 failed and 1 passed in `test_t_aud_1144_decat_needs_closed_loop.py`)
- **After:**
  - Step 1: `8 passed in 1.26s`
  - Step 2 (P1, `labs/gaslab`): `753 passed, 1 skipped, 5 deselected in 51.11s`
  - Step 3 (P2, `labs/comlab`): `1566 passed, 5 skipped in 17.98s` (`labs/comlab/registry/docs/case_library.html` restored)
  - Step 4 (P3, `apps/wired`): `381 passed in 91.48s (0:01:31)`
  - Step 5 (P4, `apps/wired` `v7/run_suite.py`): `Accuracy Cases: 132/274 passed (48.18%)`
  - Step 6 (`resync_register.py`):
    - `RESYNC gaslab-code base=af18ba5b4222a89082cdf97d05bc5d6875e18572 moved 61 changed 0 gone 0 claims re-keyed 60 crosscheck rows 60`
    - `RESYNC comlab-code base=af18ba5b4222a89082cdf97d05bc5d6875e18572 moved 0 changed 0 gone 0 claims re-keyed 0 crosscheck rows 0`
    - `RESYNC rest-code base=af18ba5b4222a89082cdf97d05bc5d6875e18572 moved 15 changed 0 gone 0 claims re-keyed 11 crosscheck rows 9`
  - Step 7 (P5, register sweep): `49 passed in 13.34s`
  - Step 8 (`git status --porcelain`): shows only the 15 authorised paths in `### Files to touch ###`
  - Step 9 (P6, `apps/ui`): `193 passed in 35.21s`
- **Static checks:** `py_compile` exit `0`; `ruff check` `All checks passed!`; `ruff check --select S` `All checks passed!`; `pyright` `0` errors on all 3 gaslab files and `0` new errors on `apps/wired/wired/composition.py` (7 pre-existing errors on untouched lines L302, L438, L815, L817, L819, L823, L825).

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Every Verification step printed its expected after-state: Step 1 `8 passed`, Step 2 `753 passed, 1 skipped, 5 deselected`, Step 3 `1566 passed, 5 skipped` (case library restored), Step 4 `381 passed`, Step 5 `Accuracy Cases: 132/274 passed (48.18%)`, Step 6 `changed 0 gone 0` across all 3 registers, Step 7 `49 passed`, Step 8 only authorised paths, Step 9 `193 passed`. |
| 2 | MET | Step 1 printed `7 failed, 1 passed in 1.52s` on `BASE` (`af18ba5b`) and `8 passed in 1.26s` after edits (the wired `CL` PIN passed on both; all 7 previously failing cases flipped to pass). |
| 3 | MET | `git status --porcelain` (Step 8) lists only the 15 paths in `### Files to touch ###` (no commits run per worktree lane rules; Cowork commits on promotion). |

## Decisions the task did not specify
- **Docstring wording in `_is_healthy_without_catalyst` (`labs/gaslab/gaslab/rule_engine.py`):** Binding ruling `R2b` specifies `OBDLab must prove closed loop (closed_loop_proven); an upstream O2 sensor alone is no proof (T-AUD-1144).` (re-wrapped at 120 columns), whereas the reference rehearsal script `patch_1144c.py` wrote `OBDLab's proof of closed loop is required; an upstream O2 sensor alone is no proof (T-AUD-1144).`. Followed binding ruling `R2b` verbatim and wrapped the paragraph at 120 columns (passes `ruff check` and `resync_register.py`).

## Pre-existing changes preserved
None (worktree was clean at `BASE` `af18ba5b`).

## Rollback
Restore the 11 modified tracked files with `git restore` (`labs/gaslab/gaslab/{process,rule_engine,ranking}.py`, `apps/wired/wired/composition.py`, `labs/gaslab/tests/unit/test_t_aud_1071_healthy_without_catalyst.py`, and the 6 `apps/wired/audit_tasks/codeaudit/*.csv` files) and delete the 4 untracked files (`labs/gaslab/tests/unit/test_t_aud_1144_closed_loop_proof.py`, `apps/wired/tests/test_t_aud_1144_decat_needs_closed_loop.py`, `apps/wired/audit_tasks/progress_notes/T-AUD-1144.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-1144.md`).

## Remaining risks or uncertainties
None for this row; which fault replaces the suppressed healthy verdict for de-catted open-loop cars is explicitly owned by T-AUD-1218 and T-AUD-1209, and sending the de-cat tick in basic mode is owned by T-AUD-1208.
