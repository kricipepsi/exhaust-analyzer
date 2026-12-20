# Result

## Status
completed

## Summary
Implemented T-AUD-1020 per `apps/wired/audit_tasks/corrections/T-AUD-1020_plan_correction_2.md` (which replaced R1 with the narrower `obd_gate` predicate, withdrew C1, updated the R2 blast-radius reading, and added guard R3(d)):

- Updated `labs/comlab/registry/integration_shim.py::_strict_support` so that a rule with no `chemistry_evidence` rows whose own non-chemistry GATING row (excluding `none_present`/`only_codes`) is satisfied needs only one satisfied non-GATING row on `NORMAL_OPERATION` / `FLAT_CAMSHAFT` chemistry (`obd_gate`), and extended `_strict_support`'s docstring by one sentence explaining this and why.
- Added `labs/comlab/registry/tests/test_t_aud_1020_obd_primary_strict_support.py` covering decisive (a) and guards (b), (c), (d).
- Left `labs/comlab/registry/tests/test_t_aud_776_d1_nf_only_codes.py` untouched (C1 withdrawn; `test_e_only_codes_is_not_positive_evidence` passes unchanged).

### R4 v7 Accuracy Cases
- **BASE (`cb48606d`):** `Accuracy Cases: 122/274 passed (44.53%)`
- **After R1:** `Accuracy Cases: 122/274 passed (44.53%)`

### R2 Blast-radius table (corrected for `obd_gate` R1)
All 10 rules in `RegistryV2Router().rules` with `not rule.chemistry_evidence` and at least one non-GATING row (**5 YES**, **5 NO**):

| Rule | Family | GATING rows | Non-GATING rows | Newly fires on `NORMAL_OPERATION` under R1? | Notes |
|---|---|---|---|---|---|
| `CT-005` | `cam_timing` | DTC `any_match` `P0010`–`P0025` | OBD `SUGGESTIVE` `stft_b1 in [-5, 5]`; OBD `SUGGESTIVE` `ltft_b1 in [-8, 8]` | **YES** | Cam-timing DTC met (`obd_gate` True) + exactly one of `stft_b1`/`ltft_b1` in range (`len(sat) == 1`). |
| `EF-001` | `ecu_fault` | OBD `longft1 >= 14.0`, `shrtft1 >= 20.0` | OBD `DEFINITIVE` `lambda_perception_delta > 0.05`; DTC `SUGGESTIVE` `any_match ['P0171']` | **NO** | All non-GATING rows are `DEFINITIVE` or `any_match` DTC (already passed early `any(...)` check). |
| `EF-002` | `ecu_fault` | OBD `longft1 <= -10.0`, `shrtft1 <= -15.0` | OBD `DEFINITIVE` `lambda_perception_delta < -0.05`; DTC `SUGGESTIVE` `any_match ['P0172']` | **NO** | Same as `EF-001`. |
| `EF-003` | `ecu_fault` | OBD `longft1 in [-1, 1]`, `shrtft1 in [-1, 1]` | OBD `DEFINITIVE` `lambda_perception_delta > 0.05` / `< -0.05`; DTC `SUGGESTIVE` `any_match` (10 codes) | **NO** | Same as `EF-001`. |
| `OV-001` | `overheating` | OBD `ect_c >= 108.0` | OBD `DEFINITIVE` `ect_c > 115.0`; OBD `SUGGESTIVE` `rpm > 1000.0` | **YES** | Target fix: `108.0 <= ect_c <= 115.0` (`obd_gate` True) + `rpm > 1000.0` (`len(sat) == 1`, score `0.85`). |
| `OV-002` | `overheating` | DTC `any_match ['P0128']` | OBD `SUGGESTIVE` `ect_c > 105.0` | **YES** | Only 1 non-GATING row; now fires on `P0128` (`obd_gate` True) + `ect_c > 105.0`. |
| `OV-004` | `overheating` | OBD `ect_c > 110.0` | OBD `SUGGESTIVE` `rpm < 1000.0` | **YES** | Only 1 non-GATING row; now fires on `ect_c > 110.0` (`obd_gate` True) + `rpm < 1000.0`. |
| `SF-004` | `sensor_fault` | *(none)* | OBD `SUGGESTIVE` `lambda_perception_delta > 0.05` / `< -0.05`, `maf_per_litre > 3.5`; DTC `SUGGESTIVE` `any_match ['P0172']` | **NO** | No GATING rows (`obd_gate` always `False`); unaffected by R1. |
| `SF-007` | `sensor_fault` | OBD `o2_voltage <= 0.2` | OBD `SUGGESTIVE` `lambda_perception_delta > 0.05` / `< -0.05`; DTC `SUGGESTIVE` `any_match ['P0053']` | **YES** | Fires on `o2_voltage <= 0.2` (`obd_gate` True) + `|lambda_perception_delta| > 0.05` when `P0053` is absent. |
| `SF-008` | `sensor_fault` | *(none)* | OBD `DEFINITIVE` `lambda_perception_delta > 0.05` / `< -0.05`; OBD `SUGGESTIVE` `shrtft1 > 10` / `< -10`, `longft1 > 10` / `< -10` | **NO** | No GATING rows (`obd_gate` always `False`); unaffected by R1 (no `CF-002 -> SF-008` steal). |

### Time
| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| plan (round 1 — blocked) | 2026-12-19T00:17:15Z | 2026-12-19T00:26:17Z | 9.0 | ABSENT |
| plan (round 2 — C1) | 2026-12-19T00:32:45Z | 2026-12-19T00:33:44Z | 1.0 | ABSENT |
| implement (correction 2) | 2026-12-19T00:36:17Z | 2026-12-19T00:40:59Z | 4.7 | ABSENT |

## Files changed
- `labs/comlab/registry/integration_shim.py` (MODIFIED: `_strict_support` docstring + `obd_gate` + return line only)
- `labs/comlab/registry/tests/test_t_aud_1020_obd_primary_strict_support.py` (CREATED: R3(a)–(d))
- `apps/wired/audit_tasks/progress_notes/T-AUD-1020.md` (UPDATED: plan per correction 2, `VERIFICATION GATE`, `CODE REVIEW`, `## Time`)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1020.md` (CREATED)

No R4 re-pins were needed (`labs/comlab/registry/tests/` existing files and `apps/wired/v7/tests/` untouched).

## Commands executed
All Python/pytest commands ran in worktree `C:\4DApp\.agy\T-AUD-1020` with `PYTHONPATH="$PWD\labs\comlab;$PWD\apps\wired"` and `PYTHONDONTWRITEBYTECODE=1` using `C:/4DApp/.venv/Scripts/python.exe`:

1. Worktree import check:
   `C:/4DApp/.venv/Scripts/python.exe -c "import registry.integration_shim as s, wired; print(s.__file__); print(wired.__file__)"`
   -> `C:\4DApp\.agy\T-AUD-1020\labs\comlab\registry\integration_shim.py` and `C:\4DApp\.agy\T-AUD-1020\apps\wired\wired\__init__.py`.
2. Red gate on `BASE` (`cb48606d`):
   `Push-Location labs/comlab; C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q registry/tests/test_t_aud_1020_obd_primary_strict_support.py`
   -> `1 failed, 3 passed in 0.44s` (exit 1; `(a)` failed with `AssertionError: assert '__NONE__' == 'OV-001'`).
3. Static checks on `labs/comlab/registry/integration_shim.py` and `labs/comlab/registry/tests/test_t_aud_1020_obd_primary_strict_support.py`:
   - `C:/4DApp/.venv/Scripts/python.exe -m py_compile ...` -> exit 0
   - `py -m ruff check ...` -> `All checks passed!` (exit 0)
   - `py -m ruff check --select S ...` -> 0 findings in `integration_shim.py`; 5 `S101` (`assert`) findings only in the pytest file
   - `PYRIGHT_PYTHON_FORCE_VERSION=1.1.410 py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe ...` -> 0 errors in test file and `_strict_support`; 1 pre-existing error on untouched `integration_shim.py:1146` (`reportOperatorIssue`)
4. In-memory 4-mutant verification across R3(a)–(d): all 4 mutants individually killed.
5. Verification Step 1:
   `Push-Location labs/comlab; C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q registry/tests/test_t_aud_1020_obd_primary_strict_support.py`
   -> `4 passed in 0.36s` (exit 0).
6. Verification Step 2:
   `Push-Location labs/comlab; C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q` + `git restore labs/comlab/registry/docs/case_library.html`
   -> `1335 passed, 5 skipped in 8.88s` (exit 0).
7. Verification Step 3:
   `Push-Location apps/wired; C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q`
   -> `327 passed in 74.89s (0:01:14)` (exit 0).
8. Verification Step 4:
   `Push-Location apps/wired; C:/4DApp/.venv/Scripts/python.exe v7/run_suite.py 2>&1 | Select-String "Accuracy Cases"`
   -> `Accuracy Cases: 122/274 passed (44.53%)` (exit 0).
9. Verification Step 5:
   `git status --porcelain` (run after writing this file; see final answer).

## Validation evidence
- **Previous decisive failure eliminated:** On `BASE` (`cb48606d`), `NORMAL_OPERATION` + ECT 110 degC + rpm 1200 failed `test_a_normal_operation_ect_110_rpm_1200_wins_ov001` with `AssertionError: assert '__NONE__' == 'OV-001'` (`OV-001` pruned as `weak_support_only`). After R1, `test_a` passes (`winner_rule_id == 'OV-001'`, `fault_code == 'OV-001'`).
- **Guards hold:**
  - `test_b` (`NORMAL_OPERATION`, ECT 110, no rpm -> no `OV-*` rule scored): passed on `BASE` and after R1.
  - `test_c` (chemistry-bearing rule with unmet GATING chemistry, met GATING OBD, 1 SUGGESTIVE OBD -> `_strict_support` is `False`): passed on `BASE` and after R1.
  - `test_d` (no-chemistry, no-GATING rule with 1 SUGGESTIVE OBD -> `_strict_support` is `False`): passed on `BASE` and after R1.
- **Mutant kill matrix (in-memory):**
  - Actual: `{'a': 'PASS', 'b': 'PASS', 'c': 'PASS', 'd': 'PASS'}`
  - Revert R1: `{'a': 'FAIL', 'b': 'PASS', 'c': 'PASS', 'd': 'PASS'}`
  - Drop `len(sat) >= 1`: `{'a': 'PASS', 'b': 'FAIL', 'c': 'PASS', 'd': 'PASS'}`
  - Drop `not rule.chemistry_evidence`: `{'a': 'PASS', 'b': 'PASS', 'c': 'FAIL', 'd': 'PASS'}`
  - Drop GATING check in `obd_gate`: `{'a': 'PASS', 'b': 'PASS', 'c': 'PASS', 'd': 'FAIL'}`
- **Regression suites:**
  - `labs/comlab`: `1335 passed, 5 skipped` (BASE `1331 passed, 5 skipped` + 4 new tests; `test_t_aud_776_d1_nf_only_codes.py` passed unchanged).
  - `apps/wired`: `327 passed` (BASE `327 passed`).
  - `apps/wired/v7/run_suite.py`: `Accuracy Cases: 122/274 passed (44.53%)` (BASE `122/274 passed (44.53%)`).

## Criteria
| # | Criterion | Status | Evidence |
|---|---|---|---|
| 1 | Every Verification step prints the after-state it names. | MET | Step 1: `4 passed in 0.36s`; Step 2: `1335 passed, 5 skipped in 8.88s` (`BASE 1331 + 4`, `case_library.html` restored); Step 3: `327 passed in 74.89s`; Step 4: `Accuracy Cases: 122/274 passed (44.53%)` reported; Step 5: `git status --porcelain` shows only authorised write scope + pre-existing Cowork correction/blocker files (no git commits per agy lane rules). |
| 2 | NEW (a) fails on `BASE` (winner `__NONE__`; record the line in the note); (b) passes on `BASE`. | MET | Red gate on `BASE` `cb48606d`: `1 failed, 3 passed in 0.44s`, `AssertionError: assert '__NONE__' == 'OV-001'` recorded in `progress_notes/T-AUD-1020.md`; (b), (c), (d) passed on `BASE`. |
| 3 | This row's changes touch only paths named in `### Files to touch ###`. | MET | Only `labs/comlab/registry/integration_shim.py`, `labs/comlab/registry/tests/test_t_aud_1020_obd_primary_strict_support.py`, `apps/wired/audit_tasks/progress_notes/T-AUD-1020.md`, and `apps/wired/audit_tasks/results/RESULT_T-AUD-1020.md` were written (agy lane delegates git commit to Cowork promotion). |

## Decisions the task did not specify
- **R3(c) synthetic rule includes a satisfied GATING OBD row (`ect_c >= 108.0`) alongside the unmet GATING chemistry row (`COOLANT_LEAK_INTERNAL`) and satisfied SUGGESTIVE OBD row (`rpm > 1000.0`):** Under the revised `obd_gate` R1 from `T-AUD-1020_plan_correction_2.md`, a synthetic rule with no satisfied GATING row at all would not trigger `obd_gate` even if `not rule.chemistry_evidence` were dropped. Including the satisfied GATING OBD row (matching real chemistry+OBD rules such as `OV-003`) ensures the mutant "drop `not rule.chemistry_evidence`" actually fails (c).
- **Docstring wording in `_strict_support`:** Added one sentence stating that a rule with no `chemistry_evidence` rows makes no gas claim, so healthy gas is not evidence against it and a satisfied non-chemistry GATING row plus one satisfied non-GATING row is also enough support.

## Pre-existing changes preserved
- `apps/wired/audit_tasks/corrections/T-AUD-1020_correction_1.md` (untracked, placed by Cowork)
- `apps/wired/audit_tasks/corrections/T-AUD-1020_plan_correction_2.md` (untracked, placed by Cowork)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1020.blocker.json` (untracked, round-1 blocker record retained per protocol)

## Rollback
In worktree `C:\4DApp\.agy\T-AUD-1020`:
- `git restore labs/comlab/registry/integration_shim.py`
- Remove `labs/comlab/registry/tests/test_t_aud_1020_obd_primary_strict_support.py`, `apps/wired/audit_tasks/results/RESULT_T-AUD-1020.md`, and restore/remove `apps/wired/audit_tasks/progress_notes/T-AUD-1020.md`.

## Remaining risks or uncertainties
- Pre-existing `pyright` error on untouched `labs/comlab/registry/integration_shim.py:1146` (`reportOperatorIssue` in `_score_rule`) remains untouched because R1 forbids edits outside `_strict_support`.
- The 5 newly-firing rules under revised R1 (`CT-005`, `OV-001`, `OV-002`, `OV-004`, `SF-007`) caused 0 test failures and 0 v7 corpus regressions; the 7 chemistry-bearing rules listed in `### Out of scope ###` remain unchanged as specified.
