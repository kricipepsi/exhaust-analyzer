# T-AUD-194 Progress Note

## Readiness challenge
- (a) Starting state matches task: `agy/T-AUD-194` (worktree branch per lane rule), `git status --porcelain` clean, `compute_bucket` fallback returns `RpmStateBucket.STABILIZED_IDLE` (count 1), OBDLab baseline `564 passed, 2 skipped` (P1 before), all 7 precondition files present.
- (b) Test fails for intended reason: new R3 tests for `OFF_TEST_POINT` and `bucket_load_out_of_band` do not exist yet; current `compute_bucket` returns `STABILIZED_IDLE` on fallback for P4 RPMs (`1500`, `2400`) and has no RPM-only pass.
- (c) Independently derived decisive expected value compared with test: at RPM `1500` or `2400`, ECT `90.0`, load `25.0`, `view=None`, neither `COLD_OPEN_LOOP_INVALID` (ECT >= 75) nor any RPM test-point band (650-900, 2500-3000, or DNA `stress_idle_rpm_target`) matches, so `compute_bucket` must fall back to `RpmStateBucket.OFF_TEST_POINT` and log `bucket_fallback`; at `(800, 35.0)` and `(2700, 50.0)`, load is out of band (`35.0 >= 30.0`, `50.0 > 40.0`), so the RPM-only pass matches `STABILIZED_IDLE` and `REGULATORY_HIGH_IDLE` respectively and logs `bucket_load_out_of_band`.
- (d) No contradiction or missing decision prevents implementation: R1-R4 are fully specified and `EngineStateBucket.OFF_TEST_POINT` already exists in COMLab (T-AUD-197).
- (e) Teach-back: Classify warm OBD readings whose RPM matches no test-point band as `RpmStateBucket.OFF_TEST_POINT` while preserving the RPM test point via an RPM-only pass when only load is out of band. The decisive checks are OBDLab unit tests (P1 `568 passed, 2 skipped`), wired composition forwarding `OFF_TEST_POINT` to COMLab (P2 `195 passed`), COMLab/UI suites (P3), ruff (step 3), and mutants m1-m3 failing step 1.

Assumptions worked past: none (worktree branch `agy/T-AUD-194` is expected per `T-AUD-194.go.txt`).

## Mutants (criterion 4)
All three mutants ran against step 1 (`labs/obdlab` pytest) and were reverted:
- **m1** (drop `rpm_conds and` non-empty check): `9 failed, 559 passed, 2 skipped in 1.65s`
  - `tests/generative/test_boundary.py::test_boundary_channel_move_rate`
  - `tests/generative/test_combinatorial.py::test_combinatorial_channel_move_rate`
  - `tests/pid_logset/test_pid_logset_wiring_gate.py::test_pid_logset_case[pid_case_17_ve_idle_collapse]`
  - `tests/pid_logset/test_pid_logset_wiring_gate.py::test_coverage_matrix_and_aggregate_rate`
  - `tests/test_cases.py::test_csv_bounce_rate`
  - `tests/unit/test_state_bucketing.py::test_off_test_point_when_rpm_matches_no_band[1500]`
  - `tests/unit/test_state_bucketing.py::test_off_test_point_when_rpm_matches_no_band[2400]`
  - `tests/unit/test_state_bucketing.py::test_out_of_band_load_keeps_rpm_test_point[800-35.0-STABILIZED_IDLE]`
  - `tests/unit/test_state_bucketing.py::test_out_of_band_load_keeps_rpm_test_point[2700-50.0-REGULATORY_HIGH_IDLE]`
- **m2** (delete RPM-only pass): `3 failed, 565 passed, 2 skipped in 1.62s`
  - `tests/pid_logset/test_pid_logset_wiring_gate.py::test_pid_logset_case[pid_case_17_ve_idle_collapse]`
  - `tests/unit/test_state_bucketing.py::test_out_of_band_load_keeps_rpm_test_point[800-35.0-STABILIZED_IDLE]`
  - `tests/unit/test_state_bucketing.py::test_out_of_band_load_keeps_rpm_test_point[2700-50.0-REGULATORY_HIGH_IDLE]`
- **m3** (fallback back to `STABILIZED_IDLE`): `2 failed, 566 passed, 2 skipped in 1.61s`
  - `tests/unit/test_state_bucketing.py::test_off_test_point_when_rpm_matches_no_band[1500]`
  - `tests/unit/test_state_bucketing.py::test_off_test_point_when_rpm_matches_no_band[2400]`

## VERIFICATION GATE
- Step 1 (OBDLab): `568 passed, 2 skipped in 1.78s` (matches P1 after)
- Step 2 (wired, COMLab, UI):
  - wired: `195 passed in 10.74s` (matches P2 after)
  - comlab: `921 passed, 5 skipped in 12.17s` (matches P3)
  - ui: `80 passed in 8.11s` (matches P3)
  - `labs/comlab/registry/docs/case_library.html` restored via `git checkout --`
- Step 3 (ruff): `All checks passed!`
- `git status --porcelain`: only the files listed in `### Files to touch ###`

## CODE REVIEW
- Scope: Only the 7 declared target files plus this note and RESULT were touched; `obd_translation_rules.yaml`, `ve_engine.py`, and COMLab were untouched.
- Contracts: `RpmStateBucket.OFF_TEST_POINT` aligns with `EngineStateBucket.OFF_TEST_POINT` (verified by `test_off_test_point_reaches_comlab` and `test_wiki_drift_guard`).
- Provenance: `OBDLab_KG_Wiki.md` (§6.1, §8.1) and `OBD_VOCABULARY.md` (§3.3) updated per R4.
- Boundaries: No cross-lab imports added inside `labs/`.
- Verdict: CLEAN

## Time
| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-07T16:24:20Z | 2026-12-07T16:27:08Z | 2.8 | ABSENT |
