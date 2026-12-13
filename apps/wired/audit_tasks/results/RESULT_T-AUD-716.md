# Result

## Status
completed

## Summary
Implemented T-AUD-716 per R1 (Correction 01, upholding Round 1 hand-back B53):
- Added `LabRoutingDirectiveReason.UNKNOWN_ENGINE_STATE = "UNKNOWN_ENGINE_STATE"` (`# lld: §6.2 — consumer: symptom_router.route_symptom (T-AUD-716)`) in `labs/comlab/comlab/schemas/vocabulary.py`.
- Updated `route_symptom()` in `labs/comlab/comlab/core/symptom_router.py` so any `engine_state` not in `{"running", "cranking", "will_not_start"}` (absent/empty/`None` included) keeps the same flags as before, appends `LabRoutingDirectiveReason.UNKNOWN_ENGINE_STATE` to `directive.reasons`, and logs at WARNING `unknown engine_state '<value>'` (or `'<missing>'` when absent). Known values are unchanged.
- Updated the 3 existing pinning tests in `labs/comlab/tests/unit/test_symptom_router.py` (`test_missing_env`, `test_missing_engine_state`, `test_unknown_engine_state`) in place from `reasons == ()` to `reasons == (LabRoutingDirectiveReason.UNKNOWN_ENGINE_STATE,)`, keeping every other assertion intact.
- Added 8 new unit tests in `labs/comlab/tests/unit/test_t_aud_716_unknown_state.py` (all 8 failed on base for the finding's reason and pass after).
- Preserved Round 1 `apps/wired/audit_tasks/progress_notes/T-AUD-716.blocker.json` untouched as the record of round 1.

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| precheck | `2026-12-13T23:13:45Z` | `2026-12-13T23:15:28Z` | `1.7` | `ABSENT` |
| round2-impl | `2026-12-13T23:21:43Z` | `2026-12-13T23:23:53Z` | `2.2` | `ABSENT` |

## Files changed
- `labs/comlab/comlab/schemas/vocabulary.py` (MODIFIED — added `LabRoutingDirectiveReason.UNKNOWN_ENGINE_STATE`)
- `labs/comlab/comlab/core/symptom_router.py` (MODIFIED — emit `UNKNOWN_ENGINE_STATE` + WARNING for unknown/absent `engine_state`)
- `labs/comlab/tests/unit/test_symptom_router.py` (MODIFIED — updated 3 existing pinning tests in place: `test_missing_env`, `test_missing_engine_state`, `test_unknown_engine_state`)
- `labs/comlab/tests/unit/test_t_aud_716_unknown_state.py` (CREATED — 8 new tests covering misspelt, absent/empty/`None`, `cold_only` interaction, and `LabRoutingDirectiveOut` validation)
- `apps/wired/audit_tasks/progress_notes/T-AUD-716.md` (UPDATED — Round 2 readiness challenge, red-gate lines, `VERIFICATION GATE`, `CODE REVIEW`, `## Time`)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-716.md` (UPDATED — this file)

## Commands executed
1. First action & preconditions: `git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD`, `Select-String -Path labs/comlab/comlab/core/symptom_router.py -Pattern 'def route_symptom'`, file existence checks.
2. Red gate (on base before production edits): `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=C:\4DApp\.agy\T-AUD-716\labs\comlab C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q --tb=line tests/unit/test_t_aud_716_unknown_state.py` (from `labs/comlab`).
3. Inner loop static checks: `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on all 4 touched `.py` files.
4. Scoped tests: `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=C:\4DApp\.agy\T-AUD-716\labs\comlab C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q tests/unit/test_t_aud_716_unknown_state.py tests/unit/test_symptom_router.py` (from `labs/comlab`).
5. Verification step 1: `PYTHONUTF8=1 PYTHONPATH=C:\4DApp\.agy\T-AUD-716\labs\comlab C:/4DApp/.venv/Scripts/python.exe -X utf8 -B audit/recheck_20261213/probes_D2/F-D2-9.py`.
6. Verification step 2: `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=C:\4DApp\.agy\T-AUD-716\labs\comlab C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q registry tests` (from `labs/comlab`), followed by `git restore labs/comlab/registry/docs/case_library.html`.
7. Anti-orphan check: recursive `Select-String -Pattern 'UNKNOWN_ENGINE_STATE'` across `labs/` and `apps/`.
8. Verification step 3: `git diff HEAD --stat` and `git status --porcelain`.

## Validation evidence
- **Red gate (before production edits):** `8 failed in 0.41s` — every test failed with `AssertionError: assert 'UNKNOWN_ENGINE_STATE' in ...` (`test_t_aud_716_unknown_state.py` lines 33, 63, 83, 94).
- **Static checks:** `py_compile OK`; `ruff check`: `All checks passed!`; `ruff check --select S`: `All checks passed!`; `pyright`: `0 errors, 0 warnings, 0 informations`.
- **Scoped tests:** `21 passed in 0.43s`.
- **Verification step 1 (`F-D2-9.py`):**
  ```
  symptom_router: unknown engine_state 'won_not_start' — defaulting to neutral routing
  won_not_start -> LabRoutingDirective(suppress_gaslab=False, suppress_obd_live_pids=False, suppress_mode06_ui=False, cold_start_mode=False, reasons=(<LabRoutingDirectiveReason.UNKNOWN_ENGINE_STATE: 'UNKNOWN_ENGINE_STATE'>,))
  docs won_not_start hits: 0
  labs/comlab/comlab/schemas/ingestion.py:144: symptom_dna: dict | None = None  # lld: §3.2 — back-compat; new code reads top-level
  labs/comlab/comlab/schemas/ingestion.py:534: symptom_dna: dict = Field(default_factory=dict)
  RESULT: PARTLY: spelling fixed (docs hits=0); an unknown value routes nothing silently=False; symptom_dna is an untyped dict
  ```
- **Verification step 2 (`labs/comlab` `registry tests`):** `1099 passed, 5 skipped in 9.69s` (base `1091 passed, 5 skipped` + 8 NEW tests).
- **Verification step 3 (`git status --porcelain`):**
  ```
   M apps/wired/audit_tasks/T-AUD-716_comlab_router_unknown_state_716(2).md
   M apps/wired/audit_tasks/authoring/T-AUD-716.author.md
   M labs/comlab/comlab/core/symptom_router.py
   M labs/comlab/comlab/schemas/vocabulary.py
   M labs/comlab/tests/unit/test_symptom_router.py
  ?? apps/wired/audit_tasks/progress_notes/T-AUD-716.blocker.json
  ?? apps/wired/audit_tasks/progress_notes/T-AUD-716.md
  ?? apps/wired/audit_tasks/results/RESULT_T-AUD-716.md
  ?? labs/comlab/tests/unit/test_t_aud_716_unknown_state.py
  ```

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Step 1 (`F-D2-9.py`) prints `reasons=(<LabRoutingDirectiveReason.UNKNOWN_ENGINE_STATE: 'UNKNOWN_ENGINE_STATE'>,)`, WARNING `unknown engine_state 'won_not_start'`, and `an unknown value routes nothing silently=False`. |
| 2 | MET | NEW `labs/comlab/tests/unit/test_t_aud_716_unknown_state.py` failed on base (`8 failed in 0.41s`) and passes after (`21 passed` scoped; `1099 passed, 5 skipped` full comlab suite). |
| 3 | MET | Step 2 (`pytest -p no:cacheprovider -q registry tests`) passed: `1099 passed, 5 skipped in 9.69s` (0 failed, 0 errors); `case_library.html` restored. |
| 4 | MET | `git diff HEAD --stat` and `git status --porcelain` show only `### Files to touch ###` paths (plus pre-existing Cowork Correction 01 patches to the task/authoring files and Round 1 `T-AUD-716.blocker.json`). |

## Decisions the task did not specify
- Kept `"engine_state missing"` in the absent-state WARNING log (`"symptom_router: unknown engine_state '<missing>' — engine_state missing, defaulting to neutral routing"`) so both R1 (`unknown engine_state '<missing>'`) and the existing log assertions in `test_symptom_router.py` (`test_missing_env`, `test_missing_engine_state`) pass without weakening any existing assertion.
- Handled `environmental_conditions: None` via `symptom_dna.get("environmental_conditions") or {}` and treated `engine_state` values of `None` or `""` as absent (`'<missing>'`).

## Pre-existing changes preserved
- `apps/wired/audit_tasks/T-AUD-716_comlab_router_unknown_state_716(2).md` (Cowork Correction 01 patch)
- `apps/wired/audit_tasks/authoring/T-AUD-716.author.md` (Cowork Correction 01 patch)
- `apps/wired/audit_tasks/progress_notes/T-AUD-716.blocker.json` (Round 1 blocker record, preserved untouched per lane instructions)

## Rollback
`git restore labs/comlab/comlab/core/symptom_router.py labs/comlab/comlab/schemas/vocabulary.py labs/comlab/tests/unit/test_symptom_router.py` and remove `labs/comlab/tests/unit/test_t_aud_716_unknown_state.py`, `apps/wired/audit_tasks/progress_notes/T-AUD-716.md`, and `apps/wired/audit_tasks/results/RESULT_T-AUD-716.md`.

## Remaining risks or uncertainties
- `apps/ui/ui_payload.py::routing_notices` was not modified (out of scope); if UI copy for `UNKNOWN_ENGINE_STATE` is desired later, it can be added as its own UI row.
