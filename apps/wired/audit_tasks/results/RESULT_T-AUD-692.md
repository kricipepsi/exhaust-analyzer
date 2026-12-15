# Result

## Status
completed

## Summary
Implemented T-AUD-692 (OBDLab input units: F-C3-8, F-C3-16, and R1b Correction 01):
- **R1 (F-C3-8):** In `labs/obdlab/obdlab/core/o2_normalizer.py`, `O2Normalizer._wideband_passthrough()` now raises `PIDValidationError` naming both the value and the valid range `[0.7, 1.3]` when `pid_wideband_equivalence_ratio` is outside `[_LAMBDA_MIN, _LAMBDA_MAX]`, instead of silently clamping and returning `O2FailureMode.NO_FAULT`. Values inside `[0.7, 1.3]` are unchanged.
- **R1b (Correction 01):** In `apps/wired/wired/composition.py`, `_out_of_range_input()` now validates `pid_wideband_equivalence_ratio` against `_LAMBDA_MIN`–`_LAMBDA_MAX` imported directly from `obdlab.core.o2_normalizer` (without adding the key to `_OBD_RAW_RANGES`), so `diagnose()` returns the structured `OBD_INPUT_OUT_OF_RANGE` (`FATAL_INCOMPLETE` / `invalid_input`) abort naming the key and `0.7–1.3` instead of letting `PIDValidationError` escape. Added NEW `apps/wired/tests/test_t_aud_692_wideband_abort.py` (`0.65` and `1.35` failed on the pre-R1b worktree with `PIDValidationError` and now return `OBD_INPUT_OUT_OF_RANGE`; `0.7` and `1.3` return a verdict).
- **R2 (F-C3-16):** In `labs/obdlab/obdlab/core/pid_ingestion_validator.py`, `PIDIngestionValidator._apply_unit_conversions()` now converts `manifold_vacuum_inhg` as gauge vacuum to absolute MAP kPa via `101.325 - inHg * 3.38639` (`18 inHg -> 40.37 kPa`), and raises `PIDValidationError` when the resulting absolute MAP is `<= 0`.
- **R3:** Added 3 NEW unit tests in `labs/obdlab/tests/unit/test_t_aud_692_units.py` (all 3 failed on base `f4b8ee25` for their finding reasons and pass after), added 4 NEW parametrized tests in `apps/wired/tests/test_t_aud_692_wideband_abort.py`, and updated 4 existing same-lab tests/fixtures that pinned the old clamping/multiplication behaviour in place.

## Files changed
Task `### Files to touch ###`:
- `labs/obdlab/obdlab/core/o2_normalizer.py` (MODIFY: R1)
- `labs/obdlab/obdlab/core/pid_ingestion_validator.py` (MODIFY: R2)
- `labs/obdlab/tests/unit/test_t_aud_692_units.py` (CREATE: R3)
- `apps/wired/wired/composition.py` (MODIFY: R1b)
- `apps/wired/tests/test_t_aud_692_wideband_abort.py` (CREATE: R1b)
- `apps/wired/audit_tasks/progress_notes/T-AUD-692.md` (CREATE/UPDATE)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-692.md` (CREATE/UPDATE)

Existing same-lab tests/fixtures updated in place (pinned old behaviour; authorised per R3 and lane rules):
- `labs/obdlab/tests/unit/test_o2_normalizer.py` (`test_wideband_out_of_range_degrade`: updated from expecting clamped `O2_CHANNEL_FAULT` to asserting `PIDValidationError` naming value and `[0.7, 1.3]`)
- `labs/obdlab/tests/unit/test_pid_ingestion_validator.py` (`test_convert_inhg_to_kpa`: updated expected `manifold_vacuum_kpa` for `10.0 inHg` from `33.86` to `101.325 - 10.0 * 3.38639`)
- `labs/obdlab/tests/fixtures/descriptor.py` (`lambda_delta_rich` and `lambda_delta_lean` box `dims`: updated `pid_wideband_equivalence_ratio` intervals from `(0.5, 0.949)` / `(1.051, 2.0)` to `(0.7, 0.949)` / `(1.051, 1.3)` so boundary-move sampling stays within the valid wideband range)
- `labs/obdlab/tests/pid_logset/logset.json` (`pid_case_10_wideband_clamp_lean` and `pid_case_11_wideband_clamp_rich`: updated from old `expected_obd_signature` clamp assertions to `expected_rejection` `PIDValidationError`)

## Commands executed
- Baseline First action & Preconditions on `f4b8ee25` (`agy/T-AUD-692`)
- Baseline probes `F-C3-8.py` and `F-C3-16.py`
- Red gate (R1/R2): `pytest -p no:cacheprovider -q --tb=short tests/unit/test_t_aud_692_units.py` on base (`3 failed in 0.27s`)
- Red gate (R1b): `pytest -p no:cacheprovider -q --tb=short tests/test_t_aud_692_wideband_abort.py` on pre-R1b worktree (`2 failed, 2 passed in 1.01s`)
- Inner loop: `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` (0 errors on all new/changed lines), plus `apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py` (`3 passed in 0.44s`)
- Verification steps 1–5 (with `PYTHONPATH=C:\4DApp\.agy\T-AUD-692\labs\obdlab;C:\4DApp\.agy\T-AUD-692\apps\wired`, `PYTHONDONTWRITEBYTECODE=1`, `PYTHONUTF8=1`)

## Validation evidence
- **Step 1 (`F-C3-8.py`):**
  - `0.5`, `0.69`, `1.31`, `1.6` raise `PIDValidationError: pid_wideband_equivalence_ratio=<v> outside valid range [0.7, 1.3]`
  - `0.7` and `1.3` return `normalized_obd_lambda=0.7/1.3 o2_failure_mode=WIDEBAND_OFFSET_CANDIDATE` (same as base)
  - `F-C3-8: defect not reproduced`
- **Step 2 (`F-C3-16.py`):**
  - `manifold_vacuum_inhg=18 (a typical idle vacuum-gauge reading) -> manifold_vacuum_kpa=40.4 ve=48.5 VALID` (was `60.9 ve=32.1 FAULT_VE_IDLE_COLLAPSE` on base)
- **Step 3 (`labs/obdlab` pytest):** `586 passed in 1.37s` (base `583 passed` + 3 NEW tests; 0 failed, 0 errors)
- **Step 4 (`apps/wired` pytest):** `216 passed in 8.94s` (base `212 passed` + 4 NEW tests in `test_t_aud_692_wideband_abort.py`; 0 failed, 0 errors)
- **Step 5 (`git diff HEAD --stat` & `git status --porcelain`):** Only the files listed under `## Files changed` above plus the 2 Cowork task-spec files preserved untouched.

## Criteria
| # | Criterion | Status | Evidence |
|---|---|---|---|
| 1 | Steps 1–2 print the after-state | MET | Step 1: `0.5`/`0.69`/`1.31`/`1.6` raise `PIDValidationError`, `0.7`/`1.3` unchanged, `F-C3-8: defect not reproduced`. Step 2: `manifold_vacuum_inhg=18 -> manifold_vacuum_kpa=40.4 ve=48.5 VALID`. |
| 2 | NEW `labs/obdlab/tests/unit/test_t_aud_692_units.py` fails on base and passes after; NEW `apps/wired/tests/test_t_aud_692_wideband_abort.py` fails on pre-R1b worktree and passes after | MET | Red gate `test_t_aud_692_units.py` on `f4b8ee25`: `3 failed in 0.27s`; red gate `test_t_aud_692_wideband_abort.py` on pre-R1b worktree: `2 failed, 2 passed in 1.01s` (`PIDValidationError`). After fixes: all pass. |
| 3 | Steps 3–4 pass | MET | `labs/obdlab`: `586 passed in 1.37s`; `apps/wired`: `216 passed in 8.94s`. |
| 4 | `git diff HEAD --stat` lists only authorised paths | MET | `git diff HEAD --stat` and `git status --porcelain` list only `### Files to touch ###`, the 4 same-lab pinned tests/fixtures authorised by R3 and lane rules, and Cowork's 2 pre-existing task-spec edits preserved untouched. |

## Decisions the task did not specify
- Handled `manifold_vacuum_inhg` explicitly in `PIDIngestionValidator._apply_unit_conversions()` before the generic `_UNIT_CONVERSIONS` loop so gauge-vacuum subtraction (`101.325 - v * 3.38639`) and the `<= 0` guard apply specifically to `manifold_vacuum_inhg` without altering generic absolute-pressure `_inhg` suffix handling.
- Used `101.325` kPa (P1) as the barometric pressure constant because `PIDIngestionValidator` does not read any barometric key (verified 0 matches for `baro` in `labs/obdlab/obdlab/`).
- Extracted `_parse_bounded_number()` in `apps/wired/wired/composition.py` so `_raw_obd_value()` and the R1b `pid_wideband_equivalence_ratio` check in `_out_of_range_input()` share identical finite/numeric/range validation and error formatting without adding `pid_wideband_equivalence_ratio` to `_OBD_RAW_RANGES`.

## Pre-existing changes preserved
- `apps/wired/audit_tasks/T-AUD-692_obdlab_input_units_692(2).md` (modified by Cowork to add R1b Correction 01; untouched by this run)
- `apps/wired/audit_tasks/authoring/T-AUD-692.author.md` (modified by Cowork; untouched by this run)

## Rollback
Not yet committed (Cowork commits on promotion). To revert code/test changes in this worktree: `git restore labs/obdlab/ apps/wired/wired/composition.py` and remove untracked `labs/obdlab/tests/unit/test_t_aud_692_units.py`, `apps/wired/tests/test_t_aud_692_wideband_abort.py`, `apps/wired/audit_tasks/progress_notes/T-AUD-692.md`, and `apps/wired/audit_tasks/results/RESULT_T-AUD-692.md`.

## Remaining risks or uncertainties
- `F-C3-16.py` still prints `report probe FAILED (defect reproduces)` because of the unrelated `{'coolant_temp_f': None} -> KeyError: 'coolant_temp_c'` row in `test_f16_unit_conversion_unguarded()` (out of scope for T-AUD-692; `manifold_vacuum_inhg=18` now prints `manifold_vacuum_kpa=40.4 ve=48.5 VALID` as required by Verification step 2).
