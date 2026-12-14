# Result

## Status
completed

## Summary
Moved `_PID_DISPATCH["ect_c"]` and `_PID_DISPATCH["maf"]` in `labs/comlab/registry/integration_shim.py` from freeze-frame-only to live-first with freeze-frame fallback (`(("obd", "coolant_temp_c"), ("ff", "coolant_temp_c"))` and `(("obd", "mass_airflow_gps"), ("ff", "maf_gps"))`), pinned `_resolve_derived`'s `maf_per_litre` inputs directly to `_resolve_single_source(payload, "ff", ...)` so T-AUD-393/394 stays unchanged, and added `test_live_ect_c_and_maf_resolve_from_obd_live_data` to `labs/comlab/registry/tests/test_integration_shim.py`. No existing tests required R4 edits.

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | `2026-12-14T13:18:51Z` | `2026-12-14T13:21:09Z` | `2.3` | `ABSENT` |

## Files changed
- `labs/comlab/registry/integration_shim.py` (MODIFY: `_PID_DISPATCH` `ect_c`/`maf` moved to live-first with FF fallback; `_resolve_derived` reads `"ff"` directly via `_resolve_single_source`)
- `labs/comlab/registry/tests/test_integration_shim.py` (MODIFY: added `test_live_ect_c_and_maf_resolve_from_obd_live_data`)
- `apps/wired/audit_tasks/progress_notes/T-AUD-801.md` (CREATE)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-801.md` (CREATE)

## Commands executed
1. First action & preconditions: `git status --porcelain`, `git branch --show-current` (`agy/T-AUD-801`), `git rev-parse --short HEAD` (`95fb180a`), precondition file checks (`checked`).
2. Baseline Verification steps 1-3:
   - `C:/4DApp/.venv/Scripts/python.exe -X utf8 -I -B audit/logic_20261213/probes/T-AUD-672/D10.py`
   - `cd labs/comlab && PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q`
   - `git status --porcelain labs/comlab/registry/docs/`
   - `cd labs/comlab && PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q registry/tests/test_t_aud_393_maf_per_litre.py registry/tests/test_t_aud_394_maf_warm_idle.py`
3. Red gate: `cd labs/comlab && PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q registry/tests/test_integration_shim.py -k test_live_ect_c_and_maf_resolve_from_obd_live_data`
4. Static checks: `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on the two edited `.py` files.
5. After-edit Verification steps 1-4 (D10 probe, full COMLab pytest + docs status, T-AUD-393/394 pytest, `git status --porcelain`).

## Validation evidence
- **Baseline (before edits):**
  - Step 1: `REPRO D10 ect_c=None maf=None verdict=SF-001(sensor_fault) vs ect_c=120.0 maf=10.0 / overheating`
  - Step 2: `1145 passed, 5 skipped in 12.28s`; `git status --porcelain labs/comlab/registry/docs/` empty
  - Step 3: `15 passed in 0.41s`
  - Red gate (new test before R1): `FAILED registry/tests/test_integration_shim.py::test_live_ect_c_and_maf_resolve_from_obd_live_data` (`AssertionError: assert None == 120.0`)
- **After edits:**
  - Step 1: `NOREPRO D10`
  - Step 2: `1146 passed, 5 skipped in 10.52s`; `git status --porcelain labs/comlab/registry/docs/` empty
  - Step 3: `15 passed in 0.43s`
  - `git diff 95fb180a --stat`: only `labs/comlab/registry/integration_shim.py` and `labs/comlab/registry/tests/test_integration_shim.py` (36 insertions, 5 deletions).
  - Static checks: `py_compile` exit 0; `ruff check` `All checks passed!`; `ruff check --select S` 0 findings on `integration_shim.py` (S101 `assert` only in `test_integration_shim.py`); `pyright` 0 errors on changed lines and `test_integration_shim.py` (1 pre-existing error on untouched `integration_shim.py:1128`).
- **R4 edited tests:** none.

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Step 1: `NOREPRO D10` (was `REPRO D10 ...`); Step 2: `1146 passed, 5 skipped in 10.52s` and empty `labs/comlab/registry/docs/` status (was `1145 passed, 5 skipped`); Step 3: `15 passed in 0.43s` (unchanged). |
| 2 | MET | `git diff 95fb180a --stat` lists only `labs/comlab/registry/integration_shim.py` and `labs/comlab/registry/tests/test_integration_shim.py`; `git status --porcelain` shows only the 4 files in `### Files to touch ###`. |

## Decisions the task did not specify
- In `test_live_ect_c_and_maf_resolve_from_obd_live_data`, included freeze-frame fallback (`obs_ff`) and both-absent (`obs_none`) assertions alongside the live-only and live-overrides-FF assertions specified in R3, within the single new test function so the test count stays at +1 (`1146 passed`).

## Pre-existing changes preserved
none (clean worktree at `95fb180a`).

## Rollback
No commits were made in this worktree (per lane rule; Cowork commits on promotion). Restore edited tracked files with `git restore labs/comlab/registry/integration_shim.py labs/comlab/registry/tests/test_integration_shim.py` and remove the untracked note and result files if needed.

## Remaining risks or uncertainties
none
