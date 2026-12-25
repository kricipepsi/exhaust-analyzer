# Result

## Status
completed

## Summary
Updated `labs/comlab/registry/integration_shim.py::_check_dtc_evidence` so permanent DTCs (`obs.permanent_dtcs`) count alongside confirmed DTCs (`obs.dtcs`) for all four strategies (`any_match`, `all_match`, `none_present`, `only_codes`), keeping `pending_dtcs` excluded. Updated `_check_dtc_evidence`'s docstring per R2 without changing line count (so `comlab-code` register lines remain unshifted). Copied the 8-case R3 test suite verbatim to `apps/wired/tests/test_t_aud_1186_permanent_dtc_evidence.py`. No commit was made per lane rules in `T-AUD-1186.go.txt` (Cowork promotes and commits).

## Files changed
- `labs/comlab/registry/integration_shim.py` (modified: R2 in `_check_dtc_evidence`, +6/-6 lines, 0 net line delta)
- `apps/wired/tests/test_t_aud_1186_permanent_dtc_evidence.py` (created: verbatim copy of `C:/4DApp/recheck/scratch/sim1186/test_t_aud_1186_permanent_dtc_evidence.py`)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1186.md` (created: readiness challenge, `VERIFICATION GATE`, `CODE REVIEW`, `## Time`)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1186.md` (created: this file)

## Commands executed
- Preconditions and baseline: `git status --porcelain`, `git branch --show-current` (`agy/T-AUD-1186`), `git rev-parse HEAD` (`af18ba5b4222a89082cdf97d05bc5d6875e18572`), precondition file existence checks (`checked`).
- R3 base run: copied `test_t_aud_1186_permanent_dtc_evidence.py`, verified `wired` and `registry` import from `C:\4DApp\.agy\T-AUD-1186\...`, ran pytest on base (`5 failed, 3 passed in 0.47s`).
- Inner loop: `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on both `.py` files.
- Verification steps 1–6 and 8 (with `PYTHONPATH` set to the 9 worktree dirs, `PYTHONDONTWRITEBYTECODE=1`, `C:/4DApp/.venv/Scripts/python.exe`).
- Verification step 7 (`git status --porcelain`) run immediately after creating this file (output returned in final reply).

## Validation evidence
- Base R3 (before R2): `5 failed, 3 passed in 0.47s` (5 NEW failed, 3 PIN passed).
- Inner loop:
  - `py_compile`: exit `0`.
  - `py -m ruff check`: `All checks passed!`, exit `0`.
  - `py -m ruff check --select S`: 0 findings on `integration_shim.py`; 5 `S101` assert warnings in verbatim R3 test file.
  - `py -m pyright`: 0 errors on edited lines; 2 pre-existing/verbatim errors (`integration_shim.py:1296:38` `reportOperatorIssue`; verbatim R3 test line `38:70` `strategy: str`).
- Step 1 (R3 after R2): `8 passed in 1.78s` (exit `0`).
- Step 2 (`labs/comlab` pytest + `git restore labs/comlab/registry/docs/case_library.html`): `1566 passed, 5 skipped in 34.05s` (exit `0`; matches P1).
- Step 3 (`apps/wired` pytest): `385 passed in 117.25s (0:01:57)` (exit `0`; matches P2 after).
- Step 4 (`apps/wired/v7/run_suite.py`): `Accuracy Cases: 132/274 passed (48.18%)` (exit `0`; matches P3).
- Step 5 (`resync_register.py --register comlab-code --base af18ba5b4222a89082cdf97d05bc5d6875e18572`): `RESYNC comlab-code base=af18ba5b4222a89082cdf97d05bc5d6875e18572 moved 0 changed 0 gone 0 claims re-keyed 0 crosscheck rows 0 (dry run)` (exit `0`).
- Step 6 (`apps/wired/audit_tasks/test_t_aud_654_register_sweep.py`): `49 passed in 31.21s` (exit `0`; matches P4).
- Step 8 (`apps/ui` pytest `tests`): `193 passed in 60.03s (0:01:00)` (exit `0`; matches P5).

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Verification steps 1–6 and 8 printed the exact expected after-states (P1–P5, `8 passed`, `RESYNC comlab-code ... moved 0 changed 0 gone 0`); step 7 checked right after writing this file (only the 4 files in `### Files to touch ###`). |
| 2 | MET | Base R3 run gave `5 failed, 3 passed in 0.47s` (all 5 NEW failed, all 3 PIN passed); after R2, step 1 gave `8 passed in 1.78s`. |
| 3 | MET | No commits made per `T-AUD-1186.go.txt` lane rule; only the 4 paths in `### Files to touch ###` were modified/created. |

## Decisions the task did not specify
- Removed RST backticks around `the confirmed or permanent codes` in `_check_dtc_evidence`'s docstring because it replaces the identifier `` ``obs.dtcs`` `` with prose while preserving the exact line count.
- Kept the verbatim R3 test file unchanged despite `ruff --select S` (`S101`) and `pyright` (`strategy: str`) warnings, because R3 requires a verbatim copy.
- Worktree `HEAD` is `af18ba5b` (newer than `0722389f` cited in Pinned values); all P1–P5 counts matched identically on `af18ba5b`.

## Pre-existing changes preserved
None (`git status --porcelain` was clean at start). `labs/comlab/registry/docs/case_library.html` rewritten by `test_render_case_library.py` during step 2 was restored with `git restore`.

## Rollback
```bash
git restore labs/comlab/registry/integration_shim.py
Remove-Item apps/wired/tests/test_t_aud_1186_permanent_dtc_evidence.py, apps/wired/audit_tasks/progress_notes/T-AUD-1186.md, apps/wired/audit_tasks/results/RESULT_T-AUD-1186.md
```

## Remaining risks or uncertainties
None for R2/R3 scope. Pre-existing `pyright` error at `labs/comlab/registry/integration_shim.py:1296` (`reportOperatorIssue`) is outside this task's edit and was left untouched.
