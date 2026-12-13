# Progress Note — T-AUD-691 (obdlab idle bucket load)

## Baseline (First action)

- `START_UTC`: `2026-12-13T21:35:04Z`
- Branch: `agy/T-AUD-691` (worktree lane expected)
- `BASE`: `4bad18b7`
- `git status --porcelain`: clean (empty)
- `Select-String '# RPM-only pass' labs/obdlab/obdlab/core/state_bucketing.py`:
  - `76:    # RPM-only pass — keep RPM test point when load is out of band`
  - (Docstring line 48 has `5. RPM-only pass — keep RPM test point when load is out of band` without `#`.)
- Preconditions: `labs/obdlab/obdlab/core/state_bucketing.py` and `audit/recheck_20261213/probes_C3/F-C3-6.py` present (`checked`).
- Baseline Verification step 1 (`audit/recheck_20261213/probes_C3/F-C3-6.py`):
  ```text
  F-C3-6: report probe FAILED (defect reproduces):
  rpm=0 load=0.0% -> bucket=OFF_TEST_POINT ve=0.0 ve_validity=UNKNOWN
  rpm=1500 load=20.0% -> bucket=OFF_TEST_POINT ve=52.2 ve_validity=VALID
  rpm=3000 load=70.0% -> bucket=REGULATORY_HIGH_IDLE ve=90.9 ve_validity=VALID
  rpm=6000 load=90.0% -> bucket=OFF_TEST_POINT ve=106.5 ve_validity=VALID
  rpm=800 load=80.0% -> bucket=STABILIZED_IDLE ve=43.5 ve_validity=FAULT_VE_IDLE_COLLAPSE
  ```
- Baseline Verification step 2 (`labs/obdlab` pytest): `568 passed in 1.30s`
- Baseline Verification step 3 (`apps/wired` pytest): `212 passed in 7.95s`

## Readiness challenge

- (a) Starting state matches task: worktree branch `agy/T-AUD-691` at `4bad18b7`, clean working tree, `state_bucketing.py` has P0 at line 76 (and docstring item 5 at line 48), baseline probe `F-C3-6.py` reproduces the defect (`rpm=800 load=80.0% -> bucket=STABILIZED_IDLE ve=43.5 ve_validity=FAULT_VE_IDLE_COLLAPSE`), and baseline suites match (`568 passed` in `labs/obdlab`, `212 passed` in `apps/wired`).
- (b) Test fails for intended reason: `F-C3-6.py` fails on base because `compute_bucket` returns `STABILIZED_IDLE` at `rpm=800, load=80.0%` via the RPM-only fallback pass (which ignores present out-of-band load), causing `FAULT_VE_IDLE_COLLAPSE`. (The new unit test `test_t_aud_691_idle_load.py` will be run against base before editing production code and its failing assertion line recorded below.)
- (c) Independently derived decisive expected value compared with test: per `obd_translation_rules.yaml` and `OBDLab_KG_Wiki.md §8.1/§8.2`, `STABILIZED_IDLE` requires `engine_rpm` in `[650, 900]` AND `calculated_engine_load_pct < 30.0`, `REGULATORY_HIGH_IDLE` requires load in `[15.0, 40.0]`, and `STRESS_IDLE` requires load in `[10.0, 60.0]`. At `rpm=800, load=80.0%`, load is present and `>= 30.0`, so no rule's load band matches and `compute_bucket` must return `RpmStateBucket.OFF_TEST_POINT` (with `bucket_load_out_of_band` logged); with `calculated_engine_load_pct` absent (`None` or omitted), the RPM-only pass must still return `RpmStateBucket.STABILIZED_IDLE`.
- (d) No contradiction or missing decision prevents implementation: R1–R3 are unambiguous; the existing test `labs/obdlab/tests/unit/test_state_bucketing.py::test_out_of_band_load_keeps_rpm_test_point` pins the old behaviour and is explicitly authorised for in-place update by R3 and lane rules.
- (e) Teach-back: `compute_bucket` in `labs/obdlab/obdlab/core/state_bucketing.py` will return `RpmStateBucket.OFF_TEST_POINT` (while keeping the `bucket_load_out_of_band` log line) whenever `calculated_engine_load_pct` is present and outside the matched rule's load band, while preserving the RPM-only match only when load is absent. The decisive check is that `F-C3-6.py` reports `OFF_TEST_POINT` (and no `FAULT_VE_IDLE_COLLAPSE`) for `rpm=800, load=80.0%`, new tests in `test_t_aud_691_idle_load.py` fail on base and pass after, and both `labs/obdlab` and `apps/wired` test suites pass.

## Assumptions worked past

1. `First action` expected `grep -n '# RPM-only pass'` to match twice (docstring and code), whereas the `#` comment prefix is only on code line 76 (`# RPM-only pass — keep RPM test point when load is out of band`) and docstring line 48 has `5. RPM-only pass — keep RPM test point when load is out of band`. Both docstring and code lines are present and updated per R1/R2.
2. Criterion 2 and Verification Step 1 refer to "the P2 case" / "the P2 rpm with no load", whereas `### Pinned values ###` defines P1 as `800 rpm at 80 % load` and P2 as the `STABILIZED_IDLE` docstring rule (`default 650–900, load < 30%`). Tested `800 rpm` at `80.0%` load (`OFF_TEST_POINT`) and `800 rpm` with no load (`STABILIZED_IDLE`), which satisfies both P1 and P2.
3. `labs/obdlab/tests/unit/test_state_bucketing.py::test_out_of_band_load_keeps_rpm_test_point` pins the old behaviour (`(800, 35.0) -> STABILIZED_IDLE`, `(2700, 50.0) -> REGULATORY_HIGH_IDLE`); updated in place per R3 and lane rule 18 to expect `RpmStateBucket.OFF_TEST_POINT` while keeping the `bucket_load_out_of_band` log assertion.

## Design notes (before first edit)

- Target function: `compute_bucket(sanitized_pids: dict[str, Any], dna_view: ObdLabDnaView | None = None) -> RpmStateBucket` (no signature change, no new exceptions).
- Boundary cases:
  - `calculated_engine_load_pct` present and out-of-band (e.g., `80.0%` at `800 rpm`, `35.0%` at `800 rpm`, `50.0%` at `2700 rpm`, `0.0%` at `2700 rpm`, `75.0%` at `3700 rpm` with `stress_idle_rpm_target=3750`): returns `RpmStateBucket.OFF_TEST_POINT` and logs `bucket_load_out_of_band`.
  - `calculated_engine_load_pct` absent (key omitted or value `None`): RPM-only pass keeps `RpmStateBucket(rule["bucket_id"])` and logs `bucket_load_out_of_band`.
  - `calculated_engine_load_pct == 0.0`: treated as present (`is not None`), NOT absent.
  - `coolant_temp_c < 75.0`: priority 1 `COLD_OPEN_LOOP_INVALID` still wins before RPM-only pass.
- Approach chosen: in `compute_bucket`'s RPM-only pass, check `sanitized_pids.get("calculated_engine_load_pct") is not None`; when present, log `bucket_load_out_of_band` and return `RpmStateBucket.OFF_TEST_POINT`; when absent, keep existing `logger.info("bucket_load_out_of_band: %s", rule["bucket_id"])` and `return RpmStateBucket(rule["bucket_id"])`.
- Approach rejected: skipping the RPM-only loop entirely when load is present (would drop the `bucket_load_out_of_band` log line required by R1 and `test_state_bucketing.py`).

## Red gate (new tests on base before production edit)

Command: `Push-Location labs/obdlab; $env:PYTHONDONTWRITEBYTECODE=1; C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q tests/unit/test_t_aud_691_idle_load.py --tb=short; Pop-Location`
Result: `4 failed, 2 passed in 0.30s`
Failing assertion lines on base:
- `tests\unit\test_t_aud_691_idle_load.py:31`: `AssertionError: assert <RpmStateBucket.STABILIZED_IDLE: 'STABILIZED_IDLE'> == <RpmStateBucket.OFF_TEST_POINT: 'OFF_TEST_POINT'>`
- `tests\unit\test_t_aud_691_idle_load.py:76` (3 cases: 2700/70.0, 2700/0.0, 3700/80.0): `AssertionError: assert <RpmStateBucket.REGULATORY_HIGH_IDLE / STRESS_IDLE> == <RpmStateBucket.OFF_TEST_POINT>`

## Fixture updated in place

- `labs/obdlab/tests/pid_logset/logset.json` (`pid_case_17_ve_idle_collapse`): `raw_pids.calculated_engine_load_pct` updated from `35.0` to `25.0` (in-band for `STABILIZED_IDLE` load < 30%) so the VE idle collapse fixture no longer depends on the old RPM-only out-of-band fallback; all assertions in `expected_obd_signature` kept intact.

## VERIFICATION GATE

- Verdict: **CLEAN**
- `py_compile`: passed on `labs/obdlab/obdlab/core/state_bucketing.py`, `labs/obdlab/tests/unit/test_t_aud_691_idle_load.py`, `labs/obdlab/tests/unit/test_state_bucketing.py`.
- `py -m ruff check`: `All checks passed!` on all three Python files.
- `py -m ruff check --select S`: 0 findings on `labs/obdlab/obdlab/core/state_bucketing.py` (only `S101` `assert` in test files).
- `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`: `0 errors, 0 warnings, 0 informations` on all three Python files.
- Step 1 (`audit/recheck_20261213/probes_C3/F-C3-6.py` with `PYTHONPATH=labs/obdlab`, without `-I` so the worktree copy is imported instead of the editable `.venv` pointing at `C:/4DApp/repo`): `F-C3-6: report probe PASSED (defect not reproduced)`; `rpm=800 load=80.0% -> bucket=OFF_TEST_POINT ve=43.5 ve_validity=VALID` (no `FAULT_VE_IDLE_COLLAPSE`).
- Step 2 (`labs/obdlab` pytest): `574 passed` (base `568 passed` + 6 new tests in `test_t_aud_691_idle_load.py`, 0 failed, 0 errors).
- Step 3 (`apps/wired` pytest with `PYTHONPATH=labs/obdlab`): `212 passed` (0 failed, 0 errors; no wired test moved).
- Step 4 (`git diff HEAD --stat` and `git status --porcelain`): only task write scope (`state_bucketing.py`, `test_t_aud_691_idle_load.py`, `T-AUD-691.md`, `RESULT_T-AUD-691.md`) plus the two authorised in-lab test/fixture updates (`test_state_bucketing.py`, `logset.json`).

## CODE REVIEW

- **Axis 1 — Scope (BLOCKING): PASS.** Every changed line in `state_bucketing.py` traces directly to R1 (present out-of-band load returns `OFF_TEST_POINT`, keeping `bucket_load_out_of_band` log) and R2 (docstring item 5). `test_t_aud_691_idle_load.py` satisfies R3/Criterion 2. `test_state_bucketing.py` and `logset.json` are authorised in-lab test/fixture updates pinning the old behaviour (R3 and lane rule 18).
- **Axis 2 — Contracts (BLOCKING): PASS.** No new payload fields or schema changes; `compute_bucket` signature and return type (`RpmStateBucket`) unchanged.
- **Axis 3 — Provenance (BLOCKING): PASS.** No new numeric literals added to production code; existing rule thresholds remain in `obd_translation_rules.yaml` (unchanged).
- **Axis 4 — Boundaries (BLOCKING): PASS.** No cross-lab imports introduced.
- **Axis 5 — Tests: PASS.** Pure unit tests, no network, no live app dependency; red gate verified on base before production edit.
- **Axis 6 — Structural craft (WARNING): PASS.** Minimal diff (+5/-2 in `state_bucketing.py`), handles falsy `0.0` load via explicit `is not None` check.

## Time

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-13T21:35:04Z | 2026-12-13T21:38:10Z | 3.1 | ABSENT |
