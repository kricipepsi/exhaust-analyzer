# Result

## Status
completed

## Summary
Implemented R1–R4 for T-AUD-248 so the VPWR rail-out-of-band gate reaches v2 routing in `labs/comlab/registry/integration_shim.py`, suppressing `FaultFamily.SENSOR_FAULT` (`SF-*`) rules when `perception_result.qualifiers` carries `RAIL_OUT_OF_BAND` while leaving gate-off and in-band (13.5 V) routing unchanged. Verified red gate (`1 failed, 4 passed`), mutation check (`_vpwr_gate -> False` failing `test_vpwr_gate_on_low_rail_suppresses_sensor_fault_routing` with `fault_code='SF-002'`), and all `### Verification ###` gates after restore.

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| plan | 2026-12-08T01:28:48Z | 2026-12-08T01:30:02Z | 1.2 | ABSENT |
| implement | 2026-12-08T01:31:46Z | 2026-12-08T01:33:26Z | 1.7 | ABSENT |

## Files changed
- `labs/comlab/registry/integration_shim.py` (MODIFIED: added `_GATING_KEY_VPWR`, `_QUALIFIER_RAIL_OUT_OF_BAND`, `_vpwr_gate`, and the prune branch in `FaultAtlasShimRouter.route_case_with_diagnostics`)
- `labs/comlab/tests/e2e/test_real_routing.py` (MODIFIED: added `test_vpwr_gate_on_low_rail_suppresses_sensor_fault_routing`, `test_vpwr_gate_off_low_rail_preserves_sf_routing`, and `test_vpwr_gate_on_in_band_rail_matches_gate_off_routing`)
- `apps/wired/audit_tasks/progress_notes/T-AUD-248.md` (UPDATED: added `implement` time row, baseline/red-gate records, mutation check, `VERIFICATION GATE`, and `CODE REVIEW`)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-248.md` (CREATED)

## Commands executed
All shell commands ran from `C:\4DApp\.agy\T-AUD-248` via `/tmp/T-AUD-248_step*.sh` scripts in Git Bash with `PYTHONDONTWRITEBYTECODE=1`:
1. `/tmp/T-AUD-248_step1.sh` — pre-edit First action, preconditions, and `### Verification ###` step 2 baseline (P1)
2. `/tmp/T-AUD-248_step2.sh` — red gate run of `tests/e2e/test_real_routing.py -k "vpwr and routing"` after adding R4 tests and before editing `integration_shim.py`
3. `/tmp/T-AUD-248_step3.sh` / `step3b.sh` / `step3c.sh` — `py_compile`, `ruff check`, `ruff check --select S`, `pyright`, and scoped pytest after implementing R1–R2
4. `/tmp/T-AUD-248_step4.sh` — mutation check with `_vpwr_gate` forced to `return False` running `tests/e2e/test_real_routing.py::test_vpwr_gate_on_low_rail_suppresses_sensor_fault_routing`
5. `/tmp/T-AUD-248_step5_preverify.sh` — `py_compile`, `ruff check --select S`, `pyright`, deployed import sanity, `audit/tools/isolation.py`, and anti-orphan grep
6. `/tmp/T-AUD-248_step6_verify.sh` — final `### Verification ###` steps 1, 2, and 3

## Validation evidence
- **Pre-edit baseline (P1):**
  - `tests`: `373 passed in 10.01s`
  - `registry/tests --deselect registry/tests/test_render_case_library.py`: `585 passed, 5 skipped, 4 deselected in 2.74s`
- **Red gate (before R1/R2 edit):** `1 failed, 4 passed in 0.80s` (`test_vpwr_gate_on_low_rail_suppresses_sensor_fault_routing` failed with `fault_code='SF-002'`).
- **Mutation check (`_vpwr_gate` forced `False`):** `1 failed in 0.68s` (`'SF-002'.startswith('SF-')` assertion failed on `test_vpwr_gate_on_low_rail_suppresses_sensor_fault_routing`); `_vpwr_gate` restored immediately after.
- **Final Verification step 1 (`tests/e2e/test_real_routing.py -k "vpwr and routing"`):** `5 passed in 0.73s` (P2 per C1: 2 existing VPWR tests + 3 new R4 routing tests).
- **Final Verification step 2 (`tests` and `registry/tests --deselect registry/tests/test_render_case_library.py`):**
  - `376 passed in 10.03s` (P3)
  - `585 passed, 5 skipped, 4 deselected in 2.71s` (P3)
- **Final Verification step 3 (`ruff.exe check --no-cache` and `git status --porcelain`):**
  - `All checks passed!`
  - `git status --porcelain`: `M labs/comlab/registry/integration_shim.py`, `M labs/comlab/tests/e2e/test_real_routing.py`, `?? apps/wired/audit_tasks/progress_notes/T-AUD-248.md` (before creating this RESULT; Cowork commits on promotion per `T-AUD-248.go.txt` lane rules).
- **Supplementary static/boundary checks:** `py_compile` exit 0 on both files; `ruff check --select S labs/comlab/registry/integration_shim.py` `All checks passed!`; `pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe labs/comlab/registry/integration_shim.py` `0 errors, 0 warnings, 0 informations`; deployed import sanity `import_ok`; `isolation.py` `violations: 4` (pre-existing R0-2 lines only).

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Step 1 printed `5 passed in 0.73s` (P2 per C1 correction) |
| 2 | MET | Step 2 printed `373 passed` / `585 passed, 5 skipped, 4 deselected` (P1) before edit, and `376 passed` / `585 passed, 5 skipped, 4 deselected` (P3) after edit |
| 3 | MET | Step 3 (`ruff.exe check --no-cache`) printed `All checks passed!` |
| 4 | MET | With `_vpwr_gate` forced to return `False`, `tests/e2e/test_real_routing.py::test_vpwr_gate_on_low_rail_suppresses_sensor_fault_routing` failed (`1 failed in 0.68s`) on `'SF-002'.startswith('SF-')`, then `_vpwr_gate` was restored and recorded in `progress_notes/T-AUD-248.md` |

## Decisions the task did not specify
- Guarded `qualifiers` against `str`/`bytes` and non-iterable malformed values inside `_vpwr_gate` (via `isinstance(qualifiers, (str, bytes))` and `try ... except TypeError`) so a malformed string like `"RAIL_OUT_OF_BAND"` or non-iterable cannot cause substring false positives or raise.
- For R4 test 3 (`test_vpwr_gate_on_in_band_rail_matches_gate_off_routing`), used a shared `session_id` and copied `in_band_payload` (`dict(in_band_payload)`) across the gate-off and gate-on `OrchestratorInboundRequest` calls so the comparison tests gate parity cleanly without shared mutable dict aliasing.

## Pre-existing changes preserved
- Preserved `apps/wired/audit_tasks/progress_notes/T-AUD-248.md` (existing approved plan and baseline note from the plan phase).

## Rollback
No commits were made in this worktree (`agy/T-AUD-248`) per `T-AUD-248.go.txt` lane rules. Roll back code edits with `git restore labs/comlab/registry/integration_shim.py labs/comlab/tests/e2e/test_real_routing.py`.

## Remaining risks or uncertainties
- `audit/tools/baseline.sh` was not run (`### Verification ###` step 2 covered both COMLab suites instead).
- Running `pyright` from repo root on `labs/comlab/tests/e2e/test_real_routing.py` reports 3 pre-existing `reportAttributeAccessIssue` diagnostics on `from tests.fixtures import mock_dtc_lab, mock_gas_lab, mock_obd_lab` (line 11), and `ruff check --select S` on test files flags `S101` `assert` statements; both are pre-existing test-file traits outside the production shim.
