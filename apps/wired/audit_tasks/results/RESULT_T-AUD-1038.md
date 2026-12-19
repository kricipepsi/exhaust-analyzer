# Result

## Status
completed

## Summary
Changed `SF-007`'s `P0053` `dtc_evidence` row in `labs/comlab/registry/rules/sensor_fault.json` from `"tier": "SUGGESTIVE"` to `"tier": "GATING"` (exact 1-line diff, no other byte modified) and added `labs/comlab/registry/tests/test_t_aud_1038_sf007_needs_heater_dtc.py` covering both the decisive (`DTCS = []` excludes `SF-007`) and guard (`DTCS = ["P0053"]` includes `SF-007`) cases.

v7 accuracy comparison (R3):
- Before (`BASE` `6cdc7410`): `Accuracy Cases: 120/274 passed (43.80%)`
- After: `Accuracy Cases: 120/274 passed (43.80%)`

Time:

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-19T07:31:06Z | 2026-12-19T07:36:53Z | 5.8 | ABSENT |

## Files changed
- `labs/comlab/registry/rules/sensor_fault.json` (MODIFIED: R1 only — `"tier": "SUGGESTIVE",` -> `"tier": "GATING",` on `SF-007` `dtc_evidence` `P0053` row)
- `labs/comlab/registry/tests/test_t_aud_1038_sf007_needs_heater_dtc.py` (CREATED: R2 decisive and guard tests)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1038.md` (CREATED: readiness challenge, BASE outputs, verification gate, code review, time)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1038.md` (CREATED: this file)

## Commands executed
- Baseline & preconditions: `git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD` (`6cdc7410`), `"tier": "SUGGESTIVE"` count (`25` -> `24`), precondition file check, `PYTHONPATH` import check (`registry` and `wired` resolved inside worktree `C:\4DApp\.agy\T-AUD-1038`).
- BASE Verification steps 3–5 (`labs/comlab` pytest, `git restore labs/comlab/registry/docs/case_library.html`, `apps/wired` pytest, `apps/wired/v7/run_suite.py`).
- Red gate: `pytest -p no:cacheprovider -v registry/tests/test_t_aud_1038_sf007_needs_heater_dtc.py` on `BASE`.
- Inner loop: `py_compile`, JSON parse check, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`.
- After Verification steps 1–6 (using `PY=C:/4DApp/.venv/Scripts/python.exe`, `PYTHONDONTWRITEBYTECODE=1`, `PYTHONPATH="$PWD\labs\comlab;$PWD\apps\wired"`, `git restore labs/comlab/registry/docs/case_library.html`).

## Validation evidence
- **Red gate on `BASE` (`6cdc7410`):**
  - `test_sf007_does_not_score_without_heater_dtc`: `FAILED` (`AssertionError: assert 'SF-007' not in {'SF-002', 'SF-007', 'SF-008'}`)
  - `test_sf007_scores_with_confirmed_p0053`: `PASSED`
  - Summary: `1 failed, 1 passed in 0.58s`
- **Step 1 (`git diff 6cdc7410 -- labs/comlab/registry/rules/sensor_fault.json`):**
  ```diff
  -          "tier": "SUGGESTIVE",
  +          "tier": "GATING",
  ```
- **Step 2 (NEW + D7):** `4 passed in 0.48s` (exit 0)
- **Step 3 (`labs/comlab` pytest):** BASE `1352 passed, 5 skipped in 12.50s` -> After `1354 passed, 5 skipped in 11.15s` (exit 0; `case_library.html` restored via `git restore`)
- **Step 4 (`apps/wired` pytest):** BASE `337 passed in 93.25s (0:01:33)` -> After `337 passed in 74.11s (0:01:14)` (exit 0)
- **Step 5 (`apps/wired/v7/run_suite.py`):** BASE `Accuracy Cases: 120/274 passed (43.80%)` -> After `Accuracy Cases: 120/274 passed (43.80%)` (exit 0)
- **Step 6 (`git status --porcelain`):** Only the 4 files in `### Files to touch ###` (uncommitted per lane rule; Cowork commits on promote).
- **Static checks on NEW test:** `py_compile` exit 0; `ruff check` `All checks passed!` (exit 0); `ruff check --select S` only `S101` (`assert` in pytest); `pyright` `0 errors, 0 warnings, 0 informations` (exit 0).

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Every Verification step prints the expected after-state: Step 1 single `-`/`+` line (`SUGGESTIVE` -> `GATING`); Step 2 `4 passed in 0.48s`; Step 3 `1354 passed, 5 skipped in 11.15s` (BASE `1352` + 2 NEW); Step 4 `337 passed` (matches BASE `337 passed`, 0 failed/error); Step 5 `Accuracy Cases: 120/274 passed (43.80%)` unchanged; Step 6 only the 4 write-scope files (no commits per lane rule). |
| 2 | MET | On `BASE` `6cdc7410`, NEW (a) `test_sf007_does_not_score_without_heater_dtc` failed (`AssertionError: assert 'SF-007' not in {'SF-002', 'SF-007', 'SF-008'}`) and NEW (b) `test_sf007_scores_with_confirmed_p0053` passed (`1 failed, 1 passed in 0.58s`). |
| 3 | MET | Only the 4 paths named in `### Files to touch ###` were created or modified (uncommitted in worktree `agy/T-AUD-1038` per lane rules; Cowork commits on promote). |

## Decisions the task did not specify
- `apps/wired` pytest collects and passes `337 passed` on `BASE` `6cdc7410` (the task-authoring commit) rather than the `420 passed` text in the task file; verified `337 passed` (0 failed, 0 errors) both before and after.
- Followed `T-AUD-1038.go.txt` lane overrides: did not run `git commit`/`git push`/`git switch`/`git checkout`, used `git restore` for `labs/comlab/registry/docs/case_library.html`, and omitted the git branch/log paste here.

## Pre-existing changes preserved
None (`git status --porcelain` was clean on `BASE` `6cdc7410`).

## Rollback
Restore `labs/comlab/registry/rules/sensor_fault.json` with `git restore labs/comlab/registry/rules/sensor_fault.json` and remove the 3 created files (`labs/comlab/registry/tests/test_t_aud_1038_sf007_needs_heater_dtc.py`, `apps/wired/audit_tasks/progress_notes/T-AUD-1038.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-1038.md`).

## Remaining risks or uncertainties
None. Other heater DTCs (`P0135`, `P0030`–`P0032`) are explicitly out of scope (tracked in `T-AUD-1040`).
