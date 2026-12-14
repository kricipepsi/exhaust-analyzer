# T-AUD-802 — Progress Note

## Baseline (First action)
- UTC start: `2026-12-14T13:39:06Z`
- Branch: `agy/T-AUD-802` (expected per lane rule; Cowork promotes into `audit-T-AUD-fixes-20261211`)
- `BASE`: `9fc1754c`
- `git status --porcelain`: empty
- Preconditions: `checked` (all 4 files present)
- Verification step 1 (base): `REPRO D11 raw_maf_calc_only=NF-001(no_fault) vs with_delta_pct=SF-001(sensor_fault)`
- Verification step 2 (base): `1146 passed, 5 skipped in 8.72s`; `git status --porcelain labs/comlab/registry/docs/` empty

## Readiness challenge
- (a) Starting state matches task: clean worktree on `agy/T-AUD-802` (lane-expected) at `9fc1754c`, all 4 precondition files present, D11 prints `REPRO D11 raw_maf_calc_only=NF-001(no_fault) vs with_delta_pct=SF-001(sensor_fault)`, and COMLab suite prints `1146 passed, 5 skipped in 8.72s` with clean `labs/comlab/registry/docs/` status.
- (b) Test fails for intended reason: in `labs/comlab/registry/integration_shim.py` `_sensor_dynamics_state`, `maf_delta_idle` and `maf_delta_2500` read only `maf_actual_calc_delta_pct_idle`/`maf_actual_calc_delta_pct_2500`, while raw `maf_gps_*` and `calc_airflow_gps_*` only contribute to `has_c6_data`; with percentages absent, both deltas remain `None` so `_sensor_dynamics_state` returns `SENSOR_HEALTH_UNPROVEN_ABSTAIN` instead of `MAF_UNDERREAD`, causing D11 to produce `NF-001(no_fault)`.
- (c) Independently derived decisive expected value compared with test: raw idle `2.0 / 4.0` yields `(2.0 - 4.0) / 4.0 * 100.0 = -50.0 <= -15.0` and raw 2500 `6.0 / 12.0` yields `(6.0 - 12.0) / 12.0 * 100.0 = -50.0 <= -15.0`, giving `SensorDynamicsState.MAF_UNDERREAD` (and `D11.py` prints `NOREPRO D11`); equal raw/calc (`4.0/4.0`, `12.0/12.0`) yields `0.0` (`SENSOR_HEALTH_UNPROVEN_ABSTAIN`); `calc_airflow_gps_idle = 0.0` fails `> 0` so idle delta stays `None` (no `ZeroDivisionError`, `SENSOR_HEALTH_UNPROVEN_ABSTAIN`); given `0.0` percentage wins over raw `-50.0` (`SENSOR_HEALTH_UNPROVEN_ABSTAIN`).
- (d) No contradiction or missing decision prevents implementation: R1-R3 pin the exact file, function, formula, guards, and four test cases, and all four target paths are authorised in `### Files to touch ###`.
- (e) Teach-back: Derive `maf_delta_idle` and `maf_delta_2500` inside `_sensor_dynamics_state` in `labs/comlab/registry/integration_shim.py` from `(maf_gps_<speed> - calc_airflow_gps_<speed>) / calc_airflow_gps_<speed> * 100.0` whenever the given percentage is `None` and both raw and positive calculated airflows are present, keeping the `-15.0` threshold and `O2_LAZY_OR_BIASED` branch unchanged, and add four new unit tests in `labs/comlab/registry/tests/test_integration_shim.py`. Decisive checks are `D11.py` printing `NOREPRO D11` and the COMLab pytest suite printing `1150 passed, 5 skipped` with clean `labs/comlab/registry/docs/` status.

## Assumptions worked past
- Lane rules in `T-AUD-802.go.txt` override the task header's branch (`agy/T-AUD-802` instead of `audit-T-AUD-fixes-20261211`) and forbid `git commit`/`checkout`/`switch`/`push`; Cowork commits on promotion.

## Signatures & boundary cases
- `_sensor_dynamics_state(obs: _Observation) -> SensorDynamicsState | None` — unchanged signature and return type; raises no new exceptions (guarded against `ZeroDivisionError` via `calc_airflow_gps_<speed> > 0`).
- Boundary cases:
  - Both speeds absent (`None`) -> returns `None` when no C6 columns are present.
  - Raw idle/2500 present, percentages absent, `calc > 0`, derived delta `<= -15.0` -> `SensorDynamicsState.MAF_UNDERREAD`.
  - Raw equal to calc (`0.0 %`) -> `SensorDynamicsState.SENSOR_HEALTH_UNPROVEN_ABSTAIN`.
  - `calc_airflow_gps_idle == 0.0` -> no division, idle delta stays `None` -> `SensorDynamicsState.SENSOR_HEALTH_UNPROVEN_ABSTAIN` (not `MAF_UNDERREAD`, no `ZeroDivisionError`).
  - Given percentage `0.0` with raw values deriving `-50.0 %` -> given percentage wins -> `SensorDynamicsState.SENSOR_HEALTH_UNPROVEN_ABSTAIN`.
  - `mode06_o2_response_margin_pct <= 10.0` -> `SensorDynamicsState.O2_LAZY_OR_BIASED` (unchanged priority).
- Approach chosen: inline derivation for `idle` and `2500` inside `_sensor_dynamics_state` per R1, plus four new unit test functions in `test_integration_shim.py` per R3. Rejected: deriving delta in `_build_observation` or `ui_payload.py` (out of scope per `### Files to touch ###` and R1).

## VERIFICATION GATE
- Verdict: `CLEAN`
- Step 1 (`audit/logic_20261213/probes/T-AUD-672/D11.py`):
  - Before: `REPRO D11 raw_maf_calc_only=NF-001(no_fault) vs with_delta_pct=SF-001(sensor_fault)`
  - After: `NOREPRO D11`
- Step 2 (`labs/comlab` pytest + `git status --porcelain labs/comlab/registry/docs/`):
  - Before: `1146 passed, 5 skipped in 8.72s`, docs status clean
  - After: `1150 passed, 5 skipped in 9.38s`, docs status clean
- Step 3 (`git status --porcelain`): only the four paths in `### Files to touch ###` (uncommitted per lane rule; Cowork commits on promotion).
- Static checks:
  - `py_compile`: 0 errors on both edited `.py` files.
  - `ruff check`: `All checks passed!` on both edited `.py` files.
  - `ruff check --select S`: `All checks passed!` on `labs/comlab/registry/integration_shim.py`.
  - `pyright`: 0 errors on changed lines and `test_integration_shim.py` (1 pre-existing error on untouched `integration_shim.py:1146`, previously line 1128).
- Red gate: `test_sensor_dynamics_derives_maf_underread_from_raw_airflow` failed on base (`AssertionError: assert <SensorDynamicsState.SENSOR_HEALTH_UNPROVEN_ABSTAIN: 'SENSOR_HEALTH_UNPROVEN_ABSTAIN'> is <SensorDynamicsState.MAF_UNDERREAD: 'MAF_UNDERREAD'>`) before R1 was applied, and passed after R1.

## CODE REVIEW
- Scope (BLOCKING): PASS — `git diff 9fc1754c --stat` touches only `labs/comlab/registry/integration_shim.py` (+22/-4) and `labs/comlab/registry/tests/test_integration_shim.py` (+61/-0). Only `_sensor_dynamics_state` was modified in `integration_shim.py`; out-of-scope items (`-15.0` threshold, claim registers, probes) untouched.
- Contracts (BLOCKING): PASS — `_sensor_dynamics_state` derives `maf_delta_idle` and `maf_delta_2500` from `(maf_gps_<speed> - calc_airflow_gps_<speed>) / calc_airflow_gps_<speed> * 100.0` only when `maf_actual_calc_delta_pct_<speed>` is `None`, both raw and calculated airflows are present, and `calc_airflow_gps_<speed> > 0`; given percentages win; `-15.0` and `O2_LAZY_OR_BIASED` unchanged.
- Provenance (BLOCKING): PASS — no new domain threshold introduced (`100.0` is the percentage conversion factor specified verbatim in R1); `-15.0` and `10.0` untouched.
- Boundaries (BLOCKING): PASS — no cross-lab imports added; `test_no_unauthorised_imports` passes in the COMLab suite.
- Tests: PASS — four new unit test functions in `test_integration_shim.py` covering R3(a)-(d) with no network; mutant (removing R1) confirmed to fail R3(a).
- Structural craft: PASS — minimal, clear diff matching neighboring style in `_sensor_dynamics_state` and `test_integration_shim.py`.

## Time
| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | `2026-12-14T13:39:06Z` | `2026-12-14T13:41:38Z` | `2.5` | `ABSENT` |
