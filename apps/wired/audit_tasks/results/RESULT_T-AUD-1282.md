# Result

## Status
completed

## Summary
Added `"EL-001"`, `"LC-001"`, and `"MF-002"` to `_CODE_ALONE_NOT_ENOUGH` in `labs/comlab/registry/integration_shim.py`, added `"_CODE_ALONE_NOT_ENOUGH"` (sorted first) to each rule's `shim_conditions` list in `exhaust_leak.json`, `lean_condition.json`, and `misfire.json`, and narrowed `_score_rule`'s guard so it fires only when at least one `dtc_evidence` row matches (`any(_check_dtc_evidence(ev, obs) for ev in rule.dtc_evidence)`) and `_has_signal_evidence(rule, obs)` is false. This prevents a lone `P0174` (or `P0171 + P0174`) on clean gas from awarding `LC-001`, `EL-001`, or `MF-002`, while keeping all 9 R2 C4/C5/C6 override tests green and leaving `r1279d` (`LC-001`) and `r1279a` (`NF-002`) intact. Added `test_t_aud_1282_lean_code_alone.py` and ran `resync_register.py` across all three registers (`gone 0` on each).

## Files changed
- `labs/comlab/registry/integration_shim.py` (modified: `_CODE_ALONE_NOT_ENOUGH` and `_score_rule` guard)
- `labs/comlab/registry/rules/exhaust_leak.json` (modified: EL-001 `shim_conditions`)
- `labs/comlab/registry/rules/lean_condition.json` (modified: LC-001 `shim_conditions`)
- `labs/comlab/registry/rules/misfire.json` (modified: MF-002 `shim_conditions`)
- `labs/comlab/registry/tests/test_t_aud_1282_lean_code_alone.py` (created: R-test)
- `apps/wired/audit_tasks/codeaudit/candidates_comlab.csv` (modified by `resync_register.py`)
- `apps/wired/audit_tasks/codeaudit/claims_comlab.csv` (modified by `resync_register.py`)
- `apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv` (modified by `resync_register.py`)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1282.md` (created/updated)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1282.md` (created)

## Commands executed
All commands ran from `C:\4DApp\.agy\T-AUD-1282` (or the suite subdirectory inside it) using `C:\4DApp\.venv\Scripts\python.exe`, `PYTHONDONTWRITEBYTECODE=1`, and `PYTHONPATH=C:\4DApp\.agy\T-AUD-1282\labs\comlab;C:\4DApp\.agy\T-AUD-1282\labs\obdlab;C:\4DApp\.agy\T-AUD-1282\apps\wired;C:\4DApp\.agy\T-AUD-1282\apps\ui` (verified `registry`, `comlab`, `obdlab`, and `wired` resolve inside the worktree):
- Step 1: `pytest -p no:cacheprovider -q registry/tests/test_t_aud_1282_lean_code_alone.py` (in `labs/comlab`)
- Step 2: `pytest -p no:cacheprovider -q` (in `labs/comlab`) + `git restore labs/comlab/registry/docs/case_library.html`
- Step 3: `pytest -p no:cacheprovider -q` (in `apps/wired`)
- Step 4: `python v7/run_suite.py` (in `apps/wired`, filtered for `Accuracy Cases`)
- Step 5: `python -I apps/wired/audit_tasks/codeaudit/resync_register.py --register <r> --base eb497ec51473244c7ca510390bfc7933392ad828 --apply` for `gaslab-code`, `comlab-code`, `rest-code` (`PYTHONIOENCODING=utf-8`)
- Step 6: `pytest -p no:cacheprovider -q apps/wired/audit_tasks/test_t_aud_654_register_sweep.py`
- Step 7: `git status --porcelain`
- Step 8: `pytest -p no:cacheprovider -q tests` (in `apps/ui`)
- Step 9: `python C:/4DApp/recheck/scratch/preauth/probe.py "C:\4DApp\.agy\T-AUD-1282" r1279 healthy`
- Extra static checks on touched `.py` files: `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`

## Validation evidence
- **Step 1 (P2):** `3 passed in 0.40s` (BASE before edit, recorded in progress note: `2 failed, 1 passed` — both NEW cases failed as intended, PIN case passed).
- **Step 2 (P3):** `1705 passed, 5 skipped in 12.03s` (baseline `1624 passed, 5 skipped`, 0 failed; `case_library.html` restored).
- **Step 3 (P4):** `393 passed in 80.38s (0:01:20)` (baseline `393 passed`, 0 failed).
- **Step 4 (P5):** `Accuracy Cases: 128/270 passed (47.41%)` (baseline `128/270`; `run_suite.py` exits 1 when accuracy < 100%).
- **Step 5 (R-register):**
  - `RESYNC gaslab-code base=eb497ec51473244c7ca510390bfc7933392ad828 moved 0 changed 0 gone 0 claims re-keyed 0 crosscheck rows 0`
  - `RESYNC comlab-code base=eb497ec51473244c7ca510390bfc7933392ad828 moved 35 changed 0 gone 0 claims re-keyed 19 crosscheck rows 10`
  - `RESYNC rest-code base=eb497ec51473244c7ca510390bfc7933392ad828 moved 0 changed 0 gone 0 claims re-keyed 0 crosscheck rows 0`
- **Step 6 (P6):** `49 passed in 9.49s` (baseline `49 passed`, 0 failed).
- **Step 7 (`git status --porcelain`):**
  ```
   M apps/wired/audit_tasks/codeaudit/candidates_comlab.csv
   M apps/wired/audit_tasks/codeaudit/claims_comlab.csv
   M apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv
   M labs/comlab/registry/integration_shim.py
   M labs/comlab/registry/rules/exhaust_leak.json
   M labs/comlab/registry/rules/lean_condition.json
   M labs/comlab/registry/rules/misfire.json
  ?? apps/wired/audit_tasks/progress_notes/T-AUD-1282.md
  ?? labs/comlab/registry/tests/test_t_aud_1282_lean_code_alone.py
  ```
  (plus this RESULT file written immediately after Step 7).
- **Step 8 (P7):** `210 passed in 29.29s` (baseline `196 passed`, 0 failed).
- **Step 9 (P1):**
  - `shim: C:\4DApp\.agy\T-AUD-1282/labs\comlab\registry\integration_shim.py`
  - `healthy                        NF-001          0.93      banner=success | No fault found: clean combustion`
  - `r1279a                         NF-002          0.96      banner=success | No fault found: clean combustion despite a lean fault code`
  - `r1279b                         OPTIMAL_HEALTH  0.00 ABST banner=info | The readings match no known fault or healthy pattern, but the ECU stored P0174; the car also reports the MIL o`
  - `r1279c                         NF-002          0.96 ABST banner=success | No fault found: clean combustion despite a lean fault code`
  - `r1279d                         LC-001          1.00      banner=warning | Lean mixture from unmetered air`
  - P1 before (from progress note): `r1279b LC-001 1.00 banner=warning | Lean mixture from unmetered air`.
- **Static checks:** `py_compile` rc=0; `ruff check` rc=0 (`All checks passed!`); `ruff check --select S` clean on `integration_shim.py` (3 expected `S101` `assert` hits in `test_t_aud_1282_lean_code_alone.py`); `pyright` 0 errors in edited lines/new test (1 pre-existing error at `integration_shim.py:1414:38`, `reportOperatorIssue`, untouched line).

## Criteria
| # | Criterion | Status | Evidence |
|---|---|---|---|
| 1 | Every Verification step prints the after-state it names. | MET | Steps 1–9 above: P1–P7 all met, 3 `RESYNC` lines with `gone 0`, `git status` scoped to `### Files to touch ###`. |
| 2 | NEW cases of R-test fail on `BASE` and pass after; PIN cases pass on both. | MET | Progress note records `2 failed, 1 passed` on `BASE` (both NEW failed, PIN passed); after: `3 passed in 0.40s`. |
| 3 | Changes touch only paths named in `### Files to touch ###`. | MET | Verified via Step 7 `git status --porcelain`. No commits made per `.go.txt` (Cowork promotes and commits). |

## Decisions the task did not specify
- Reused `_check_dtc_evidence(ev, obs)` inside `_score_rule`'s `_CODE_ALONE_NOT_ENOUGH` guard (`any(_check_dtc_evidence(ev, obs) for ev in rule.dtc_evidence)`) rather than inspecting `obs.dtcs` directly, so `permanent_dtcs` and rule-specific `dtc_evidence` rows are handled uniformly.
- Per `.go.txt`, skipped `git commit` / `git branch` / `git log` paste (Cowork promotes `agy/T-AUD-1282` into `audit-T-AUD-fixes-20261211`).
- Per `.go.txt`, ran checks via PowerShell 5.1 with explicit `PYTHONPATH` instead of Git Bash `bash.exe -lc`.

## Pre-existing changes preserved
None (worktree started clean at `eb497ec5` except for the resumed task's own edits).

## Rollback
Cowork may discard the uncommitted worktree changes with `git restore` on the 7 modified paths and delete the 3 untracked files (`test_t_aud_1282_lean_code_alone.py`, `T-AUD-1282.md`, `RESULT_T-AUD-1282.md`).

## Remaining risks or uncertainties
- `r1279a` still outputs `NF-002 0.96 banner=success` as required by P1, though its `ABST` flag cleared compared to the `BASE` run (`r1279a NF-002 0.96 ABST banner=success`), likely because `LC-001`/`EL-001`/`MF-002` no longer compete on code alone. `NF-002` is out of scope for this row and is scheduled for retirement by T-AUD-1264.
- Pre-existing pyright error at `labs/comlab/registry/integration_shim.py:1414:38` (`reportOperatorIssue`) is outside the edited lines and untouched.
- Initial session end timestamp/context percentage were not recorded in the resumed progress note (`ABSENT`).
