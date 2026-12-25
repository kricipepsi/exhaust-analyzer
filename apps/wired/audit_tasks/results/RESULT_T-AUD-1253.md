# Result

## Status
completed

## Summary
Added optional `display_name: str | None` (length 1–80, rejecting task IDs and SCREAMING_SNAKE internal state tokens) to `Rule` in `labs/comlab/registry/schema_v2.py`, and updated `labs/comlab/registry/integration_shim.py::_translate_to_output` so a winning rule's `fault_name`, `display_headline` (`[:140]`), and `ui_diagnostic_string` (`[:140]`) use `rule.display_name or rule.description` while `mechanical_failure_mode` always keeps `rule.description[:280]`. Copied the R3 test verbatim, resynced the code audit registers, appended the `K3875`/`CK1695` rows for the new `display_name` length line, and rebuilt `FACTS.csv` and `FACT_MEMBERS.csv`. Every Verification step passed with its pinned value. No git commit was made (Cowork promotes from worktree branch `agy/T-AUD-1253`).

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-25T17:29:11Z | 2026-12-25T17:31:44Z | 2.5 | ABSENT |

## Files changed
- `labs/comlab/registry/schema_v2.py` (MODIFY)
- `labs/comlab/registry/integration_shim.py` (MODIFY)
- `labs/comlab/registry/tests/test_t_aud_1253_display_name.py` (CREATE)
- `apps/wired/audit_tasks/codeaudit/candidates_comlab.csv` (MODIFY: steps 5 and 6)
- `apps/wired/audit_tasks/codeaudit/claims_comlab.csv` (MODIFY: steps 5 and 6)
- `apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv` (MODIFY: steps 5 and 6)
- `labs/gaslab/audit_tasks/wikiaudit/FACTS.csv` (MODIFY: step 6)
- `labs/gaslab/audit_tasks/wikiaudit/FACT_MEMBERS.csv` (MODIFY: step 6)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1253.md` (CREATE)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1253.md` (CREATE)

## Commands executed
- Baseline/preconditions: `git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD`, `git rev-parse HEAD`, precondition file checks, import origin check (`wired`, `gaslab`, `registry`).
- Red gate: copied `C:/4DApp/recheck/scratch/sim1253/test_t_aud_1253_display_name.py` to `labs/comlab/registry/tests/test_t_aud_1253_display_name.py`; ran `pytest -p no:cacheprovider -q registry/tests/test_t_aud_1253_display_name.py`.
- Verification step 1: `pytest -p no:cacheprovider -q registry/tests/test_t_aud_1253_display_name.py` (in `labs/comlab`).
- Static checks: `py_compile`, `ruff check`, `ruff check --select S`, `pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on the 3 `.py` files.
- Verification step 2: `pytest -p no:cacheprovider -q` (in `labs/comlab`) + `git restore labs/comlab/registry/docs/case_library.html`.
- Verification step 3: `pytest -p no:cacheprovider -q` (in `apps/wired`).
- Verification step 4: `v7/run_suite.py` filtered for `Accuracy Cases` (in `apps/wired`).
- Verification step 5: `resync_register.py --register <r> --base cb6c7ff28802a542bf91e31220be7e06ab8b8008 --apply` for `gaslab-code`, `comlab-code`, `rest-code` (with `-I`).
- Verification step 6: `register_rows_1253.py C:/4DApp/.agy/T-AUD-1253` (with `-I`), then `facts.py build` (with `-I` in `labs/gaslab/audit_tasks/wikiaudit/facts`, re-run capturing output to confirm exit 0).
- Verification step 7: `pytest -p no:cacheprovider -q apps/wired/audit_tasks/test_t_aud_654_register_sweep.py`.
- Verification step 8: `git status --porcelain`.
- Verification step 9: `pytest -p no:cacheprovider -q tests` (in `apps/ui`).

## Validation evidence
- **Base (`cb6c7ff2`) step 1:** `6 failed, 1 passed in 0.53s` (all 6 NEW failed with Pydantic `extra_forbidden` on `display_name`; PIN passed).
- **Step 1 (after):** `7 passed in 0.58s`
- **Step 2 (`labs/comlab`):** `1569 passed, 5 skipped in 14.66s` (`case_library.html` restored).
- **Step 3 (`apps/wired`):** `393 passed in 96.48s (0:01:36)`
- **Step 4 (`v7/run_suite.py`):** `Accuracy Cases: 132/274 passed (48.18%)`
- **Step 5 (resync):**
  - `RESYNC gaslab-code base=cb6c7ff28802a542bf91e31220be7e06ab8b8008 moved 0 changed 0 gone 0 claims re-keyed 0 crosscheck rows 0`
  - `RESYNC comlab-code base=cb6c7ff28802a542bf91e31220be7e06ab8b8008 moved 11 changed 3 gone 0 claims re-keyed 5 crosscheck rows 2`
  - `RESYNC rest-code base=cb6c7ff28802a542bf91e31220be7e06ab8b8008 moved 0 changed 0 gone 0 claims re-keyed 0 crosscheck rows 0`
- **Step 6 (register rows + facts):**
  - `APPENDED K3875 CK1695 labs/comlab/registry/schema_v2.py:253`
  - `wrote FACTS.csv and FACT_MEMBERS.csv` (exit 0 on clean re-run)
- **Step 7 (register sweep):** `49 passed in 9.73s`
- **Step 8 (`git status --porcelain`):**
  ```text
   M apps/wired/audit_tasks/codeaudit/candidates_comlab.csv
   M apps/wired/audit_tasks/codeaudit/claims_comlab.csv
   M apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv
   M labs/comlab/registry/integration_shim.py
   M labs/comlab/registry/schema_v2.py
   M labs/gaslab/audit_tasks/wikiaudit/FACTS.csv
   M labs/gaslab/audit_tasks/wikiaudit/FACT_MEMBERS.csv
  ?? apps/wired/audit_tasks/progress_notes/T-AUD-1253.md
  ?? labs/comlab/registry/tests/test_t_aud_1253_display_name.py
  ```
  (plus this file `apps/wired/audit_tasks/results/RESULT_T-AUD-1253.md`, written immediately after step 8).
- **Step 9 (`apps/ui`):** `189 passed in 39.36s`
- **Static checks:** `py_compile` exit 0; `ruff check` exit 0 (`All checks passed!`); `ruff check --select S` clean on `schema_v2.py` and `integration_shim.py` (5 S101 `assert` hits in `test_t_aud_1253_display_name.py`); `pyright` 0 errors on `schema_v2.py` and test file, 1 pre-existing error on untouched line `integration_shim.py:1296` (`reportOperatorIssue`).

## Criteria
1. MET — Every Verification step printed its expected after-state (steps 1–9 above; P1–P7 satisfied).
2. MET — All 6 NEW cases in `test_t_aud_1253_display_name.py` failed on `cb6c7ff2` (`6 failed, 1 passed in 0.53s`) and passed after (`7 passed in 0.58s`); the 1 PIN case passed on both.
3. MET — Every modified/created file is in `### Files to touch ###` (verified by `git status --porcelain`).

## Decisions the task did not specify
- Re-ran `facts.py build` capturing stdout into a variable before slicing the first line because PowerShell `Select-Object -First 1` closed stdout early and returned exit code `-1` on the first run; the re-run exited `0` with `wrote FACTS.csv and FACT_MEMBERS.csv`.
- No git commits were created, and git branch/log paste is skipped, per `C:\4DApp\.agy\T-AUD-1253.go.txt` worktree lane rules.

## Pre-existing changes preserved
None — `git status --porcelain` was empty at start. `labs/comlab/registry/docs/case_library.html` was restored after step 2.

## Rollback
From the worktree root: `git restore apps/wired/audit_tasks/codeaudit/candidates_comlab.csv apps/wired/audit_tasks/codeaudit/claims_comlab.csv apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv labs/comlab/registry/integration_shim.py labs/comlab/registry/schema_v2.py labs/gaslab/audit_tasks/wikiaudit/FACTS.csv labs/gaslab/audit_tasks/wikiaudit/FACT_MEMBERS.csv` and remove the three created files (`test_t_aud_1253_display_name.py`, `progress_notes/T-AUD-1253.md`, `results/RESULT_T-AUD-1253.md`).

## Remaining risks or uncertainties
- Pre-existing `pyright` error on untouched line `labs/comlab/registry/integration_shim.py:1296` (`Operator "+" not supported for types "float | None" and "float | None"`).
- No rule YAML currently sets `display_name`; rule names are deferred to T-AUD-1254..1256 as scoped.
