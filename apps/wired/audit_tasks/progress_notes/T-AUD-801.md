# T-AUD-801 — Progress Note

## Baseline (First action)
- UTC start: `2026-12-14T13:18:51Z`
- Branch: `agy/T-AUD-801` (expected per lane rule; Cowork promotes into `audit-T-AUD-fixes-20261211`)
- `BASE`: `95fb180a`
- `git status --porcelain`: empty
- Preconditions: `checked` (all 5 files present)
- Verification step 1 (base): `REPRO D10 ect_c=None maf=None verdict=SF-001(sensor_fault) vs ect_c=120.0 maf=10.0 / overheating`
- Verification step 2 (base): `1145 passed, 5 skipped in 12.28s`; `git status --porcelain labs/comlab/registry/docs/` empty
- Verification step 3 (base): `15 passed in 0.41s`

## Readiness challenge
- (a) Starting state matches task: clean worktree on `agy/T-AUD-801` (lane-expected) at `95fb180a`, all 5 precondition files present, D10 prints `REPRO D10 ect_c=None maf=None verdict=SF-001(sensor_fault) vs ect_c=120.0 maf=10.0 / overheating`, COMLab suite prints `1145 passed, 5 skipped`, and T-AUD-393/394 tests print `15 passed`.
- (b) Test fails for intended reason: in `labs/comlab/registry/integration_shim.py` `_PID_DISPATCH`, `"ect_c"` (`(("ff", "coolant_temp_c"),)`) and `"maf"` (`(("ff", "maf_gps"),)`) read freeze-frame only, so `obd_live_data` values `coolant_temp_c=120.0` and `mass_airflow_gps=10.0` resolve to `None` and D10 reproduces.
- (c) Independently derived decisive expected value compared with test: with live-first fallback `(("obd", "coolant_temp_c"), ("ff", "coolant_temp_c"))` and `(("obd", "mass_airflow_gps"), ("ff", "maf_gps"))`, `_build_observation({"obd_live_data": {"coolant_temp_c": 120.0, "mass_airflow_gps": 10.0}})` yields `obd_pids["ect_c"] == 120.0` and `obd_pids["maf"] == 10.0`, live `120.0` overrides freeze-frame `90.0`, `D10.py` prints `NOREPRO D10`, and `_resolve_derived` reading `"ff"` directly keeps `maf_per_litre` unchanged (`15 passed`).
- (d) No contradiction or missing decision prevents implementation: R1-R4 pin exact files, symbols, tuples, and test assertions, and all four target paths are listed in `### Files to touch ###`.
- (e) Teach-back: Move `_PID_DISPATCH` entries `"ect_c"` and `"maf"` to live-first with freeze-frame fallback while keeping `_resolve_derived`'s `maf_per_litre` inputs explicitly on `"ff"`, and add one unit test verifying live-first resolution and override. Decisive checks are `D10.py` printing `NOREPRO D10`, the COMLab suite printing `1146 passed, 5 skipped`, and `test_t_aud_393`/`test_t_aud_394` remaining `15 passed`.

## Assumptions worked past
- Lane rules in `T-AUD-801.go.txt` override the task header's branch (`agy/T-AUD-801` instead of `audit-T-AUD-fixes-20261211`) and forbid `git commit`/`checkout`/`switch`/`push`; Cowork commits on promotion.

## Signatures & boundary cases
- `_PID_DISPATCH: dict[str, tuple[tuple[str, str], ...]]` — `"ect_c"` -> `(("obd", "coolant_temp_c"), ("ff", "coolant_temp_c"))`, `"maf"` -> `(("obd", "mass_airflow_gps"), ("ff", "maf_gps"))`.
- `_resolve_derived(payload: dict[str, Any], field: str) -> float | None` — calls `_resolve_single_source(payload, "ff", "maf_gps")`, `_resolve_single_source(payload, "ff", "engine_rpm")`, `_resolve_single_source(payload, "ff", "coolant_temp_c")`. Raises no new exceptions.
- Boundary cases: live present + FF absent (returns live); live present + FF present (live wins); live absent + FF present (returns FF); both absent (returns `None`); `maf_per_litre` ignores live OBD MAF/ECT/RPM.
- Approach chosen: exact R1/R2 edits + one test function in `test_integration_shim.py`. Rejected: reading `maf_per_litre` through `_resolve_pid_from_payload` (would alter T-AUD-393/394 ratio semantics, forbidden by R2).

## VERIFICATION GATE
- Verdict: `CLEAN`
- Step 1 (`audit/logic_20261213/probes/T-AUD-672/D10.py`):
  - Before: `REPRO D10 ect_c=None maf=None verdict=SF-001(sensor_fault) vs ect_c=120.0 maf=10.0 / overheating`
  - After: `NOREPRO D10`
- Step 2 (`labs/comlab` pytest + `git status --porcelain labs/comlab/registry/docs/`):
  - Before: `1145 passed, 5 skipped in 12.28s`, docs status clean
  - After: `1146 passed, 5 skipped in 10.52s`, docs status clean
- Step 3 (`test_t_aud_393_maf_per_litre.py` + `test_t_aud_394_maf_warm_idle.py`):
  - Before: `15 passed in 0.41s`
  - After: `15 passed in 0.43s`
- Step 4 (`git status --porcelain`): only the four paths in `### Files to touch ###` (uncommitted per lane rule; Cowork commits on promotion).
- Static checks:
  - `py_compile`: 0 errors on both edited `.py` files.
  - `ruff check`: `All checks passed!` on both edited `.py` files.
  - `ruff check --select S`: 0 errors on `integration_shim.py`; S101 (`assert`) only in `test_integration_shim.py`.
  - `pyright`: 0 errors on changed lines and `test_integration_shim.py` (1 pre-existing error on untouched `integration_shim.py:1128`).
- Red gate: `test_live_ect_c_and_maf_resolve_from_obd_live_data` failed on base (`AssertionError: assert None == 120.0`) before R1 was applied, and passed after R1.

## CODE REVIEW
- Scope (BLOCKING): PASS — `git diff 95fb180a --stat` touches only `labs/comlab/registry/integration_shim.py` (+6/-5) and `labs/comlab/registry/tests/test_integration_shim.py` (+30/-0). Out-of-scope items (`o2_voltage`, `map_kpa`, `rpm`, C6 MAF delta, probes, claim registers) untouched.
- Contracts (BLOCKING): PASS — `_PID_DISPATCH["ect_c"]` and `_PID_DISPATCH["maf"]` use exact live-first tuples with freeze-frame fallback; `_resolve_derived` reads freeze-frame fields directly via `_resolve_single_source(payload, "ff", ...)`.
- Provenance (BLOCKING): PASS — no new magic numbers introduced; wiki comments preserved on `_PID_DISPATCH` entries.
- Boundaries (BLOCKING): PASS — no cross-lab imports added; `test_no_unauthorised_imports` passes in the COMLab suite.
- Tests: PASS — one new unit test function `test_live_ect_c_and_maf_resolve_from_obd_live_data` with no network; zero existing tests edited (R4 not needed).
- Structural craft: PASS — minimal, idiomatic diff matching neighboring entries and tests.

## Time
| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | `2026-12-14T13:18:51Z` | `2026-12-14T13:21:09Z` | `2.3` | `ABSENT` |
