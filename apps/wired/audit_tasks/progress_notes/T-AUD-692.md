# Progress Note — T-AUD-692

## Readiness challenge
- **(a) Starting state matches task:** YES — worktree on `agy/T-AUD-692` (expected per lane override) at `BASE=f4b8ee25`; `git status --porcelain` clean before edits; all 4 Preconditions files exist; `pid_ingestion_validator.py:23` has `"_inhg": ("_kpa", lambda v: v * 3.386)` (generic suffix entry; the literal string `manifold_vacuum_inhg` is not in the base file, which is why the First action grep returned 0 lines, while probe F-C3-16 reproduces P0 `manifold_vacuum_inhg=18 -> manifold_vacuum_kpa=60.9`); baseline suites pass (`labs/obdlab`: `583 passed in 1.45s`, `apps/wired`: `212 passed in 8.07s`).
- **(b) Test fails for intended reason:** YES — both baseline probes (`F-C3-8.py` and `F-C3-16.py`) reproduced their exact defects on `f4b8ee25`, and all 3 NEW unit tests in `labs/obdlab/tests/unit/test_t_aud_692_units.py` failed on the base for their exact finding reasons (red-gate lines pasted below).
- **(c) Independently derived decisive expected value compared with test:** YES — for R1, wideband ratio outside `[_LAMBDA_MIN, _LAMBDA_MAX]` (`[0.7, 1.3]`) raises `PIDValidationError` naming both value and range (so `0.5`, `0.69`, `1.31`, `1.6` raise while `0.7`, `1.0`, `1.3` pass unchanged); for R2, `101.325 - 18.0 * 3.38639 = 40.36998 kPa` (`40.37 ± 0.01 kPa`, printed as `40.4` by probe F-C3-16), and `101.325 - 30.0 * 3.38639 = -0.2667 kPa <= 0` (and exact `0.0`) raise `PIDValidationError`.
- **(d) No contradiction or missing decision prevents implementation:** YES — `pid_ingestion_validator.py` does not currently read any barometric pressure key (0 matches for `baro` across `labs/obdlab/obdlab/`), so R2's fallback `101.325 kPa` applies unambiguously; two existing unit tests (`test_o2_normalizer.py::test_wideband_out_of_range_degrade` and `test_pid_ingestion_validator.py::test_convert_inhg_to_kpa`) pin the old behaviour and are explicitly authorised to update in place by R3 and the lane rules.
- **(e) Teach-back:** T-AUD-692 makes `O2Normalizer._wideband_passthrough()` raise `PIDValidationError` (naming the value and `[0.7, 1.3]` range) instead of silently clamping out-of-range wideband λ, and converts `manifold_vacuum_inhg` in `PIDIngestionValidator._apply_unit_conversions()` from gauge vacuum to absolute MAP kPa (`101.325 - inHg * 3.38639`, raising `PIDValidationError` when `<= 0`). The decisive checks are probes `F-C3-8.py` and `F-C3-16.py` showing the after-state (`0.5`/`1.6` raising, `18 inHg -> 40.4 kPa`), the 3 NEW unit tests passing, and full `labs/obdlab` and `apps/wired` suites passing.

## Assumptions worked past
- `pid_ingestion_validator.py` converts `_inhg` via the generic `_UNIT_CONVERSIONS` table (line 23) rather than naming `manifold_vacuum_inhg` literally; handled `manifold_vacuum_inhg` explicitly in `_apply_unit_conversions()` so gauge-vacuum subtraction (`101.325 - v * 3.38639`) and the `<= 0` guard apply specifically to `manifold_vacuum_inhg` without altering generic absolute-pressure `_inhg` suffix handling.
- No barometric key is read by `PIDIngestionValidator` (verified 0 matches for `baro` in `labs/obdlab/obdlab/`), so standard sea-level barometric pressure `101.325 kPa` (P1) is used per R2.
- Per lane override in `T-AUD-692.go.txt`, probes and pytest suites run with `PYTHONPATH=C:\4DApp\.agy\T-AUD-692\labs\obdlab` (without `-I`) so the worktree's `obdlab` package is tested rather than `.venv`'s editable install at `C:/4DApp/repo`.
- Updated the two existing unit tests that pinned the old behaviour (`labs/obdlab/tests/unit/test_o2_normalizer.py::test_wideband_out_of_range_degrade` and `labs/obdlab/tests/unit/test_pid_ingestion_validator.py::test_convert_inhg_to_kpa`) in place per R3 and lane rules.

## Baseline (First action & Probes 1–2 on `f4b8ee25`)
- Start UTC: `2026-12-13T23:03:11Z`
- `git status --porcelain`: clean
- `git branch --show-current`: `agy/T-AUD-692`
- `git rev-parse --short HEAD`: `f4b8ee25`
- Preconditions: `checked` (all 4 files present)
- Baseline pytest:
  - `labs/obdlab`: `583 passed in 1.45s`
  - `apps/wired`: `212 passed in 8.07s`

```text
=== STEP 1 (base): F-C3-8 ===
wideband ratio 0.5 -> normalized_obd_lambda=0.7 o2_failure_mode=NO_FAULT
wideband ratio 0.69 -> normalized_obd_lambda=0.7 o2_failure_mode=NO_FAULT
wideband ratio 0.7 -> normalized_obd_lambda=0.7 o2_failure_mode=WIDEBAND_OFFSET_CANDIDATE
wideband ratio 1.3 -> normalized_obd_lambda=1.3 o2_failure_mode=WIDEBAND_OFFSET_CANDIDATE
wideband ratio 1.31 -> normalized_obd_lambda=1.3 o2_failure_mode=NO_FAULT
wideband ratio 1.6 -> normalized_obd_lambda=1.3 o2_failure_mode=NO_FAULT
wideband ratio inf -> PIDValidationError: pid_wideband_equivalence_ratio must be finite, got inf
'o2_normalization_mode' in OBDLivePayload fields: False
F-C3-8: defect reproduces (clamped lambda reported NO_FAULT)

=== STEP 2 (base): F-C3-16 ===
F-C3-16: report probe FAILED (defect reproduces):
{'coolant_temp_f': None} -> KeyError: 'coolant_temp_c'
{'coolant_temp_f': '194'} -> PIDValidationError coolant_temp_f: expected numeric, got str
{'mass_airflow_lbmin': None} -> accepted
manifold_vacuum_inhg=18 (a typical idle vacuum-gauge reading) -> manifold_vacuum_kpa=60.9 ve=32.1 FAULT_VE_IDLE_COLLAPSE
no coolant field at all -> KeyError: 'coolant_temp_c'
```

## Red Gate — NEW tests on base `f4b8ee25` (R3)
Command: `PYTHONPATH=C:\4DApp\.agy\T-AUD-692\labs\obdlab PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q --tb=short tests/unit/test_t_aud_692_units.py` (from `labs/obdlab`)
Result: `3 failed in 0.27s`
- `test_r1_wideband_out_of_range_raises`: `E   Failed: DID NOT RAISE PIDValidationError` (at `bad_ratio = 0.5`)
- `test_r2_manifold_vacuum_inhg_gauge_to_absolute_map`: `E   assert 60.948 == 40.37 ± 0.01`
- `test_r2_manifold_vacuum_inhg_non_positive_map_raises`: `E   Failed: DID NOT RAISE PIDValidationError` (at `excessive_inhg = 101.325 / 3.38639`)

## Red Gate — R1b Correction 01 on worktree before `composition.py` edit
Command: `PYTHONPATH=C:\4DApp\.agy\T-AUD-692\labs\obdlab;C:\4DApp\.agy\T-AUD-692\apps\wired PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q --tb=short tests/test_t_aud_692_wideband_abort.py` (from `apps/wired`)
Result: `2 failed, 2 passed in 1.01s`
- `test_diagnose_wideband_out_of_range_aborts[0.65]`: `E   obdlab.core.exceptions.PIDValidationError: pid_wideband_equivalence_ratio=0.65 outside valid range [0.7, 1.3]`
- `test_diagnose_wideband_out_of_range_aborts[1.35]`: `E   obdlab.core.exceptions.PIDValidationError: pid_wideband_equivalence_ratio=1.35 outside valid range [0.7, 1.3]`
- `test_diagnose_wideband_in_range_returns_verdict[0.7]` & `[1.3]`: passed

## Time

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| impl_and_verify | 2026-12-13T23:03:11Z | 2026-12-13T23:06:49Z | 3.6 | ABSENT |
| r1b_correction_01 | 2026-12-13T23:17:36Z | 2026-12-13T23:19:29Z | 1.9 | ABSENT |

## VERIFICATION GATE
- Status: `CLEAN`
- Inner loop on touched `.py` files:
  - OBDLab (`o2_normalizer.py`, `pid_ingestion_validator.py`, `test_t_aud_692_units.py`, `test_o2_normalizer.py`, `test_pid_ingestion_validator.py`, `descriptor.py`): `py_compile` exit 0, `ruff check` exit 0, `ruff check --select S` exit 0, `pyright` 0 errors.
  - Wired (`apps/wired/wired/composition.py`, `apps/wired/tests/test_t_aud_692_wideband_abort.py`): `py_compile` exit 0, `ruff check` `All checks passed!` (exit 0), `ruff check --select S apps/wired/wired/composition.py` `All checks passed!` (exit 0), `pyright` on `test_t_aud_692_wideband_abort.py`: `0 errors, 0 warnings, 0 informations` (exit 0; `composition.py` has 6 pre-existing errors on untouched lines 278, 690, 692, 694, 698, 700 and 0 errors on changed lines).
  - UI pin check (`apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py`): `3 passed in 0.44s` (`_OBD_RAW_RANGES` untouched).
- Post-edit Verification steps 1–5 (with `PYTHONPATH=C:\4DApp\.agy\T-AUD-692\labs\obdlab;C:\4DApp\.agy\T-AUD-692\apps\wired`):
  - Step 1 (`F-C3-8.py`): `0.5`, `0.69`, `1.31`, `1.6` raise `PIDValidationError` naming value and `[0.7, 1.3]`; `0.7` and `1.3` pass as on base (`WIDEBAND_OFFSET_CANDIDATE`); `F-C3-8: defect not reproduced` (exit 0)
  - Step 2 (`F-C3-16.py`): `manifold_vacuum_inhg=18 (a typical idle vacuum-gauge reading) -> manifold_vacuum_kpa=40.4 ve=48.5 VALID` (exit 0)
  - Step 3 (`labs/obdlab` pytest): `586 passed in 1.37s` (base `583 passed` + 3 NEW tests; exit 0)
  - Step 4 (`apps/wired` pytest): `216 passed in 8.94s` (base `212 passed` + 4 NEW tests in `test_t_aud_692_wideband_abort.py`; exit 0)
  - Step 5 (`git diff HEAD --stat` & `git status --porcelain`): only authorised `### Files to touch ###` paths plus the 4 same-lab tests/fixtures updated in place per R3 and lane rules (plus Cowork's 2 pre-existing task-file edits preserved untouched).

## CODE REVIEW
- Status: `CLEAN`
- **Scope (BLOCKING):** PASS — only `o2_normalizer.py`, `pid_ingestion_validator.py`, `test_t_aud_692_units.py`, `apps/wired/wired/composition.py`, `apps/wired/tests/test_t_aud_692_wideband_abort.py`, the 4 same-lab pinned tests/fixtures (`test_o2_normalizer.py`, `test_pid_ingestion_validator.py`, `descriptor.py`, `logset.json`), `T-AUD-692.md`, and `RESULT_T-AUD-692.md` were touched. `_OBD_RAW_RANGES` was not modified.
- **Contracts (BLOCKING):** PASS — no new schema fields added; `PIDValidationError` is the documented validation error for `O2Normalizer` / `PIDIngestionValidator`, and `diagnose()` returns the existing structured `OBD_INPUT_OUT_OF_RANGE` (`FATAL_INCOMPLETE` / `invalid_input`) abort naming `pid_wideband_equivalence_ratio` and `0.7–1.3`.
- **Provenance (BLOCKING):** PASS — `_STANDARD_BARO_KPA = 101.325` and `_INHG_TO_KPA = 3.38639` carry `# wiki: §3.2` citations; `_LAMBDA_MIN = 0.7` and `_LAMBDA_MAX = 1.3` carry `# wiki: §5` citations and are imported directly from `obdlab.core.o2_normalizer` in `apps/wired/wired/composition.py` (never copied).
- **Boundaries (BLOCKING):** PASS — no cross-lab imports inside `labs/`; `apps/wired` already imports from `obdlab`.
- **Tests:** PASS — all NEW tests (3 in `test_t_aud_692_units.py` on base, 2 out-of-range cases in `test_t_aud_692_wideband_abort.py` on pre-R1b worktree) failed for their intended reasons and pass after; 4 existing same-lab tests/fixtures pinning old behaviour were updated in place; `labs/obdlab` (`586 passed`), `apps/wired` (`216 passed`), and `apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py` (`3 passed`) all green.
- **Structural craft:** PASS — shared `_parse_bounded_number()` helper keeps `_raw_obd_value()` and `_out_of_range_input()` consistent without touching `_OBD_RAW_RANGES`.
