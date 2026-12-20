# Result

## Status
completed

## Summary
Implemented T-AUD-858 (R1–R5) per the approved plan and Cowork corrections C1, C2, and C3 (`apps/wired/audit_tasks/corrections/T-AUD-858_plan_correction_1.md`):
- **R2 (`labs/vinlab/vinlab/decoder.py`, `labs/vinlab/wiki/10_decode_scope_rules.md`):** Raised `YearOutOfScopeError("Model year unknown; supported scope is 1990-2010")` in `RobustVINDecoder.decode_vin_payload` whenever `model_year is None`, deleted the unreachable `else 2000` upstream O2 arguments and `else Horizon.LEGACY` fallback (plus unused `Horizon` import and dead `model_year_unknown` branch), and updated `labs/vinlab/wiki/10_decode_scope_rules.md:222` to state `basic mode (YearOutOfScopeError; T-AUD-858)`.
- **R4 (`labs/vinlab/tests/unit/test_t_aud_858_unknown_year_basic_mode.py`, `audit/logic_20261213/probes/T-AUD-678/D3.py`):** Added decisive tests (a) `WDD1770441J098476`, (b) year-less PORT_INJECTION (`WVWZZZ1KZ0P012480`) and GDI (`VF7SA5FR80W511081`) VINs raising `YearOutOfScopeError` without calling `derive_upstream_o2_type`, and (c) 2005 in-scope guard (`WDBSK74F75F093354`). Added `D3.py` probe modelled on `D1.py`.
- **R3 (8 files in `labs/vinlab/tests/unit/`):** Re-pinned all 30 affected year-less VIN unit tests, keeping BASE `DECODED` and `RESOLVED_FLOOR` intact in `test_wmi_brands.py::test_engine_resolved_not_below_base` per C1. No edits needed in `apps/wired/tests/` or `apps/ui/tests/`.
- **R5 (`apps/wired/v7/run_suite.py`):**
  - BASE (`508e0b41`): `Accuracy Cases: 122/274 passed (44.53%)`
  - After: `Accuracy Cases: 120/274 passed (43.80%)`

Time recorded (`## Time`):

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| plan | 2026-12-18T23:34:03Z | 2026-12-18T23:42:04Z | 8.0 | ABSENT |
| implement | 2026-12-18T23:59:17Z | 2026-12-19T00:04:39Z | 5.4 | ABSENT |

*(Git branch/log paste skipped per agy lane rules; Cowork promotes and commits into `audit-T-AUD-fixes-20261211`.)*

## Files changed
- `labs/vinlab/vinlab/decoder.py` (MODIFIED: R2 H2 `model_year is None` gate + removed unreachable `else 2000`, `else Horizon.LEGACY`, unused `Horizon` import, and unreachable `model_year_unknown` flag / `model_year is not None` vref guard)
- `labs/vinlab/wiki/10_decode_scope_rules.md` (MODIFIED: line 222 updated to `basic mode (YearOutOfScopeError; T-AUD-858)` per R2 and C3)
- `labs/vinlab/tests/unit/test_t_aud_858_unknown_year_basic_mode.py` (CREATED: R4 tests (a), (b) ×2, (c))
- `audit/logic_20261213/probes/T-AUD-678/D3.py` (CREATED: R4 probe for year-less O2 derivation)
- `labs/vinlab/tests/unit/test_euro_unknown_horizon.py` (MODIFIED: R3 re-pin of 2 year-less tests to `YearOutOfScopeError`)
- `labs/vinlab/tests/unit/test_t_aud_861_unknown_year_partial.py` (MODIFIED: R3 re-pin of passthrough `Z` test to `YearOutOfScopeError`)
- `labs/vinlab/tests/unit/test_type_code_year.py` (MODIFIED: R3 re-pin of 9 type-code tests to check `_resolve_year(...)[0] is None` and `YearOutOfScopeError`)
- `labs/vinlab/tests/unit/test_decoder.py` (MODIFIED: R3 re-pin of 3 passthrough tests and replacement of `WDD1690321J749046` with `W0L0TGF672B013571` in `TestEuropeanChecksumBypass.EU_VINS`)
- `labs/vinlab/tests/unit/test_h1_diesel_map_rows.py` (MODIFIED: R3 replacement of year-less `JT111GJ9000023441` with in-scope 2007 diesel `4USFE43527LY77280`)
- `labs/vinlab/tests/unit/test_sensor_unknown.py` (MODIFIED: R3 replacement of year-less `JTDDR38T200058392` with in-scope 2004 0/0-row `JF1BP9LKB4G011913`)
- `labs/vinlab/tests/unit/test_vref_banks_induction.py` (MODIFIED: R3 replacement of year-less `JSAFTD62V00115689` with in-scope 2003 blank-map V6 `SAJAF51S73YD29577`)
- `labs/vinlab/tests/unit/test_wmi_brands.py` (MODIFIED: R3 re-pin of 5 year-less WMIs in `test_real_vin_decodes_true_make`; C1 re-pin of `test_engine_resolved_not_below_base` keeping BASE `DECODED` and `RESOLVED_FLOOR`)
- `apps/wired/audit_tasks/progress_notes/T-AUD-858.md` (MODIFIED: added C1/C2/C3 summary, `VERIFICATION GATE`, `CODE REVIEW`, and `implement` `## Time` row)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-858.md` (CREATED: this file)

## Commands executed
All Python/pytest commands ran from worktree `C:\4DApp\.agy\T-AUD-858` with `PYTHONDONTWRITEBYTECODE=1`, `PYTHONPATH="$PWD\labs\vinlab;$PWD\apps\wired;$PWD\apps\ui"`, `C:\4DApp\.venv\Scripts\python.exe`, `-p no:cacheprovider`, and no `-I`:
1. Worktree import sanity (`vinlab`, `wired`, `ui_payload` all imported from `C:\4DApp\.agy\T-AUD-858\...`).
2. Red gate on `BASE`: `pytest -p no:cacheprovider -q tests/unit/test_t_aud_858_unknown_year_basic_mode.py` and `D3.py`.
3. Static checks on all 11 touched `.py` files: `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`.
4. `D3.py` probe after R2 and in-memory R2-revert mutant check via `git show HEAD:labs/vinlab/vinlab/decoder.py`.
5. `### Verification ###` steps 1–7 (`test_t_aud_858_unknown_year_basic_mode.py`, `D1.py`, `labs/vinlab` suite, `apps/wired` suite, `apps/ui` suite, `apps/wired/v7/run_suite.py`, `git status --porcelain`).

## Validation evidence
- **Red gate on `BASE` (`508e0b41`):**
  - `test_t_aud_858_unknown_year_basic_mode.py`: `3 failed, 1 passed in 0.45s` (exit 1) — (a) and both (b) failed for intended reason; (c) passed.
  - `D3.py`: `REPRO D3 WVWZZZ1KZ0P012480 (PORT_INJECTION) model_year=None fuel=PORT_INJECTION upstream_o2_type=NARROWBAND; VF7SA5FR80W511081 (GDI) model_year=None fuel=GDI upstream_o2_type=NARROWBAND (year-less VIN received derived O2 type)` (exit 0).
- **Static checks (after edits):**
  - `py_compile`: exit 0 (11 files).
  - `py -m ruff check`: `All checks passed!` (exit 0, 11 files).
  - `py -m ruff check --select S`: `All checks passed!` on `decoder.py` and `D3.py` (exit 0); `All checks passed!` on the 9 test files with `--ignore S101` (exit 0).
  - `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`: `0 errors, 0 warnings, 0 informations` (exit 0, 11 files).
- **Probe `D3.py` (after R2):**
  - `NOREPRO D3 checked 2 year-less VINs: all raised YearOutOfScopeError (no O2 type derived)` (exit 1).
- **Mutant check (in-memory revert of `decoder.py` to `HEAD`):**
  - `3 failed, 1 passed in 0.40s` (rc 1) — (a) and both (b) fail.
- **Verification steps 1–7 (after R2 + R3 + R4):**
  - Step 1: `4 passed in 0.33s` (exit 0)
  - Step 2 (`D1.py`): `vinlab.decoder.YearOutOfScopeError: Model year unknown; supported scope is 1990-2010` (exit 1; no `REPRO` line; satisfies C2)
  - Step 3 (`labs/vinlab`): `452 passed, 8 skipped in 8.33s` (exit 0)
  - Step 4 (`apps/wired`): `327 passed in 66.60s (0:01:06)` (exit 0)
  - Step 5 (`apps/ui`): `171 passed in 23.94s` (exit 0)
  - Step 6 (`v7/run_suite.py`): `Accuracy Cases: 120/274 passed (43.80%)` (exit 0; BASE: `Accuracy Cases: 122/274 passed (44.53%)`)
  - Step 7 (`git status --porcelain`): shows only authorized task write scope plus pre-existing plan-phase files (`corrections/T-AUD-858_plan_correction_1.md`, `progress_notes/T-AUD-858.blocker.json`).

## Criteria
| # | Criterion | Status | Evidence |
|---|---|---|---|
| 1 | Every Verification step prints the after-state it names (with C2 applied to Step 2) | MET | Step 1: `4 passed`; Step 2: `YearOutOfScopeError` exit 1, no `REPRO` line (per C2); Step 3: `452 passed, 8 skipped`; Step 4: `327 passed`; Step 5: `171 passed`; Step 6: `Accuracy Cases: 120/274 passed (43.80%)`; Step 7: only authorized paths in `git status --porcelain` (uncommitted per agy lane rules). |
| 2 | Probe `D1.py` prints `REPRO` on `BASE` and stops reproducing after (C2: `YearOutOfScopeError`, no `REPRO`; NOREPRO carried by NEW (a) and `D3.py`); NEW (a) and (b) fail on `BASE` | MET | BASE: `D1.py` printed `REPRO D1 WDD1770441J098476 ...`, `D3.py` printed `REPRO D3 ...` (exit 0), NEW tests failed `3 failed, 1 passed` ((a) and both (b) failed). After: `D1.py` exited 1 with `YearOutOfScopeError` and no `REPRO` line, `D3.py` printed `NOREPRO D3 ...` (exit 1), NEW tests passed `4 passed`, and in-memory R2 revert mutant failed `3 failed, 1 passed`. |
| 3 | Changes touch only paths named in `### Files to touch ###` | MET | `git status --porcelain` lists only files inside `### Files to touch ###` plus pre-existing plan-phase files (`corrections/T-AUD-858_plan_correction_1.md`, `progress_notes/T-AUD-858.blocker.json`). |

## Decisions the task did not specify
- **Error message wording for unknown year:** Raised `YearOutOfScopeError(f"Model year unknown; supported scope is {_YEAR_MIN}-{_YEAR_MAX}")` in a separate `if model_year is None:` branch before the existing range check, keeping the existing out-of-range message intact while naming the unknown year per R2.
- **Unreachable `model_year is None` checks in `decoder.py`:** Removed dead `if model_year is None: conf_flags.append("model_year_unknown")` (lines 618–619) and simplified redundant `elif model_year is not None and not (...)` (line 642), while leaving `downstream_o2_present` (lines 418 and 459) untouched per Out of scope (T-AUD-678 D2).
- **C1 filtering of known out-of-range years in `test_wmi_brands.py::test_engine_resolved_not_below_base`:** On BASE, `_real_vins(wmi)` contains 18 known out-of-range VINs (`JTE`: 1, `KMH`: 7, `SAX`: 9, `WDB`: 1) that raised `YearOutOfScopeError` and were excluded from `DECODED`. In the `except YearOutOfScopeError:` handler required by C1, checked `if decoder._resolve_year(vin, wmi_rec)[0] is not None: continue` so known out-of-range years remain excluded while all unknown-year VINs are counted and engine-resolved, keeping both BASE `DECODED` and `RESOLVED_FLOOR` exact.
- **Replacement real VINs in R3 test re-pins:** Selected existing in-scope repo VINs (`W0L0TGF672B013571`, `4USFE43527LY77280`, `JF1BP9LKB4G011913`, `SAJAF51S73YD29577`) that exercise the same code paths (EU checksum bypass, H1 diesel guard, 0/0 sensor heuristic, blank-map V6 TecDoc count).

## Pre-existing changes preserved
- `apps/wired/audit_tasks/corrections/T-AUD-858_plan_correction_1.md` (untouched; Cowork plan review)
- `apps/wired/audit_tasks/progress_notes/T-AUD-858.blocker.json` (untouched; plan-phase soft finding for `D1.py`)

## Rollback
From worktree `C:\4DApp\.agy\T-AUD-858`:
- Restore modified tracked files: `git restore -- labs/vinlab/vinlab/decoder.py labs/vinlab/wiki/10_decode_scope_rules.md labs/vinlab/tests/unit/test_decoder.py labs/vinlab/tests/unit/test_euro_unknown_horizon.py labs/vinlab/tests/unit/test_h1_diesel_map_rows.py labs/vinlab/tests/unit/test_sensor_unknown.py labs/vinlab/tests/unit/test_t_aud_861_unknown_year_partial.py labs/vinlab/tests/unit/test_type_code_year.py labs/vinlab/tests/unit/test_vref_banks_induction.py labs/vinlab/tests/unit/test_wmi_brands.py`
- Remove created files: `labs/vinlab/tests/unit/test_t_aud_858_unknown_year_basic_mode.py`, `audit/logic_20261213/probes/T-AUD-678/D3.py`, `apps/wired/audit_tasks/results/RESULT_T-AUD-858.md` (and revert `apps/wired/audit_tasks/progress_notes/T-AUD-858.md`).

## Remaining risks or uncertainties
- `labs/vinlab/wiki/10_decode_scope_rules.md` §10.5–§10.6 still describe passthrough/unknown years as allowed because `### Files to touch ###` restricted wiki edits to line 222 only; Cowork may follow up on §10.5–§10.6 separately.
- `audit/logic_20261213/probes/T-AUD-678/D1.py` exits with an uncaught `YearOutOfScopeError` rather than printing `NOREPRO` (accepted under C2; Cowork may re-cut `D1.py` later).
- `apps/wired/v7/run_suite.py` shifted from `122/274 (44.53%)` to `120/274 (43.80%)` because the 27 year-less Mercedes corpus cases now take `_build_fallback_vin_dna` (`HORIZON_MODERN`, `vin_confidence="NONE"`) instead of `HORIZON_LEGACY` (reported per R5, never tuned).

## Cowork review correction (2026-12-19)
Second review (`recheck/reviews/T-AUD-858-R_review.md`, Opus read-only, APPROVE-WITH-NOTES) finding 1 upheld: the R3 replacement VIN `4USFE43527LY77280` in `test_h1_diesel_map_rows.py` is a petrol BMW (MSV80 3.0 I6, `cylinder_count_resolved.md:207`) rejected only through the weak `FE435 -> 306D3` map row, so the case pinned a false rejection. Cowork removed that one case; the synthetic case stays. vinlab 451 passed, 8 skipped after the removal. The false rejection itself is a pre-existing defect: T-AUD-1034.
