# Result

## Status
completed

## Summary
Added factory wideband upstream O₂ sensor selection (lambda and AFR) in both basic mode and Hardware Overrides, backed by shared choice tables in `apps/ui/ui_payload.py`, separate widget keys (`obd_o2_up_lambda`, `obd_o2_up_afr`) so typed voltages do not carry across unit switches, shared scan-tool PID help text, updated field map docs, 11 new tests (3 `PIN`, 8 `NEW`), and the `rest-code` register resync.

## Files changed
- `apps/ui/ui_payload.py` (modified: R1 `UPSTREAM_O2_OEM_CHOICES` and `UPSTREAM_O2_OVERRIDE_CHOICES`; R2 `build_diagnose_payload` lookup in HIGH-decode and basic mode; R4 `UPSTREAM_O2_TYPE_HINT`, `FIELD_HELP["basic_upstream_o2_type"]`, updated `FIELD_HELP["override_upstream_o2_type"]`)
- `apps/ui/app.py` (modified: imports; R3(a) basic-mode `basic_upstream_o2_type` selectbox and `active_upstream_o2_type` lookup; R3(b) override selectbox options and single lookup; R3(c) `obd_o2_up_lambda` and `obd_o2_up_afr` widget keys)
- `apps/ui/4DLab_UI_FieldMap.md` (modified: R5 §1.6 OBDLab bullet, §4.2, and §4.2b table row)
- `apps/ui/tests/test_t_aud_1082_wideband_choice.py` (created: R6 11 cases — 3 `PIN`, 8 `NEW`)
- `apps/wired/audit_tasks/codeaudit/candidates_rest.csv` (modified by `resync_register.py`)
- `apps/wired/audit_tasks/codeaudit/claims_rest.csv` (modified by `resync_register.py`)
- `apps/wired/audit_tasks/codeaudit/crosscheck_ui.csv` (modified by `resync_register.py`)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1082.md` (created: readiness challenge, baselines, red gate, `VERIFICATION GATE`, `CODE REVIEW`, `## Time`)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1082.md` (created: this file)

## Commands executed
- First action & preconditions (PowerShell equivalents of `git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD`, precondition file checks, Python import-path check for `ui_payload` and `wired`)
- Baselines on `BASE` (`f8f2915a`): `apps/ui/tests` (P1) and `apps/wired/audit_tasks/test_t_aud_654_register_sweep.py` (P2)
- Red gate on `BASE`: `pytest -p no:cacheprovider --tb=line -q tests/test_t_aud_1082_wideband_choice.py`
- Static checks: `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on `apps/ui/ui_payload.py`, `apps/ui/app.py`, `apps/ui/tests/test_t_aud_1082_wideband_choice.py`
- Verification steps 1–4:
  1. `cd apps/ui && PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q tests`
  2. `PYTHONIOENCODING=utf-8 C:/4DApp/.venv/Scripts/python.exe apps/wired/audit_tasks/codeaudit/resync_register.py --register rest-code --base f8f2915a45c9ae2cb4836f9310238c97298a1852 --apply`
  3. `PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q apps/wired/audit_tasks/test_t_aud_654_register_sweep.py`
  4. `git status --porcelain`

## Validation evidence
- Baselines on `BASE` (`f8f2915a`):
  - P1: `172 passed in 65.07s (0:01:05)`
  - P2: `49 passed in 29.08s`
- Red gate (`tests/test_t_aud_1082_wideband_choice.py` on `BASE`): `8 failed, 3 passed in 6.55s` (all 3 `PIN` passed; all 8 `NEW` failed as recorded in `progress_notes/T-AUD-1082.md`)
- Static checks:
  - `py_compile`: exit `0`
  - `ruff check`: `All checks passed!` (exit `0`)
  - `ruff check --select S`: exit `1` (pre-existing `S110` at `apps/ui/app.py:150` and pytest `S101` asserts in the new test file; 0 new security findings in edited production lines)
  - `pyright`: `0 errors, 0 warnings, 0 informations` (exit `0`)
- Verification steps (after edits):
  - Step 1: `183 passed in 59.28s`
  - Step 2: `RESYNC rest-code base=f8f2915a45c9ae2cb4836f9310238c97298a1852 moved 144 changed 2 gone 0 claims re-keyed 98 crosscheck rows 45`
  - Step 3: `49 passed in 31.36s`
  - Step 4:
    ```
     M apps/ui/4DLab_UI_FieldMap.md
     M apps/ui/app.py
     M apps/ui/ui_payload.py
     M apps/wired/audit_tasks/codeaudit/candidates_rest.csv
     M apps/wired/audit_tasks/codeaudit/claims_rest.csv
     M apps/wired/audit_tasks/codeaudit/crosscheck_ui.csv
    ?? apps/ui/tests/test_t_aud_1082_wideband_choice.py
    ?? apps/wired/audit_tasks/progress_notes/T-AUD-1082.md
    ```
    (plus this file `apps/wired/audit_tasks/results/RESULT_T-AUD-1082.md`)

## Criteria
| # | Criterion | Status | Evidence |
| --- | --- | --- | --- |
| 1 | Every Verification step prints the after-state it names | MET | Step 1 `183 passed in 59.28s`; Step 2 `RESYNC rest-code ... changed 2 gone 0 ...`; Step 3 `49 passed in 31.36s`; Step 4 only write-scope paths |
| 2 | The 8 NEW cases fail on `BASE` (failure lines recorded in note); the 3 PIN cases pass on `BASE` | MET | `8 failed, 3 passed in 6.55s` on `BASE`; all 8 failure lines recorded in `progress_notes/T-AUD-1082.md` |
| 3 | Changes touch only paths named in `### Files to touch ###` | MET | Verification step 4 output lists only paths in `### Files to touch ###` (plus this result file) |

## Decisions the task did not specify
- Placed `UPSTREAM_O2_TYPE_HINT` immediately before `FIELD_HELP` (beside `CLEAR_DTC_WARNING`) in `apps/ui/ui_payload.py`.
- Used `isinstance(o2_override, str)` before dict lookup in `build_diagnose_payload` to guard against non-string widget values safely.
- Initialized `basic_o2_label: str = next(iter(UPSTREAM_O2_OEM_CHOICES))` before the basic-mode branch in `apps/ui/app.py` so Pyright sees it bound on all paths without duplicating a label literal.
- In `test_t_aud_1082_wideband_choice.py`, passed `triage_occurs_during="Always"` and `triage_engine_state="Running"` via `_basic_widgets()` without `triage_tier_1`/`triage_tier_2` for the `NF-001` case.
- Kept `git branch` / `git log` omitted here per `T-AUD-1082.go.txt` override; no commit was made (Cowork promotes and commits).

## Pre-existing changes preserved
None (`git status --porcelain` was empty at start).

## Rollback
In this worktree, restore the modified tracked files (`apps/ui/ui_payload.py`, `apps/ui/app.py`, `apps/ui/4DLab_UI_FieldMap.md`, `apps/wired/audit_tasks/codeaudit/candidates_rest.csv`, `apps/wired/audit_tasks/codeaudit/claims_rest.csv`, `apps/wired/audit_tasks/codeaudit/crosscheck_ui.csv`) and remove the created untracked files (`apps/ui/tests/test_t_aud_1082_wideband_choice.py`, `apps/wired/audit_tasks/progress_notes/T-AUD-1082.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-1082.md`).

## Remaining risks or uncertainties
None in scope. Upstream O₂ lambda/AFR range limits (0.7–1.3 / 10–20) remain owned by T-AUD-1084 and early Toyota steady 0.64–0.66 V guidance remains owned by T-AUD-1083.
