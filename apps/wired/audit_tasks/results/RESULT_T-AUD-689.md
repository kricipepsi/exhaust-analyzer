# Result

## Status
completed

## Summary
Implemented R1–R4 for T-AUD-689 (findings F-C3-4, F-C3-7, F-C3-18) after Cowork confirmed the precheck `SCOPE` finding and added the three pinning test/fixture files to `### Files to touch ###`. Removed `T-AUD-689.blocker.json`, updated `AnalyticsPreconditions` and `O2Normalizer` to read `throttle_pos_pct` (R1), aligned `ECT_WARM_THRESHOLD` and `OBDLab_KG_Wiki.md §9` to `75` °C (R2), aligned `O2_FAULT_DTCS` to DTCLab's 36-code `O2_HISTORY` set without cross-lab imports (R3), added 5 red-to-green regression tests in `test_t_aud_689_gate_contract.py`, and updated the 3 pinning test/fixture files in place (R4). All Verification steps 1–6 pass cleanly.

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| precheck | 2026-12-13T21:26:15Z | 2026-12-13T21:28:33Z | 2.3 | ABSENT |
| implement | 2026-12-13T21:50:39Z | 2026-12-13T21:52:02Z | 1.4 | ABSENT |

## Files changed
- `labs/obdlab/obdlab/core/analytics_preconditions.py` (MODIFIED: R1 `throttle_pos_pct`, R2 `ECT_WARM_THRESHOLD = 75` citing `OBDLab_KG_Wiki.md §4.1`, R3 36-code `O2_FAULT_DTCS`)
- `labs/obdlab/obdlab/core/o2_normalizer.py` (MODIFIED: R1 wideband WOT check reads `throttle_pos_pct`)
- `labs/obdlab/wiki/OBDLab_KG_Wiki.md` (MODIFIED: R2 §9 Engine warm row updated `70` -> `75` with `(aligned to §4.1, T-AUD-689)`)
- `labs/obdlab/tests/unit/test_t_aud_689_gate_contract.py` (CREATED: 5 NEW regression tests covering R1–R3)
- `labs/obdlab/tests/unit/test_analytics_preconditions.py` (MODIFIED: R4 pinning tests updated in place for `coolant_temp_c=75`, `throttle_pos_pct`, and 36-code `O2_FAULT_DTCS`)
- `labs/obdlab/tests/unit/test_o2_normalizer.py` (MODIFIED: R4 line 405 pinning test updated in place for `throttle_pos_pct`)
- `labs/obdlab/tests/pid_logset/logset.json` (MODIFIED: R4 `pid_case_29_gate_wot_active` updated in place `throttle_pos` -> `throttle_pos_pct`)
- `apps/wired/audit_tasks/progress_notes/T-AUD-689.md` (UPDATED: full readiness challenge, red gate log, VERIFICATION GATE, CODE REVIEW, Time)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-689.md` (UPDATED: final result)
- `apps/wired/audit_tasks/progress_notes/T-AUD-689.blocker.json` (REMOVED on resume per `T-AUD-689.go.txt`)

## Commands executed
- Red gate on base: `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=C:\4DApp\.agy\T-AUD-689\labs\obdlab C:\4DApp\.venv\Scripts\python.exe -m pytest -p no:cacheprovider --tb=short tests/unit/test_t_aud_689_gate_contract.py` -> `5 failed in 0.32s`
- Static checks: `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` -> all exit `0`
- Verification Step 1: `PYTHONUTF8=1 PYTHONPATH=C:\4DApp\.agy\T-AUD-689\labs\obdlab C:\4DApp\.venv\Scripts\python.exe -X utf8 -B audit/recheck_20261213/probes_C3/F-C3-4.py` -> `F-C3-4: report probe PASSED (defect not reproduced)`
- Verification Step 2: `PYTHONUTF8=1 PYTHONPATH=C:\4DApp\.agy\T-AUD-689\labs\obdlab C:\4DApp\.venv\Scripts\python.exe -X utf8 -B audit/recheck_20261213/probes_C3/F-C3-7.py` -> `F-C3-7: report probe PASSED (defect not reproduced)`
- Verification Step 3: `PYTHONUTF8=1 PYTHONPATH=C:\4DApp\.agy\T-AUD-689\labs\obdlab C:\4DApp\.venv\Scripts\python.exe -X utf8 -B audit/recheck_20261213/probes_C3/F-C3-18.py` -> `F-C3-18: report probe PASSED (defect not reproduced)`
- Verification Step 4: `(cd labs/obdlab) PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=C:\4DApp\.agy\T-AUD-689\labs\obdlab C:\4DApp\.venv\Scripts\python.exe -m pytest -p no:cacheprovider -q` -> `573 passed in 1.34s`
- Verification Step 5: `(cd labs/dtclab) PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=C:\4DApp\.agy\T-AUD-689\labs\obdlab C:\4DApp\.venv\Scripts\python.exe -m pytest -p no:cacheprovider -q` -> `594 passed in 3.62s`
- Verification Step 6: `git diff HEAD --stat` and `git status --porcelain`

## Validation evidence
- **Before (base `4bad18b7`):**
  - `F-C3-4.py`: `FAILED (defect reproduces)` (`throttle_pos_pct=100 -> gate=VALID`, wideband lambda 1.2 -> `WIDEBAND_OFFSET_CANDIDATE`)
  - `F-C3-7.py`: `FAILED (defect reproduces)` (`ECT=70.0/72.0/74.9: gate=VALID engine_warmed=False`)
  - `F-C3-18.py`: `FAILED (defect reproduces)` (`P0148/P0149 -> O2_FAULT_ACTIVE`, `P0162/P0167 -> VALID`, `OBDLab set size=32`)
  - `test_t_aud_689_gate_contract.py`: `5 failed in 0.32s` (every test failed for its finding's reason)
- **After:**
  - `F-C3-4.py`: `F-C3-4: report probe PASSED (defect not reproduced)`
  - `F-C3-7.py`: `F-C3-7: report probe PASSED (defect not reproduced)`
  - `F-C3-18.py`: `F-C3-18: report probe PASSED (defect not reproduced)`
  - `labs/obdlab`: `573 passed in 1.34s` (568 base + 5 NEW tests)
  - `labs/dtclab`: `594 passed in 3.62s`
  - `py_compile`, `ruff check`, `ruff check --select S`, `pyright`: all 0 errors, 0 warnings.

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Verification Steps 1–3 all printed `PASSED (defect not reproduced)` with `PYTHONPATH=<worktree>/labs/obdlab`. |
| 2 | MET | `labs/obdlab/tests/unit/test_t_aud_689_gate_contract.py` failed 5/5 on base (`5 failed in 0.32s`) and passed after (`573 passed in 1.34s`). |
| 3 | MET | Verification Steps 4–5 passed: `labs/obdlab` `573 passed in 1.34s`, `labs/dtclab` `594 passed in 3.62s`. |
| 4 | MET | `git diff HEAD --stat` lists only paths in `### Files to touch ###` plus Cowork's 2 pre-existing task-spec files (`T-AUD-689_obdlab_gate_contract_689(2).md`, `authoring/T-AUD-689.author.md`). |

## Decisions the task did not specify
- In `labs/obdlab/tests/unit/test_analytics_preconditions.py`, updated `_healthy_pids` (`"throttle_pos"` -> `"throttle_pos_pct"`), `test_gate6_not_wot_pass`, and `test_gate6_throttle_missing_pass` (`del pids["throttle_pos_pct"]`) alongside lines 60, 197, 204, 276, 292 so the Gate 6 test helper and tests stay consistent on `throttle_pos_pct`; kept `assert "P0161" in O2_FAULT_DTCS` in `test_o2_fault_dtcs_bounds` while adding `assert "P0167" in O2_FAULT_DTCS` and updating `len(O2_FAULT_DTCS) == 36` per R4 ("keep every other assertion").

## Pre-existing changes preserved
- `apps/wired/audit_tasks/T-AUD-689_obdlab_gate_contract_689(2).md` (Cowork's spec update authorising the 3 pinning test/fixture files)
- `apps/wired/audit_tasks/authoring/T-AUD-689.author.md` (Cowork's authoring update)

## Rollback
In this worktree, restore tracked files with `git checkout -- labs/obdlab/obdlab/core/analytics_preconditions.py labs/obdlab/obdlab/core/o2_normalizer.py labs/obdlab/wiki/OBDLab_KG_Wiki.md labs/obdlab/tests/unit/test_analytics_preconditions.py labs/obdlab/tests/unit/test_o2_normalizer.py labs/obdlab/tests/pid_logset/logset.json` and remove `labs/obdlab/tests/unit/test_t_aud_689_gate_contract.py`.

## Remaining risks or uncertainties
- None for in-scope behaviour. Cowork promotes and commits these changes into `audit-T-AUD-fixes-20261211`.
