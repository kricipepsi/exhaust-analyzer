# Progress Note — T-AUD-690

## Readiness challenge
- **(a) Starting state matches task:** YES — worktree on `agy/T-AUD-690` (expected per lane override) at `BASE=4bad18b7`; `ve_engine.py` had 5 occurrences of `iat or 25.0` (P0); `payload.py:81` matches P1; `sensor_signal_translator.py:138` matches P2; `ve_engine.py:230` matches P3; all 7 Preconditions files exist; baseline suites pass (`labs/obdlab`: `568 passed in 1.26s`, `apps/wired`: `212 passed in 8.12s`).
- **(b) Test fails for intended reason:** YES — all four baseline probes (F-C3-5, F-C3-19, F-C3-14, F-D1-3) reproduced their exact defects on `4bad18b7`, and all four NEW unit tests in `labs/obdlab/tests/unit/test_t_aud_690_ve_inputs.py` failed on the base for their exact finding reasons (red-gate lines pasted below).
- **(c) Independently derived decisive expected value compared with test:** YES — IAT `0.0` K offset is `273.15 K` vs `298.15 K` at `25.0 °C` (~8.4% VE shift: `49.03%` vs `53.52%`); zero MAP/MAF at `rpm > 0` yields `ve_pct=0.0` and `VEValidity.UNKNOWN`; VE outside `[0.0, 200.0]` yields `ve_pct=0.0`, `VEValidity.UNKNOWN`, and `logger.warning` naming the raw value (`256.6951` for MAF=20, MAP=50, RPM=800, 2.0L); `FAULT_MAF_CONTAMINATION` fires only when `bucket == STRESS_IDLE`.
- **(d) No contradiction or missing decision prevents implementation:** YES — Cowork confirmed both prior `SCOPE` findings and added `labs/obdlab/tests/unit/test_ve_engine.py` and `labs/obdlab/tests/pid_logset/logset.json` (case `pid_case_18_maf_contamination` only) to `### Files to touch ###`. Removed `T-AUD-690.blocker.json` and proceeded.
- **(e) Teach-back:** T-AUD-690 fixes four VE engine defects in OBDLab (`iat or 25.0`, zero MAP/MAF returning `VALID`, out-of-bound VE raising Pydantic `ValidationError`, and `FAULT_MAF_CONTAMINATION` firing at `REGULATORY_HIGH_IDLE`) with unit tests and probe verification. The decisive checks are probes 1–4 reporting the fixed states and the full `labs/obdlab` and `apps/wired` pytest suites passing with only `### Files to touch ###` modified.

## Assumptions worked past
- Placed the R3 out-of-bound VE check (`[0.0, 200.0]`) inside `VEEngine.compute_ve()` rather than `SensorSignalTranslator.translate()` so both direct `VEEngine` callers and `translate()` receive `(0.0, maf_status, map_status, VEValidity.UNKNOWN)` plus `logger.warning`; `sensor_signal_translator.py` needed no edit.
- Per lane override in `T-AUD-690.go.txt`, ran probes and pytest suites with `PYTHONPATH=C:/4DApp/.agy/T-AUD-690/labs/obdlab` (without `-I`) so the worktree's `obdlab` package is imported instead of `.venv`'s editable install at `C:/4DApp/repo`.

## Baseline (First action & Probes 1–4 on `4bad18b7`)
- `git status --porcelain`: clean (before Cowork's task-spec update on redispatch)
- `git branch --show-current`: `agy/T-AUD-690`
- `git rev-parse --short HEAD`: `4bad18b7`
- `iat or 25.0` count in `labs/obdlab/obdlab/core/ve_engine.py`: `5` (lines 114, 140, 148, 175, 182)
- `labs/obdlab/obdlab/schemas/payload.py:81`: `ve_pct: float = Field(ge=0.0, le=200.0)  # wiki: §6.4 — max 200 to accommodate thermal shock steam overshoot`
- Preconditions: `checked` (all 7 files present)
- Baseline pytest:
  - `labs/obdlab`: `568 passed in 1.26s`
  - `apps/wired`: `212 passed in 8.12s`

```text
=== STEP 1: F-C3-5 ===
F-C3-5: report probe FAILED (defect reproduces):
collapse side: IAT 0.00 -> ve=53.52 VALID | IAT 0.01 -> ve=49.03 FAULT_VE_IDLE_COLLAPSE | IAT 25 -> ve=53.52 VALID; emitted IAT=0.0
skew side: IAT 0.00 -> ve=96.00 FAULT_VE_SENSOR_SKEW | IAT 0.01 -> ve=87.96 FAULT_VE_SENSOR_SKEW | IAT 25 -> ve=96.00 FAULT_VE_SENSOR_SKEW; emitted IAT=0.0
=== STEP 2: F-C3-19 ===
F-C3-19: report probe FAILED (defect reproduces):
rpm 800, {'manifold_vacuum_kpa': 0.0} -> ve_pct=0.0 ve_validity=VALID
rpm 800, {'mass_airflow_gps': 0.0} -> ve_pct=0.0 ve_validity=VALID
=== STEP 3: F-C3-14 ===
F-C3-14: report probe FAILED (defect reproduces):
{'mass_airflow_gps': 20.0} -> pydantic_core._pydantic_core.ValidationError: ['ve_pct', '  Input should be less than or equal to 200 [type=less_than_equal, input_value=372.85700971448296, input_type=float]']
{'manifold_vacuum_kpa': 5.0} -> pydantic_core._pydantic_core.ValidationError: ['ve_pct', '  Input should be less than or equal to 200 [type=less_than_equal, input_value=391.499860200207, input_type=float]']
{'mass_airflow_gps': 655.35} -> pydantic_core._pydantic_core.ValidationError: ['ve_pct', '  Input should be less than or equal to 200 [type=less_than_equal, input_value=12217.59206581932, input_type=float]']
{'coolant_temp_c': nan} -> documented PIDValidationError: coolant_temp_c: expected a finite value, got nan
=== STEP 4: F-D1-3 ===
wiki §10.3 MAF-contamination rows: ['`STRESS_IDLE`']; §6.4: 'FAULT_MAF_CONTAMINATION  = "FAULT_MAF_CONTAMINATION"  # VE < 65% at STRESS_IDLE + positive TFT'
code at REGULATORY_HIGH_IDLE, VE 60, TFT 20 -> FAULT_MAF_CONTAMINATION
REPRODUCES: fault fires outside the wiki's STRESS_IDLE row
```

## Red Gate — NEW tests on base `4bad18b7` (R5)
Command: `PYTHONPATH=C:/4DApp/.agy/T-AUD-690/labs/obdlab PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q --tb=short tests/unit/test_t_aud_690_ve_inputs.py` (from `labs/obdlab`)
Result: `4 failed in 0.28s`
- `test_r1_iat_zero_uses_zero_c_not_25c`: `E   AssertionError: assert 4.485956884017952 < 0.1` (`53.5209` vs `49.0350`)
- `test_r2_zero_map_or_maf_at_running_rpm_is_unknown`: `E   AssertionError: assert <VEValidity.VALID: 'VALID'> == <VEValidity.UNKNOWN: 'UNKNOWN'>`
- `test_r3_out_of_bound_ve_returns_unknown_and_warns`: `E   pydantic_core._pydantic_core.ValidationError: 1 validation error for OBDLivePayload` (`ve_pct Input should be less than or equal to 200 [type=less_than_equal, input_value=256.69510873317216, input_type=float]`)
- `test_r4_maf_contamination_stress_idle_only`: `E   AssertionError: assert <VEValidity.FAULT_MAF_CONTAMINATION: 'FAULT_MAF_CONTAMINATION'> == <VEValidity.VALID: 'VALID'>`

## Time

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| precheck | 2026-12-13T21:30:35Z | 2026-12-13T21:32:46Z | 2.2 | ABSENT |
| redispatch_impl | 2026-12-13T21:46:06Z | 2026-12-13T21:48:26Z | 2.3 | ABSENT |

## VERIFICATION GATE
- Status: `CLEAN`
- Inner loop on touched `.py` files (`labs/obdlab/obdlab/core/ve_engine.py`, `labs/obdlab/tests/unit/test_t_aud_690_ve_inputs.py`, `labs/obdlab/tests/unit/test_ve_engine.py`):
  - `py_compile`: OK
  - `py -m ruff check`: `All checks passed!` (exit 0)
  - `py -m ruff check --select S labs/obdlab/obdlab/core/ve_engine.py`: `All checks passed!` (exit 0)
  - `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe labs/obdlab/obdlab/core/ve_engine.py labs/obdlab/tests/unit/test_t_aud_690_ve_inputs.py`: `0 errors, 0 warnings, 0 informations` (exit 0)
- Post-edit Verification steps 1–6 (with `PYTHONPATH=C:/4DApp/.agy/T-AUD-690/labs/obdlab`):
  - Step 1 (`F-C3-5.py`): `F-C3-5: report probe PASSED (defect not reproduced)` (exit 0)
  - Step 2 (`F-C3-19.py`): `F-C3-19: report probe PASSED (defect not reproduced)` (exit 0)
  - Step 3 (`F-C3-14.py`): `F-C3-14: report probe PASSED (defect not reproduced)` (exit 0)
  - Step 4 (`F-D1-3.py`): `code at REGULATORY_HIGH_IDLE, VE 60, TFT 20 -> VALID` / `NOT REPRODUCED` (exit 0)
  - Step 5 (`labs/obdlab` pytest): `572 passed in 1.27s` (base `568 passed` + 4 NEW tests; exit 0)
  - Step 6 (`apps/wired` pytest): `212 passed in 8.17s` (base `212 passed`; exit 0)
  - Step 7 (`git diff HEAD --stat` & `git status --porcelain`): only authorised `### Files to touch ###` paths modified/added (plus Cowork's pre-existing task-spec updates to `T-AUD-690_obdlab_ve_engine_inputs_690(2).md` and `authoring/T-AUD-690.author.md`, left untouched).

## CODE REVIEW
- Status: `CLEAN`
- **Scope (BLOCKING):** PASS — only `ve_engine.py`, `test_t_aud_690_ve_inputs.py`, `test_ve_engine.py` (`test_maf_contamination_regulatory_high_idle`), `logset.json` (`pid_case_18_maf_contamination` only), `T-AUD-690.md`, and `RESULT_T-AUD-690.md` were touched; `payload.py` bounds unchanged.
- **Contracts (BLOCKING):** PASS — no new schema fields added; `VEValidity.UNKNOWN` and `0.0` sentinel match P2.
- **Provenance (BLOCKING):** PASS — new constants `_VE_PCT_MIN = 0.0` and `_VE_PCT_MAX = 200.0` carry `# wiki: §6.4` citations; `FAULT_MAF_CONTAMINATION` docstring and guard cite `# wiki: §6.4 / §10.3`.
- **Boundaries (BLOCKING):** PASS — no cross-lab imports introduced.
- **Tests:** PASS — all 4 NEW tests failed on base for their intended reasons and pass after; `labs/obdlab` (`572 passed`) and `apps/wired` (`212 passed`) green.
- **Structural craft:** PASS — out-of-bound check centralized in `VEEngine.compute_ve()` across all 3 metering strategies.
