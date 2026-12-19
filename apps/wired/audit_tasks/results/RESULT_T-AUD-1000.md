# Result

## Status
completed

## Summary
Wired `downstream_o2_present` from `apps/wired/wired/composition.py` through a new optional field `OrchestratorInboundRequest.downstream_o2_present: bool | None = None` (`labs/comlab/comlab/schemas/ingestion.py`) into `FaultAtlasRouter.route()` (`labs/comlab/comlab/core/fault_atlas_router.py`), and copied `stage_d.catalyst_efficiency_index_pct` onto `v2_result.performance_analytics` per R5. Followed Cowork plan correction 2 (C1–C3): full mode is `confidence == "HIGH"` with a boolean `emissions.downstream_o2_present`, basic mode (`PARTIAL`/`NONE`, matching `apps/ui/app.py:345-350`) derives `downstream_o2_present` from `obd_output is not None and obd_output.downstream_o2_v is not None`, and conflicting `downstream_o2_present` + `vehicle_dna` fails closed with `ERR-CONTRACT-002`.

- **v7 accuracy suite (`apps/wired/v7/run_suite.py`):**
  - BASE (`590f09fa`): `Accuracy Cases: 120/274 passed (43.80%)`
  - After: `Accuracy Cases: 120/274 passed (43.80%)` (unchanged; zero R4 re-pins required).

### Time
| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| plan | 2026-12-19T01:35:39Z | 2026-12-19T01:40:40Z | 5.0 | ABSENT |
| implement | 2026-12-19T01:47:02Z | 2026-12-19T01:55:10Z | 8.1 | ABSENT |

## Files changed
- `labs/comlab/comlab/schemas/ingestion.py` (MODIFIED): added `OrchestratorInboundRequest.downstream_o2_present: bool | None = None` and `@model_validator(mode="after")` `_downstream_o2_consistent_with_vehicle_dna` (`ERR-CONTRACT-002`).
- `labs/comlab/comlab/core/fault_atlas_router.py` (MODIFIED): updated `downstream_o2_present=` in `self._analytics.compute(...)` to prefer `_req.downstream_o2_present` when not `None`, and copied `"catalyst_efficiency_index_pct": stage_d.catalyst_efficiency_index_pct` in `v2_result.performance_analytics.model_copy(...)` (R5).
- `apps/wired/wired/composition.py` (MODIFIED): derived `downstream_o2_present` per C1 (`HIGH` decoded flag vs `PARTIAL`/`NONE` basic mode `obd_output is not None and obd_output.downstream_o2_v is not None`) and passed it to `OrchestratorInboundRequest(...)`.
- `apps/wired/tests/test_t_aud_1000_downstream_o2_catalyst_index.py` (CREATED): 10 tests covering R3 (a)–(c) and C2 (d)–(f).
- `labs/comlab/tests/unit/test_t_aud_1000_request_downstream_o2.py` (CREATED): 9 tests covering legacy payload compatibility, explicit flags, `vehicle_dna` matching/fallback/`ERR-CONTRACT-002` conflict, and router CHI propagation.
- `apps/wired/audit_tasks/progress_notes/T-AUD-1000.md` (MODIFIED): updated `## Plan` for correction 2 and recorded `VERIFICATION GATE`, `CODE REVIEW`, and `## Time`.
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1000.md` (CREATED): this result file.

## Commands executed
All Python/pytest commands ran from worktree `C:\4DApp\.agy\T-AUD-1000` with `PYTHONPATH="$PWD\apps\wired;$PWD\labs\comlab"`, `PYTHONDONTWRITEBYTECODE=1`, `C:\4DApp\.venv\Scripts\python.exe`, and `-p no:cacheprovider`:
- Import check: `python -c "import comlab, wired; print(comlab.__file__); print(wired.__file__)"` → both inside `C:\4DApp\.agy\T-AUD-1000`.
- Red gate (BASE `590f09fa`):
  - `pytest -p no:cacheprovider -v tests/test_t_aud_1000_downstream_o2_catalyst_index.py` (in `apps/wired`) → `4 failed, 6 passed in 2.38s`.
  - `pytest -p no:cacheprovider -q --tb=line tests/unit/test_t_aud_1000_request_downstream_o2.py` (in `labs/comlab`) → `9 failed in 0.63s`.
- Inner loop on all 5 `.py` files:
  - `python -m py_compile <5 files>` → exit `0`.
  - `py -m ruff check <5 files>` → `All checks passed!` (exit `0`).
  - `py -m ruff check --select S <3 prod files>` → `All checks passed!` (exit `0`).
  - `PYRIGHT_PYTHON_FORCE_VERSION=1.1.410 py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe <4 files>` → `0 errors, 0 warnings, 0 informations` (and 0 errors on touched lines of `composition.py`).
- Anti-orphan check: `git grep -n "downstream_o2_present" -- "labs/comlab/comlab/*.py" "apps/wired/wired/*.py"`.
- Mutant check (R3): reverted `fault_atlas_router.py` to ignore `_req.downstream_o2_present` → `4 failed, 6 passed in 2.20s` (`test_a_full_mode_high_vin_computes_catalyst_index` failed: `AssertionError: assert None == 20.4`); restored immediately.
- Verification steps 1–7:
  1. `(cd apps/wired) pytest -p no:cacheprovider -q tests/test_t_aud_1000_downstream_o2_catalyst_index.py`
  2. `(cd labs/comlab) pytest -p no:cacheprovider -q tests/unit/test_t_aud_1000_request_downstream_o2.py`
  3. `(cd labs/comlab) pytest -p no:cacheprovider -q` + `git restore -- labs/comlab/registry/docs/case_library.html`
  4. `(cd apps/wired) pytest -p no:cacheprovider -q`
  5. `(cd apps/ui) pytest -p no:cacheprovider -q`
  6. `(cd apps/wired) python v7/run_suite.py` (grep `Accuracy Cases`)
  7. `git status --porcelain`

## Validation evidence
- **Step 1 (`apps/wired/tests/test_t_aud_1000_downstream_o2_catalyst_index.py`):** `10 passed in 2.45s` (exit `0`).
- **Step 2 (`labs/comlab/tests/unit/test_t_aud_1000_request_downstream_o2.py`):** `9 passed in 0.61s` (exit `0`).
- **Step 3 (`labs/comlab` full suite):** `1344 passed, 5 skipped in 13.70s` (exit `0`; BASE `1335 passed, 5 skipped` + `9` NEW; `labs/comlab/registry/docs/case_library.html` restored).
- **Step 4 (`apps/wired` full suite):** `337 passed in 87.24s (0:01:27)` (exit `0`; BASE `327 passed` + `10` NEW).
- **Step 5 (`apps/ui` full suite):** `171 passed in 24.89s` (exit `0`; matches BASE `171 passed`).
- **Step 6 (`apps/wired/v7/run_suite.py`):** `Accuracy Cases: 120/274 passed (43.80%)` (exit `0`; matches BASE `120/274 passed (43.80%)`).
- **Step 7 (`git status --porcelain`):** shows only authorized write-scope files (plus Cowork's pre-existing `apps/wired/audit_tasks/corrections/T-AUD-1000_plan_correction_2.md`). No commit made per lane rules (Cowork commits on promotion).
- **Absence of previous decisive failure:** `diagnose()` on real `HIGH` VIN `VF7SA5FR8AW511081` and on basic-mode (`NONE`/`PARTIAL`) inputs with `downstream_o2_v` sent now returns `catalyst_efficiency_index_pct == 20.4` instead of `None`; de-cat (`overrides={"de_cat": True}`), built `HIGH` decode with `downstream_o2_present=False`, and basic mode without `downstream_o2_v` all return `None`.

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | All Verification steps 1–7 passed with expected after-states (`10 passed`, `9 passed`, `1344 passed, 5 skipped`, `337 passed`, `171 passed`, `Accuracy Cases: 120/274 passed (43.80%)`, write-scope-only `git status`). |
| 2 | MET | Red gate on BASE `590f09fa` confirmed NEW `(a)` failed (`assert None == 20.4`) while `(b)` and `(c)` passed (`None`); R3 mutant test confirmed router ignoring `_req.downstream_o2_present` causes `(a)` to fail (`assert None == 20.4`). |
| 3 | MET | All modified and created paths are strictly within `### Files to touch ###` (no commits performed per `T-AUD-1000.go.txt` lane rules; Cowork commits on promotion). |

## Decisions the task did not specify
- **Full-mode vs basic-mode predicate (C1, approved in `T-AUD-1000_plan_correction_2.md`):** full mode is `vin_dna.get("confidence") == "HIGH"` and `isinstance(emissions.get("downstream_o2_present"), bool)`, matching `apps/ui/app.py:345-350`; `PARTIAL` and `NONE` use `obd_output is not None and obd_output.downstream_o2_v is not None`.
- **Conflict rule when both `vehicle_dna` and `downstream_o2_present` are provided (C3, approved in `T-AUD-1000_plan_correction_2.md`):** `@model_validator(mode="after")` on `OrchestratorInboundRequest` raises `ValueError` naming `ERR-CONTRACT-002` on disagreement; omitted `downstream_o2_present` stays `None` and falls back to `vehicle_dna` in `FaultAtlasRouter.route()`.
- **Full-mode test fixtures (C2, approved in `T-AUD-1000_plan_correction_2.md`):** `(a)` and `(b)` use real in-scope `HIGH` VIN `VF7SA5FR8AW511081`; `(c)` tests both a `HIGH` decode built in the test (cloning `build_vehicle_dna` output with `emissions.downstream_o2_present=False`) and a `PARTIAL` basic-mode case (`WVWZZZ1JZXW000001`) with no `downstream_o2_v` sent.

## Pre-existing changes preserved
- `apps/wired/audit_tasks/corrections/T-AUD-1000_plan_correction_2.md` (pre-existing untracked Cowork plan review; untouched).
- `apps/wired/audit_tasks/progress_notes/T-AUD-1000.round1.md` and `T-AUD-1000.blocker.json` (archived round 1 notes; untouched).

## Rollback
In worktree `C:\4DApp\.agy\T-AUD-1000`:
- `git restore -- labs/comlab/comlab/schemas/ingestion.py labs/comlab/comlab/core/fault_atlas_router.py apps/wired/wired/composition.py`
- Remove untracked new files: `apps/wired/tests/test_t_aud_1000_downstream_o2_catalyst_index.py`, `labs/comlab/tests/unit/test_t_aud_1000_request_downstream_o2.py`, `apps/wired/audit_tasks/results/RESULT_T-AUD-1000.md` (and revert `apps/wired/audit_tasks/progress_notes/T-AUD-1000.md`).

## Remaining risks or uncertainties
- **Accepted false pass (recorded per C1):** If a VIN decodes `HIGH` and the technician unticks "Use this decoded DNA" in the UI, `wired` cannot see that checkbox state and still uses `emissions["downstream_o2_present"]`.
- **Inherent to R2 (basic mode without PID $13 wire field):** In basic mode (`PARTIAL`/`NONE`), if PID $13 `B1S2` is ticked in the UI but `downstream_o2_v` is left blank, `ui_payload.py` omits `downstream_o2_v` and `composition.py` infers `downstream_o2_present=False` (`catalyst_efficiency_index_pct=None`). Conversely, a direct non-UI API caller sending `downstream_o2_v` in basic mode on a sensorless car triggers `downstream_o2_present=True`.
