# Result

## Status
completed

## Summary
Removed all `gaslab.ranking` (`rank_candidates`, `classify_top3`) imports, assertions, docstrings, and ranking-only test functions from the 10 GASLab unit test files assigned to T-AUD-1286 (slice 2 of 4 of T-AUD-1119), while keeping every `classify()` assertion and expected value intact (R1–R4).

Two ranking-only test functions with no expected `classify()` value were deleted (`D = 13` cases total):
- `labs/gaslab/tests/unit/test_t_aud_988_gdi_carbon.py::test_f_rank_candidates_agrees_with_classify` (8 cases)
- `labs/gaslab/tests/unit/test_t_aud_989_ring_route.py::test_h_rank_candidates_agrees_with_classify` (5 cases)

The GASLab suite moved from `761 passed, 1 skipped, 5 deselected` (`BASE` `95872e5a`) to `748 passed, 1 skipped, 5 deselected` (`761 - 13 = 748`).

## Files changed
Modified:
- `labs/gaslab/tests/unit/test_t_aud_973_upstream_exhaust_leak.py` (removed `gaslab.ranking` import and `ranked`/`top3` assertions; kept `classify()` assertions)
- `labs/gaslab/tests/unit/test_t_aud_974_misfire_pair.py` (removed `gaslab.ranking` import, `ranked` assertion, and `rank_candidates()` docstring mention; kept `classify()` assertions)
- `labs/gaslab/tests/unit/test_t_aud_982_egr_co_gate.py` (removed `gaslab.ranking` import, `if rank_equal:` ranking assert, and unused 5th tuple flag from `_CASES`; kept all `classify()` assertions)
- `labs/gaslab/tests/unit/test_t_aud_983_rank_trim.py` (removed `gaslab.ranking` import, `ranked`/`families` assertions, and ranking docstring mentions; kept all `classify()` assertions)
- `labs/gaslab/tests/unit/test_t_aud_988_gdi_carbon.py` (removed `gaslab.ranking` import, `_PARITY_CASES`, and `test_f_rank_candidates_agrees_with_classify` — 8 cases deleted)
- `labs/gaslab/tests/unit/test_t_aud_989_ring_route.py` (removed `gaslab.ranking` import and `test_h_rank_candidates_agrees_with_classify` — 5 cases deleted)
- `labs/gaslab/tests/unit/test_t_aud_990_cam_maf_advanced_separation.py` (removed `gaslab.ranking` import, `ranked` assertion, and intermediate `_EXPECTED` dict; kept `_EXPECTED_CLASSIFY` and all `classify()` assertions)
- `labs/gaslab/tests/unit/test_t_aud_991_ranking_trim_parity.py` (removed `gaslab.ranking` import, `ranked`/`dropped` assertions, and ranking docstring mentions; kept `classify()` and `if _PAIR <= set(resolved): assert signature.value in _PAIR`)
- `labs/gaslab/tests/unit/test_t_aud_994_worn_pair_idle_only.py` (removed `gaslab.ranking` import and `ranked`/`ranked_sigs` assertions; kept `classify()` assertions)
- `labs/gaslab/tests/unit/test_t_aud_996_cam_map_idle_only.py` (removed `gaslab.ranking` import and `ranked`/`ranked_sigs` assertions; kept `classify()` assertions)

Created:
- `apps/wired/audit_tasks/progress_notes/T-AUD-1286.md`
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1286.md`

## Commands executed
- First action & preconditions (PowerShell): `git status --porcelain`, `git branch --show-current` (`agy/T-AUD-1286`), `git rev-parse --short HEAD` (`95872e5a`), precondition file existence checks (`checked`), UTC clock start (`2026-12-26T08:28:36Z`).
- Import check: `C:/4DApp/.venv/Scripts/python.exe -c "import gaslab; print(gaslab.__file__)"` with `PYTHONPATH` pointing to worktree `labs/gaslab`, `labs/comlab`, `labs/obdlab`, `apps/wired`, `apps/ui`.
- Baseline Step 1 (`Select-String -Path $F -Pattern "gaslab\.ranking|rank_candidates|classify_top3"`) and Step 2 (`Push-Location labs/gaslab; pytest -p no:cacheprovider -q`).
- Cross-import check: `Select-String` across `labs/gaslab/tests/**/*.py` for `test_t_aud_(973|974|982|983|988|989|990|991|994|996)` (no matches).
- Verification Steps 1–4 (PowerShell, `PYTHONDONTWRITEBYTECODE=1`, worktree `PYTHONPATH`):
  1. `Select-String -Path $F -Pattern "gaslab\.ranking|rank_candidates|classify_top3"`
  2. `Push-Location labs/gaslab; C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q`
  3. `C:/4DApp/.venv-loop/Scripts/ruff.exe check --select F401,F811,F841 $F`
  4. `git status --porcelain`
- UTC clock end: `2026-12-26T08:30:31Z`.

(Git branch/log paste skipped per lane override; no commit, push, switch, or checkout performed.)

## Validation evidence
- Import check: `C:\4DApp\.agy\T-AUD-1286\labs\gaslab\gaslab\__init__.py`
- Baseline Step 1: matches found in all 10 files (30 matching lines total).
- Baseline Step 2: `761 passed, 1 skipped, 5 deselected in 34.72s` (exit 0).
- After Step 1: `(no matches)` (P1).
- After Step 2: `748 passed, 1 skipped, 5 deselected in 30.64s` (exit 0; `B - D = 761 - 13 = 748`, P2).
- After Step 3: `All checks passed!` (exit 0).
- After Step 4 (`git status --porcelain`):
  ```
   M labs/gaslab/tests/unit/test_t_aud_973_upstream_exhaust_leak.py
   M labs/gaslab/tests/unit/test_t_aud_974_misfire_pair.py
   M labs/gaslab/tests/unit/test_t_aud_982_egr_co_gate.py
   M labs/gaslab/tests/unit/test_t_aud_983_rank_trim.py
   M labs/gaslab/tests/unit/test_t_aud_988_gdi_carbon.py
   M labs/gaslab/tests/unit/test_t_aud_989_ring_route.py
   M labs/gaslab/tests/unit/test_t_aud_990_cam_maf_advanced_separation.py
   M labs/gaslab/tests/unit/test_t_aud_991_ranking_trim_parity.py
   M labs/gaslab/tests/unit/test_t_aud_994_worn_pair_idle_only.py
   M labs/gaslab/tests/unit/test_t_aud_996_cam_map_idle_only.py
  ?? apps/wired/audit_tasks/progress_notes/T-AUD-1286.md
  ```
  (plus this file `apps/wired/audit_tasks/results/RESULT_T-AUD-1286.md`).

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Verification step 1 prints no match (P1); on `BASE` all 10 files matched. |
| 2 | MET | Verification step 2 prints `748 passed, 1 skipped, 5 deselected in 30.64s` (`B = 761`, `D = 13`, `B - D = 748`, no `failed`/`error`, P2). |
| 3 | MET | Verification step 3 prints `All checks passed!` (exit 0). |
| 4 | MET | Verification step 4 lists only the 10 modified test files, the progress note, and this RESULT file. |

## Decisions the task did not specify
- Kept `labs/gaslab/tests/unit/test_t_aud_991_ranking_trim_parity.py::test_ranked_first_matches_classify` (24 cases) because it asserts `signature.value in _PAIR` on `classify()` output when both pair members survive `_resolve_candidates(...)`. `_PAIR` is a named expected set for `classify()`, so R2 and R4 require keeping the function and dropping only the `rank_candidates` / `ranked` / `dropped` checks.
- Removed the unused 5th tuple element (`rank_equal`) from `_CASES` in `test_t_aud_982_egr_co_gate.py`, unused `_PARITY_CASES` in `test_t_aud_988_gdi_carbon.py`, and unused `_EXPECTED` in `test_t_aud_990_cam_maf_advanced_separation.py` (defining `_EXPECTED_CLASSIFY` directly).
- Kept function names unchanged in retained tests to avoid unnecessary churn (none match the Step 1 grep pattern).

## Pre-existing changes preserved
None (`git status --porcelain` was clean on `BASE` `95872e5a`).

## Rollback
No commits were made in this worktree. To revert all changes:
```powershell
git restore labs/gaslab/tests/unit/test_t_aud_973_upstream_exhaust_leak.py labs/gaslab/tests/unit/test_t_aud_974_misfire_pair.py labs/gaslab/tests/unit/test_t_aud_982_egr_co_gate.py labs/gaslab/tests/unit/test_t_aud_983_rank_trim.py labs/gaslab/tests/unit/test_t_aud_988_gdi_carbon.py labs/gaslab/tests/unit/test_t_aud_989_ring_route.py labs/gaslab/tests/unit/test_t_aud_990_cam_maf_advanced_separation.py labs/gaslab/tests/unit/test_t_aud_991_ranking_trim_parity.py labs/gaslab/tests/unit/test_t_aud_994_worn_pair_idle_only.py labs/gaslab/tests/unit/test_t_aud_996_cam_map_idle_only.py
Remove-Item apps/wired/audit_tasks/progress_notes/T-AUD-1286.md, apps/wired/audit_tasks/results/RESULT_T-AUD-1286.md
```

## Remaining risks or uncertainties
- `test_t_aud_983_rank_trim.py` and `test_t_aud_991_ranking_trim_parity.py` retain filenames referencing ranking for history/traceability; renaming was out of scope.
- `test_t_aud_991_ranking_trim_parity.py::test_ranked_first_matches_classify` was kept for its `classify()` check against `_PAIR`; if the architect instead wanted `test_t_aud_991_ranking_trim_parity.py` deleted wholesale, the diff is isolated to that single file (`D` would rise from 13 to 37).
- `test_t_aud_973_upstream_exhaust_leak.py::test_r4a_upstream_leak_with_positive_trim` dropped its `top3[0][0] == "exhaust_leak"` check along with `rank_candidates`, keeping the `classify()` check for `EXHAUST_AIR_LEAK_UPSTREAM` and `SampleValidity.VALID`.
- Other ranking test files remain for T-AUD-1285 / T-AUD-1287 / T-AUD-1288 as scoped.
