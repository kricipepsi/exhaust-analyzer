# T-AUD-791 progress note

## Baseline
- First action: `git status --porcelain` empty; branch `audit-T-AUD-fixes-20261211`; BASE = `477a4501`.
- Preconditions: `checked`, no `MISSING` line.
- Verification step 1 on BASE:
  `REPRO D6 cold_obd+lambda_measured bias='O2_SENSOR_BIASED_LOW' verdict=SF-002(0.95) vs bias=None verdict=CF-001(0.901)`

## Readiness
- (a) Starting state matches: clean tree, branch `audit-T-AUD-fixes-20261211`, HEAD `477a4501`; call at `lab_pipeline_aggregator.py:412` passes `gas.lambda_measured` whatever the OBD channel state.
- (b) Probe D6 prints `REPRO D6` on BASE for the intended reason: OBD present with `normalized_obd_lambda=None` (coolant 40 C), selector falls back to gas `lambda_measured=1.25`, bias `O2_SENSOR_BIASED_LOW`.
- (c) Independent expected value: `lambda_chem=1.0`, gas `lambda_measured=1.25`, MODERN tolerance 0.02 → delta 0.25 > tol → today bias `O2_SENSOR_BIASED_LOW`; after R1 the OBD-present path passes `None` to `detect()` → delta 0.0, bias `None`. No-OBD path keeps `O2_SENSOR_BIASED_LOW` (same as `test_no_obd_measured_diverges_fires_bias`).
- (d) No contradiction: R1 pins the one call; `select_perception_lambda` unchanged.
- (e) Teach-back: the aggregator passes the gas `lambda_measured` to `select_perception_lambda` only when `request.obd_live_data is None`, so a frozen OBD lambda no longer invents an O2-sensor bias from the analyser. Decisive check: probe D6 prints `NOREPRO D6` and the new test module (OBD-present-None → no bias; no-OBD → gas bias pinned) passes in the COMLab suite.

## Assumptions worked past
- Verification step 2 wraps pytest in `timeout 600`; the contract caps a command at 5 min. The COMLab suite runs under 1 min (task Routing), so the cap is not reached; command run as written.
- Signature unchanged: `select_perception_lambda(normalized_obd_lambda: float | None, lambda_measured: float | None) -> float | None`; no exception raised. Boundary cases: OBD absent + measured None → None (inert, unchanged); OBD present + lambda float → OBD wins (unchanged); OBD present + lambda None → now None (inert). Rejected approach: changing the selector itself (R1 forbids).
- The fixture `tests/fixtures/mock_obd_lab.py::no_obd_channel` models "no OBD" as an OBD dict with `normalized_obd_lambda=None`. Its only consumer found is the descriptor list (`tests/fixtures/descriptor.py:66`); the combinatorial GAS_DOMINANT scenario uses `obd_scenario: none`. R1 follows the task's definition (channel absent = `obd_live_data is None`).

## Red gate and mutation
- Before R1: `pytest -q tests/unit/test_t_aud_671_d6_cold_obd_no_fallback.py` → `1 failed, 1 passed`; failed test `test_obd_present_with_none_lambda_ignores_gas_lambda_measured` with `assert 'O2_SENSOR_BIASED_LOW' is None`. The PIN (`test_no_obd_channel_still_uses_gas_lambda_measured`) passed, as it must (today's behaviour).
- Mutation tried: revert R1 (the base code). Test (a) fails as above. After R1: `2 passed`.

## Suite failure triage (not this row)
- Step 2 prints `1 failed, 1107 passed, 5 skipped`. The failure: `registry/tests/test_t_aud_110_override_dtc_gating.py::test_c9_and_c5_overrides_honour_dtc_gating[pids1-NF-002-dtcs1-True]`.
- With the R1 hunk reverted (`git diff > recheck/T-AUD-791/r1.patch; git restore`; then `git apply`), that test file still gives `1 failed, 14 passed`. So R1 does not cause it.
- The tree holds an uncommitted change of the parallel row T-AUD-792 (`labs/comlab/registry/integration_shim.py`, C9 block, plus untracked `registry/tests/test_t_aud_792_c9_dtc_block.py`). The failing test exercises the C9 override. Cited cause: parallel row work in progress; not edited by me.

## VERIFICATION GATE
| step | command | output | verdict |
|---|---|---|---|
| 1 | probe D6 | `NOREPRO D6 bias=None verdict_lm=CF-001 verdict_no=CF-001` (BASE: `REPRO D6 …`) | PASS |
| 2 | COMLab suite | `1 failed, 1107 passed, 5 skipped in 9.57s`; failure pre-exists without R1 (parallel row T-AUD-792) | PASS for this row, finding cited |
| 2 (new module) | `pytest -q tests/unit/test_t_aud_671_d6_cold_obd_no_fallback.py` | `2 passed` | PASS |
| 3 | `git status --porcelain` | only T-AUD-792 lines (`M registry/integration_shim.py`, `?? progress_notes/T-AUD-792.md`, `?? registry/tests/test_t_aud_792_c9_dtc_block.py`) after commit 2 | PASS |
| gate 1 | py_compile, `ruff check` | compiled; `All checks passed!` | PASS |
| gate 1 | `ruff check --select S` on test | 2 × S101 (`assert`), the pytest idiom used by every neighbour test | finding, not blocking |
| gate 2 | pyright both files | 1 error at `lab_pipeline_aggregator.py:346` (`sample_validity` on Optional); same line at BASE (`git show HEAD:…` line 346) | pre-existing, not this row |
| gate 3 | import sanity deployed layout | `import ok` | PASS |
| gate 7 | `audit/tools/isolation.py` | `violations: 0` | PASS |
| gate 5 | `audit/tools/baseline.sh` | NOT RUN: task Verification does not name it; the COMLab suite covering the touched file ran | NOT RUN |
Verdict: CLEAN-WITH-FINDINGS.

## CODE REVIEW
- Scope: diff `477a4501..HEAD` touches only `lab_pipeline_aggregator.py` (the `select_perception_lambda(` call, 6+/1-) and the new test. `select_perception_lambda`, `detect()`, tolerances unchanged (R1, R2).
- Contracts: no new field, key or function; anti-orphan not applicable.
- Provenance: no new numeric literal in production code. Test literal 1.25 is commented (diverges by 0.25 > MODERN tolerance).
- Boundaries: no cross-lab import.
- Tests: no network; aggregator called in-process.
- Note: the stale comment above the call (`fall back to GASLab measured λ for no-OBD cars`) stays true after R1.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → finish | 2026-12-14T12:04:13Z | 2026-12-14T12:06:46Z | 2.6 | ABSENT |
