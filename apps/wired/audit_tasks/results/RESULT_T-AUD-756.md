# Result

## Status
completed

## Summary
Resolved all 8 orphan BDD scenarios in `labs/comlab/docs/COMLab_BDD.md` (lines 262, 268, 292, 297, 302, 314, 321, 339 at `ffdc5aa1`; lines 223, 229, 253, 258, 263, 275, 282, 300 at `BASE=fc640122`): 5 live behaviours are now covered in `labs/comlab/tests/unit/test_t_aud_756_bdd_orphans.py` with their trace keys and linked from `COMLab_BDD.md`, and 3 scenarios describing deleted v1 modules (T-AUD-186, T-AUD-188) were retired from `COMLab_BDD.md`.

### Scenario disposition (8/8)

| `ffdc5aa1` line | `BASE` line | Scenario title | Disposition |
|---:|---:|---|---|
| 262 | 223 | A second operating point promotes the delta-matched family | `tested test_second_operating_point_promotes_delta_matched_family` |
| 268 | 229 | Without a second frame the path is single-point | `tested test_without_second_frame_path_is_single_point` |
| 292 | 253 | VE evidence is gated to valid cross-checks | `retired missing module: VE evidence gate (ve_validity reader and unit/test_ve_evidence_gate.py removed in T-AUD-186)` |
| 297 | 258 | Trim evidence is suppressed outside closed loop | `tested test_trim_evidence_suppressed_outside_closed_loop` |
| 302 | 263 | Trim analytics blocked upstream are not used | `tested test_trim_analytics_blocked_upstream_are_not_used` |
| 314 | 275 | Railed sensors with broken bank symmetry flag an ECU hardware fault | `retired missing module: ecu_hardware_checker (checker and unit/test_ecu_hardware_checker.py deleted in T-AUD-188)` |
| 321 | 282 | Plausible sensor values report no ECU hardware fault | `retired missing module: ecu_hardware_checker (checker and unit/test_ecu_hardware_checker.py deleted in T-AUD-188)` |
| 339 | 300 | A legacy car without a scanner degrades to gas-dominant | `tested test_legacy_car_without_scanner_degrades_to_gas_dominant` |

### Time

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-18T19:09:12Z | 2026-12-18T19:13:46Z | 4.6 | ABSENT |

## Files changed
- `labs/comlab/docs/COMLab_BDD.md` (MODIFIED: linked `unit/test_t_aud_756_bdd_orphans.py` on the 3 surviving features, removed deleted test module references, retired the 3 deleted-module scenarios)
- `labs/comlab/tests/unit/test_t_aud_756_bdd_orphans.py` (CREATED: 5 unit tests covering the 5 live scenarios)
- `apps/wired/audit_tasks/progress_notes/T-AUD-756.md` (CREATED: baseline, readiness challenge, mutation checks, gates, time)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-756.md` (CREATED: this result)

## Commands executed
- `git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD`
- `C:/4DApp/.venv/Scripts/python.exe -c "import comlab; print(comlab.__file__)"` (with `PYTHONPATH=$PWD\labs\comlab`)
- `C:/4DApp/.venv/Scripts/python.exe -X utf8 -B audit/scratch/D2/d2_bdd_trace.py comlab` (baseline and after-state)
- `C:/4DApp/.venv/Scripts/python.exe -m py_compile labs/comlab/tests/unit/test_t_aud_756_bdd_orphans.py`
- `py -m ruff check labs/comlab/tests/unit/test_t_aud_756_bdd_orphans.py`
- `py -m ruff check --select S labs/comlab/tests/unit/test_t_aud_756_bdd_orphans.py`
- `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe labs/comlab/tests/unit/test_t_aud_756_bdd_orphans.py`
- `C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -v tests/unit/test_t_aud_756_bdd_orphans.py` (from `labs/comlab`)
- In-memory mutation verification of all 5 new tests (R4)
- `C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q registry tests` (from `labs/comlab`)
- `git restore -- labs/comlab/registry/docs/case_library.html`

## Validation evidence
- **Step 1 (`d2_bdd_trace.py comlab` filtered `^ORPHAN|^RESULT`, cut to 90 chars):**
  ```text
  ORPHAN    COMLab_BDD.md:58 'An air-metering strategy inconsistent with its sensors is reje
  ORPHAN    COMLab_BDD.md:64 'A downstream trim role without a downstream sensor is rejected
  ORPHAN    COMLab_BDD.md:98 'A non-start engine does not abort on missing gas data' keys=['
  ORPHAN    COMLab_BDD.md:130 'Unread symptom fields route nothing' keys=['route_symptom({})
  ```
  (All 5 live scenarios report `COVERED ... live=1` in `unit/test_t_aud_756_bdd_orphans.py`; summary `scenarios=30 orphans=4` — down from `scenarios=33 orphans=12`.)
- **Step 2 (`pytest -p no:cacheprovider -q registry tests`):**
  `1309 passed, 5 skipped in 11.74s` (exit 0).
- **Static checks:** `py_compile` exit 0; `ruff check` `All checks passed!`; `pyright` `0 errors, 0 warnings, 0 informations`.
- **Mutation checks (R4):** All 5 new tests killed their assertion mutations (`AssertionError`).

## Criteria
| # | Criterion | Status | Evidence |
|---|---|---|---|
| 1 | Step 1 prints the after-state (no `ORPHAN` line for these 8 titles) | MET | `d2_bdd_trace.py comlab` prints only `:58`, `:64`, `:98`, `:130` as `ORPHAN`; all 5 live scenarios are `COVERED` (`live=1`) and 3 retired scenarios removed |
| 2 | Each of the 8 scenarios is in the RESULT as `tested <test name>` or `retired <reason>` | MET | See `### Scenario disposition (8/8)` table above |
| 3 | Step 2 passes (`passed` and no `failed` or `error`) | MET | `1309 passed, 5 skipped in 11.74s` (exit 0) |
| 4 | `git diff $BASE --stat` lists only paths named in `### Files to touch ###` | MET | Only the 4 paths in `### Files to touch ###` are modified/untracked (`case_library.html` restored via `git restore`) |

## Decisions the task did not specify
- **Deleted test module references in `*Tests:` lines:** Removed deleted modules `unit/test_ve_evidence_gate.py`, `unit/test_ltft_cell_classification.py`, and `unit/test_ecu_hardware_checker.py` from the `*Tests:` lines of the edited features so `d2_bdd_trace.py` reports no `MISSING_MODULES` on the edited features, following the T-AUD-718 retirement style.
- **Out-of-scope orphan at `:130`:** Left `COMLab_BDD.md:130 'Unread symptom fields route nothing'` untouched because it is outside the 8 target scenarios (`orphans=4` rather than `3`).

## Pre-existing changes preserved
None (`git status --porcelain` was clean at `BASE=fc640122`).

## Rollback
Undo modified tracked file with `git restore -- labs/comlab/docs/COMLab_BDD.md` and remove the 3 created files (`labs/comlab/tests/unit/test_t_aud_756_bdd_orphans.py`, `apps/wired/audit_tasks/progress_notes/T-AUD-756.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-756.md`).

## Remaining risks or uncertainties
None for T-AUD-756. Note: `COMLab_BDD.md:130 'Unread symptom fields route nothing'` remains an out-of-scope orphan on `BASE=fc640122` (`orphans=4` total with the 3 held rows `:58`, `:64`, `:98`).
