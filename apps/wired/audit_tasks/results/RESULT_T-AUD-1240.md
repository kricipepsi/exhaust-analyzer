# Result

## Status
completed

## Summary
Withdrew `EGR_STUCK_CLOSED` from GASLab idle bound matching by adding `requires_dtc: true` (with the digit-free rationale comment) under `EGR_STUCK_CLOSED` in `gas_lab_ontology.yaml`, added the 3 new unit tests in `test_t_aud_1240_egr_stuck_closed_not_from_idle.py` (copied verbatim from `C:/4DApp/recheck/scratch/sim1240/test_t_aud_1240_egr_stuck_closed_not_from_idle.py`), updated `test_rule_engine_reachability.py` and `test_validators.py` per R3b/R3c, and resynced the gaslab `wiki` register (`changed 0 gone 0`). All 9 Verification steps passed with the expected pinned values.

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-25T07:46:57Z | 2026-12-25T07:49:31Z | 2.6 | ABSENT |

## Files changed
- `labs/gaslab/gaslab/data/gas_lab_ontology.yaml` (MODIFIED: R2 — added `requires_dtc: true` line under `EGR_STUCK_CLOSED`)
- `labs/gaslab/tests/unit/test_t_aud_1240_egr_stuck_closed_not_from_idle.py` (CREATED: R3a — verbatim copy)
- `labs/gaslab/tests/unit/test_rule_engine_reachability.py` (MODIFIED: R3b — added `"EGR_STUCK_CLOSED"` with comment lines to `DEFERRED_UNREACHABLE`)
- `labs/gaslab/tests/unit/test_validators.py` (MODIFIED: R3c — deleted `("EGR_STUCK_CLOSED", "TIMING_OVER_ADVANCED"),` from `gate_exposed_t_aud_934`)
- `labs/gaslab/audit_tasks/wikiaudit/candidates.csv` (MODIFIED: by Verification step 6 `resync_register.py`)
- `labs/gaslab/audit_tasks/wikiaudit/claims.csv` (MODIFIED: by Verification step 6 `resync_register.py`)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1240.md` (CREATED)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1240.md` (CREATED)

## Commands executed
- First action & preconditions: `git status --porcelain`, `git branch --show-current` (`agy/T-AUD-1240`), `git rev-parse --short HEAD` (`5cefc2f3`), `git rev-parse HEAD` (`5cefc2f3ad77045c7996dcae2cf7a0b25dddfc33`), precondition existence check (`checked`), and `python -c "import gaslab; print(gaslab.__file__)"` (`C:\4DApp\.agy\T-AUD-1240\labs\gaslab\gaslab\__init__.py`).
- Red gate (with worktree `PYTHONPATH`, `PYTHONDONTWRITEBYTECODE=1`, `pytest -p no:cacheprovider`): `tests/unit/test_t_aud_1240_egr_stuck_closed_not_from_idle.py` from `labs/gaslab` → `3 failed in 0.62s`.
- Verification step 1: `pytest -p no:cacheprovider -q tests/unit/test_t_aud_1240_egr_stuck_closed_not_from_idle.py` (from `labs/gaslab`).
- Verification step 2: `pytest -p no:cacheprovider -q` (from `labs/gaslab`).
- Verification step 3: `pytest -p no:cacheprovider -q` (from `labs/comlab`), followed by `git restore labs/comlab/registry/docs/case_library.html`.
- Verification step 4: `pytest -p no:cacheprovider -q` (from `apps/wired`).
- Verification step 5: `v7/run_suite.py` (from `apps/wired`), filtered to `Accuracy Cases`.
- Verification step 6: `PYTHONIOENCODING=utf-8 C:/4DApp/.venv/Scripts/python.exe -I apps/wired/audit_tasks/codeaudit/resync_register.py --register wiki --base 5cefc2f3ad77045c7996dcae2cf7a0b25dddfc33 --apply --drop-gone`.
- Verification step 7: `pytest -p no:cacheprovider -q apps/wired/audit_tasks/test_t_aud_654_register_sweep.py`.
- Verification step 8: `git status --porcelain`.
- Verification step 9: `pytest -p no:cacheprovider -q tests` (from `apps/ui`).

Note: per lane override (`T-AUD-1240.go.txt`), no `git commit` was run and the git branch/log paste is skipped.

## Validation evidence
- Step 1 (before R2): `3 failed in 0.62s` (`EXIT: 1`)
- Step 1 (after R2): `3 passed in 0.64s` (`STEP1_EXIT=0`)
- Step 2 (gaslab): `756 passed, 1 skipped, 5 deselected in 43.55s` (`STEP2_EXIT=0`)
- Step 3 (comlab): `1562 passed, 5 skipped in 10.53s` (`STEP3_EXIT=0`); `case_library.html` restored
- Step 4 (wired): `389 passed in 85.29s (0:01:25)` (`STEP4_EXIT=0`)
- Step 5 (v7): `Accuracy Cases: 132/274 passed (48.18%)` (`STEP5_EXIT=0`)
- Step 6 (resync wiki): `RESYNC wiki base=5cefc2f3ad77045c7996dcae2cf7a0b25dddfc33 moved 81 changed 0 gone 0 claims re-keyed 54 crosscheck rows 0` (`STEP6_EXIT=0`)
- Step 7 (register sweep): `49 passed in 11.94s` (`STEP7_EXIT=0`)
- Step 9 (ui): `189 passed in 30.35s` (`STEP9_EXIT=0`)

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Every Verification step printed its expected after-state (steps 1–9 above). |
| 2 | MET | `test_t_aud_1240_egr_stuck_closed_not_from_idle.py`: `3 failed in 0.62s` on `BASE` (`5cefc2f3`) and `3 passed in 0.64s` after R2. |
| 3 | MET | Worktree left uncommitted per lane rule; `git status --porcelain` shows only paths listed in `### Files to touch ###`. |

## Decisions the task did not specify
- `BASE` SHA in this worktree is `5cefc2f3` rather than `12d0bb81` cited in the pinned values table; after-state verification counts matched all pinned values (P1–P6).
- Branch is `agy/T-AUD-1240` per lane override (`T-AUD-1240.go.txt`); changes are left uncommitted for Cowork promotion into `audit-T-AUD-fixes-20261211`.

## Pre-existing changes preserved
None; `git status --porcelain` was clean at `BASE` (`5cefc2f3`).

## Rollback
From the worktree root: `git restore labs/gaslab/gaslab/data/gas_lab_ontology.yaml labs/gaslab/tests/unit/test_rule_engine_reachability.py labs/gaslab/tests/unit/test_validators.py labs/gaslab/audit_tasks/wikiaudit/candidates.csv labs/gaslab/audit_tasks/wikiaudit/claims.csv` and delete the three untracked files (`test_t_aud_1240_egr_stuck_closed_not_from_idle.py`, `T-AUD-1240.md`, `RESULT_T-AUD-1240.md`).

## Remaining risks or uncertainties
- COMLab LC-004 (gated on `EGR_STUCK_CLOSED` chemistry) is out of scope and handled by T-AUD-1242.
- Idle readings in the old `EGR_STUCK_CLOSED` box now resolve to `TIMING_OVER_ADVANCED` (unchanged per Out of scope).
