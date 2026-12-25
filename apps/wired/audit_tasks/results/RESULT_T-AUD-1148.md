# Result

## Status
completed

## Summary
Removed the confirmed-P030x DTC requirement from `FaultAtlasRouter.apply_catalyst_damage_override` so a flashing MIL forces `CRITICAL_IMMEDIATE_STOP` on any catalyst-equipped vehicle with or without a stored misfire code (R1/R2a), while keeping the `has_catalyst` gate, the `mil_flashing` check, and module-level `_P030X_RE`. Updated the legacy negative-PIN tests in `labs/comlab/tests/unit/test_fault_atlas_router.py` (R2b) and `apps/wired/tests/test_t_coma_7_catalyst_override.py` (R2c), added `apps/ui/tests/test_t_aud_1148_flashing_mil_stop.py` verbatim (R3), and resynced the `comlab-code` audit register (R4). All 8 verification steps pass with exact matches to P2-P7.

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-25T18:28:41Z | 2026-12-25T18:32:33Z | 3.9 | ABSENT (CLI session does not expose context %) |

## Files changed
- `labs/comlab/comlab/core/fault_atlas_router.py` (modified: R2a — deleted `has_p030x` gate and updated docstring in `FaultAtlasRouter.apply_catalyst_damage_override`; kept `_P030X_RE`)
- `labs/comlab/tests/unit/test_fault_atlas_router.py` (modified: R2b — renamed `test_catalyst_override_no_trigger_without_p030x` to `test_catalyst_override_triggers_without_p030x` asserting `CRITICAL_IMMEDIATE_STOP`)
- `apps/wired/tests/test_t_coma_7_catalyst_override.py` (modified: R2c — split `test_override_needs_both_conditions` into PIN `test_steady_mil_is_not_forced_to_critical` and NEW `test_flashing_mil_without_misfire_code_forces_critical`)
- `apps/ui/tests/test_t_aud_1148_flashing_mil_stop.py` (created: R3 — copied verbatim from `C:/4DApp/recheck/scratch/t1148/test_t_aud_1148_flashing_mil_stop.py`)
- `apps/wired/audit_tasks/codeaudit/candidates_comlab.csv` (modified: R4 — by Verification step 5 `resync_register.py`)
- `apps/wired/audit_tasks/codeaudit/claims_comlab.csv` (modified: R4 — by Verification step 5 `resync_register.py`)
- `apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv` (modified: R4 — by Verification step 5 `resync_register.py`)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1148.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1148.md` (created)

## Commands executed
- Baseline & preconditions: `git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD`, `git rev-parse HEAD`, precondition file checks, and worktree `PYTHONPATH` import verification for `wired`, `gaslab`, `comlab`
- Base red gate: copied `test_t_aud_1148_flashing_mil_stop.py` and ran `pytest -p no:cacheprovider -q tests/test_t_aud_1148_flashing_mil_stop.py` from `apps/ui`
- Caller/consumer scan for `apply_catalyst_damage_override` and `_P030X_RE`
- Inner-loop checks: `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`, and `git diff`
- Verification steps 1-8 (with `PYTHONDONTWRITEBYTECODE=1`, `C:/4DApp/.venv/Scripts/python.exe`, worktree `PYTHONPATH`, `-I` for `resync_register.py`, and `git restore labs/comlab/registry/docs/case_library.html`)
- Clock reads and duration calculation via Python `datetime.fromisoformat`

## Validation evidence
- **Before (`BASE` `2c1d2f89`):**
  - Step 1 (`apps/ui/tests/test_t_aud_1148_flashing_mil_stop.py`): `5 failed, 2 passed in 1.44s` (all 5 NEW cases failed: `lamp_alone`, `pending_P0300`, `confirmed_P0314`, `confirmed_P0316` returned `NOT_ASSESSED`; `permanent_P0301` returned `WARNING_DEGRADED_PERFORMANCE`; both PIN cases passed).
- **After:**
  - Pre-verification lint/type checks: `py_compile` exit 0 on all 4 touched `.py` files; `ruff check` `All checks passed!`; `ruff check --select S` `All checks passed!` on `fault_atlas_router.py`; `pyright` 0 errors in `fault_atlas_router.py` (19 pre-existing errors in untouched lines of `test_fault_atlas_router.py`).
  - Step 1 (`apps/ui`, R3 test): `7 passed in 1.50s` (exit 0; P2 after).
  - Step 2 (`labs/comlab` suite): `1588 passed, 5 skipped in 11.22s` (exit 0; P3); `git restore labs/comlab/registry/docs/case_library.html` exit 0.
  - Step 3 (`apps/wired` suite): `393 passed in 78.57s (0:01:18)` (exit 0; P4).
  - Step 4 (`apps/wired`, `v7/run_suite.py`): `Accuracy Cases: 132/274 passed (48.18%)` (exit 0; P5).
  - Step 5 (`resync_register.py`, `--base 2c1d2f89e49ad9369008dee0c9b108f935de7df3 --apply`):
    - `RESYNC gaslab-code base=2c1d2f89e49ad9369008dee0c9b108f935de7df3 moved 0 changed 0 gone 0 claims re-keyed 0 crosscheck rows 0`
    - `RESYNC comlab-code base=2c1d2f89e49ad9369008dee0c9b108f935de7df3 moved 14 changed 0 gone 0 claims re-keyed 14 crosscheck rows 1`
    - `RESYNC rest-code base=2c1d2f89e49ad9369008dee0c9b108f935de7df3 moved 0 changed 0 gone 0 claims re-keyed 0 crosscheck rows 0`
  - Step 6 (`test_t_aud_654_register_sweep.py`): `49 passed in 11.30s` (exit 0; P6).
  - Step 7 (`git status --porcelain`): lists only the 9 authorised paths in `### Files to touch ###` (uncommitted per lane rules; Cowork commits on promotion).
  - Step 8 (`apps/ui` full suite): `196 passed in 25.88s` (exit 0; P7).

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Every Verification step matches its expected after-state: Step 1 `7 passed`, Step 2 `1588 passed, 5 skipped` (+ `case_library.html` restored), Step 3 `393 passed`, Step 4 `Accuracy Cases: 132/274 passed (48.18%)`, Step 5 three `RESYNC` lines all with `gone 0` (`comlab-code` `moved 14 changed 0 gone 0`), Step 6 `49 passed`, Step 7 only `### Files to touch ###` paths, Step 8 `196 passed`. |
| 2 | MET | R3 `test_t_aud_1148_flashing_mil_stop.py` printed `5 failed, 2 passed in 1.44s` on `BASE` `2c1d2f89` (the 5 NEW cases failed, the 2 PIN cases passed) and `7 passed in 1.50s` after the edits. |
| 3 | MET | `git status --porcelain` (Step 7) shows only the 9 paths listed in `### Files to touch ###` (commits deferred to Cowork per lane rules). |

## Decisions the task did not specify
- **Directive section number in docstrings:** `C:/4DApp/library/topics/01_exhaust_gas_analysis/trade/eudr-1998-69.md` line 3989-3990 carries the exact P1 quote under section `3.5.2.`, while R2a and `patch_1148.diff` cite `98/69/EC Annex XI 3.3.3`. Followed R2a and `patch_1148.diff` verbatim (`98/69/EC Annex XI 3.3.3`).
- **Git commits and branch/log paste:** Omitted per `T-AUD-1148.go.txt` lane rules (worktree branch `agy/T-AUD-1148`; Cowork commits and promotes into `audit-T-AUD-fixes-20261211`).

## Pre-existing changes preserved
None (working tree was clean at `BASE` `2c1d2f89`).

## Rollback
`git restore labs/comlab/comlab/core/fault_atlas_router.py labs/comlab/tests/unit/test_fault_atlas_router.py apps/wired/tests/test_t_coma_7_catalyst_override.py apps/wired/audit_tasks/codeaudit/candidates_comlab.csv apps/wired/audit_tasks/codeaudit/claims_comlab.csv apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv` and remove `apps/ui/tests/test_t_aud_1148_flashing_mil_stop.py`, `apps/wired/audit_tasks/progress_notes/T-AUD-1148.md`, and `apps/wired/audit_tasks/results/RESULT_T-AUD-1148.md`.

## Remaining risks or uncertainties
- Documents describing the former two-condition rule (`wiki 07 §RULE_CAT_OVERRIDE`, `ADR-0010`, `COMLab_LLD`, `DTC_VOCABULARY`) are explicitly out of scope here and tracked under T-AUD-1260.
