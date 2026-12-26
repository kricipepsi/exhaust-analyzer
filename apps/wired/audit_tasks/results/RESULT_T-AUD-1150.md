# Result

## Status
completed

## Summary
- Added `OBD_BANK2_REQUIRED_FIELDS` beside `OBD_REQUIRED_FIELDS` in `apps/ui/ui_payload.py` and updated the `validate_widgets` OBD loop so when `int(widgets.get("active_number_of_banks") or 1) == 2`, `obd_shrtft2` (`STFT B2 (%)`) and `obd_longft2` (`LTFT B2 (%)`) are required using `_is_blank` and the existing message pattern (`f"{label} is required once any OBD value is entered."`). One-bank behavior is unchanged.
- Added `apps/ui/tests/test_t_aud_1150_two_bank_trims.py` (3 NEW cases + 2 PIN cases). Red gate on `BASE` (`826d2f40`): `3 failed, 2 passed in 0.57s`. After edit: `5 passed in 0.72s`.
- Resynced `rest-code` register via step 5 (`moved 6 changed 0 gone 0 claims re-keyed 0 crosscheck rows 0`); register sweep passed (`49 passed in 13.70s`).
- Verified end-to-end with `probe.py`: `r1150a` changed from `OBD_INPUT_INCOMPLETE 0.00 banner=info` to `FORM REFUSES ['STFT B2 (%) is required once any OBD value is entered.', 'LTFT B2 (%) is required once any OBD value is entered.']`.

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| total (baseline → edit → verify → closeout) | 2026-12-25T23:54:15Z | 2026-12-25T23:56:43Z | 2.47 | ABSENT |

## Files changed
- `apps/ui/ui_payload.py` (modified: added `OBD_BANK2_REQUIRED_FIELDS` and bank-2 requirement in `validate_widgets`)
- `apps/ui/tests/test_t_aud_1150_two_bank_trims.py` (created: R-test suite)
- `apps/wired/audit_tasks/codeaudit/candidates_rest.csv` (modified by step 5 `resync_register.py --apply`; 6 moved lines; `claims_rest.csv` unchanged with 0 claims re-keyed)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1150.md` (created: readiness challenge, assumptions, plan, verification gate, code review, time)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1150.md` (created: this file)

## Commands executed
- Baseline: `git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD`, preconditions check, `registry.__file__` check, and `probe.py C:\4DApp\.agy\T-AUD-1150 r1150 healthy`
- Red gate: `pytest -p no:cacheprovider -q tests/test_t_aud_1150_two_bank_trims.py` on `BASE` (`826d2f40`)
- Static checks: `py_compile`, `ruff check`, `ruff check --select S`, `pyright` on `apps/ui/ui_payload.py` and `apps/ui/tests/test_t_aud_1150_two_bank_trims.py`
- Verification steps 1–9 (with `PYTHONDONTWRITEBYTECODE=1` and `PYTHONPATH` pointing to worktree `labs/comlab`, `labs/obdlab`, `apps/wired`, `apps/ui`)

## Validation evidence
- **Baseline `probe.py` (P1 before):**
  - `shim: C:\4DApp\.agy\T-AUD-1150/labs\comlab\registry\integration_shim.py`
  - `healthy                        NF-001          0.93      banner=success | No fault found: clean combustion`
  - `r1150a                         OBD_INPUT_INCOMPLETE 0.00      banner=info | OBD live data is incomplete. Enter: shrtft2, longft2, or untick OBDLab.`
- **Red gate (P2 before):** `3 failed, 2 passed in 0.57s` (all 3 NEW failed with empty issue list; both PIN passed).
- **Static checks:** `py_compile` exit 0; `ruff check` `All checks passed!`; `ruff check --select S` clean on `ui_payload.py` (5 `S101` asserts in test file); `pyright` `0 errors, 0 warnings, 0 informations`.
- **Step 1 (P2 after):** `5 passed in 0.72s`
- **Step 2 (P3):** `1667 passed, 5 skipped in 15.75s` (`labs/comlab/registry/docs/case_library.html` restored)
- **Step 3 (P4):** `393 passed in 83.89s (0:01:23)`
- **Step 4 (P5):** `Accuracy Cases: 128/270 passed (47.41%)`
- **Step 5:** `RESYNC rest-code base=826d2f407536331a062eb772159a9a98dd9486c2 moved 6 changed 0 gone 0 claims re-keyed 0 crosscheck rows 0`
- **Step 6 (P6):** `49 passed in 13.70s`
- **Step 7:**
  - `M apps/ui/ui_payload.py`
  - `M apps/wired/audit_tasks/codeaudit/candidates_rest.csv`
  - `?? apps/ui/tests/test_t_aud_1150_two_bank_trims.py`
  - `?? apps/wired/audit_tasks/progress_notes/T-AUD-1150.md`
  (captured before appending final note sections and writing this RESULT)
- **Step 8 (P7):** `210 passed in 34.28s`
- **Step 9 (P1 after):**
  - `shim: C:\4DApp\.agy\T-AUD-1150/labs\comlab\registry\integration_shim.py`
  - `healthy                        NF-001          0.93      banner=success | No fault found: clean combustion`
  - `r1150a                         FORM REFUSES ['STFT B2 (%) is required once any OBD value is entered.', 'LTFT B2 (%) is required once any OBD value is entered.']`

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | All Verification steps 1–9 match their after-states (P1–P7 pass). |
| 2 | MET | `test_t_aud_1150_two_bank_trims.py`: `3 failed, 2 passed in 0.57s` on `BASE` (`826d2f40`) and `5 passed in 0.72s` after. |
| 3 | MET | No commits created per overnight lane rules (`agy/T-AUD-1150`); `git status --porcelain` shows only paths in `### Files to touch ###`. |

## Decisions the task did not specify
1. **Bank-2 trim labels:** R1 states `"their labels come from the field help"`, but `FieldHelp` in `apps/ui/ui_payload.py` (lines 125–140) has no `label` attribute (only `explanation`, `min_val`, `max_val`, `unit`, `options`). Defined `OBD_BANK2_REQUIRED_FIELDS` beside `OBD_REQUIRED_FIELDS` with `"obd_shrtft2": "STFT B2 (%)"` and `"obd_longft2": "LTFT B2 (%)"`, matching `apps/ui/app.py:526,537`, `OBD_REQUIRED_FIELDS`'s `"STFT B1 (%)"` / `"LTFT B1 (%)"`, and P1 (`messages name STFT B2 and LTFT B2`).

## Pre-existing changes preserved
Worktree started clean (`git status --porcelain` empty). `labs/comlab/registry/docs/case_library.html` rewritten by step 2 was restored with `git restore labs/comlab/registry/docs/case_library.html`.

## Rollback
No commits were made (per lane rules). Undo with `git restore apps/ui/ui_payload.py apps/wired/audit_tasks/codeaudit/candidates_rest.csv` and remove `apps/ui/tests/test_t_aud_1150_two_bank_trims.py`, `apps/wired/audit_tasks/progress_notes/T-AUD-1150.md`, and `apps/wired/audit_tasks/results/RESULT_T-AUD-1150.md`.

## Remaining risks or uncertainties
- Per lane rules, git branch/log paste is skipped (no commits were created; Cowork promotes into `audit-T-AUD-fixes-20261211`).
- Note: `apps/wired/audit_tasks/codeaudit/claims_rest.csv` was unchanged because step 5 reported `claims re-keyed 0`.
