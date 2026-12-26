# Result

## Status
completed

## Summary
Deleted the dead `labs/gaslab/gaslab/ranking.py` module and the four unit test files dedicated to it (20 tests), removed the ``ranking._raw_score`` docstring clause from `_specificity` in `labs/gaslab/gaslab/rule_engine.py` (single line change), resynced `gaslab-code` dropping 20 gone candidates and 13 claims (`GK0035`-`GK0047`), dropped those 13 rows from `crosscheck_gaslab.csv`, and rebuilt `FACTS.csv` and `FACT_MEMBERS.csv`. All Verification steps 1-9 passed with exact pinned values.

## Files changed
- Deleted (` D`):
  - `labs/gaslab/gaslab/ranking.py`
  - `labs/gaslab/tests/unit/test_classify_top3.py`
  - `labs/gaslab/tests/unit/test_rank_candidates.py`
  - `labs/gaslab/tests/unit/test_t_aud_673_d13_timing_specific.py`
  - `labs/gaslab/tests/unit/test_t_aud_673_d14_catch_all_last.py`
- Modified (` M`):
  - `labs/gaslab/gaslab/rule_engine.py` (line 31 docstring only)
  - `apps/wired/audit_tasks/codeaudit/candidates_gaslab.csv` (by Step 6)
  - `apps/wired/audit_tasks/codeaudit/claims_gaslab.csv` (by Step 6)
  - `apps/wired/audit_tasks/codeaudit/crosscheck_gaslab.csv` (by Step 6)
  - `labs/gaslab/audit_tasks/wikiaudit/FACTS.csv` (by Step 6)
  - `labs/gaslab/audit_tasks/wikiaudit/FACT_MEMBERS.csv` (by Step 6)
- Created (`??`):
  - `apps/wired/audit_tasks/progress_notes/T-AUD-1287.md`
  - `apps/wired/audit_tasks/results/RESULT_T-AUD-1287.md`

## Commands executed
- First action: `git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD`, `git rev-parse HEAD`, preconditions existence loop, Python import path check with `PYTHONPATH` set to worktree `labs/gaslab`, `labs/comlab`, `labs/obdlab`, `apps/wired`, `apps/ui`.
- Base Verification steps 1, 2, 5, 7 and `pytest --collect-only` on the 4 deleted test files.
- R1 file deletion via `Remove-Item` (no git commands, per lane rule).
- R2 single-line edit to `labs/gaslab/gaslab/rule_engine.py`.
- Verification steps 1-9 via plain PowerShell and `C:/4DApp/.venv/Scripts/python.exe` with `PYTHONDONTWRITEBYTECODE=1` and worktree `PYTHONPATH` (no `bash.exe -lc`, no commits).
- `git diff labs/gaslab/gaslab/rule_engine.py` and elapsed time computation (`2026-12-26T08:38:09Z` to `2026-12-26T08:40:52Z`, `2.73` min).

## Validation evidence
- **BASE:** `e0b2c51a` (`e0b2c51a4f9b62b336d00f56297bb5f38b1e897e`)
- **Import check:**
  - `C:\4DApp\.agy\T-AUD-1287\labs\gaslab\gaslab\__init__.py`
  - `C:\4DApp\.agy\T-AUD-1287\labs\comlab\comlab\__init__.py`
  - `C:\4DApp\.agy\T-AUD-1287\labs\obdlab\obdlab\__init__.py`
- **Baseline before edits:**
  - Step 1 (BASE):
    - `labs/gaslab/gaslab/ranking.py`
    - `labs/gaslab/tests/unit/test_classify_top3.py`
    - `labs/gaslab/tests/unit/test_rank_candidates.py`
    - `labs/gaslab/tests/unit/test_t_aud_673_d13_timing_specific.py`
    - `labs/gaslab/tests/unit/test_t_aud_673_d14_catch_all_last.py`
  - Step 2 (BASE): `743 passed, 1 skipped, 5 deselected in 30.44s` (`B=743`)
  - 4 deleted files collected: `20 tests collected in 0.43s`
  - Step 5 (BASE): `31:    Raw sum across units, so the ppm gases dominate. ``ranking._raw_score`` reads it;`
  - Step 7 (BASE): `claims_gaslab.csv 13`, `crosscheck_gaslab.csv 13`
- **After edits:**
  - Step 1: (no lines printed)
  - Step 2: `723 passed, 1 skipped, 5 deselected in 36.78s` (`743 - 20 = 723`)
  - Step 3: `393 passed in 77.18s (0:01:17)`
  - Step 4: `210 passed in 27.05s`
  - Step 5: (no lines printed)
  - Step 6:
    - `GONE K0056 labs/gaslab/gaslab/ranking.py:165`
    - `GONE K0057 labs/gaslab/gaslab/ranking.py:209`
    - `GONE K0058 labs/gaslab/gaslab/ranking.py:250`
    - `DROPPED candidates K0039 K0040 K0041 K0042 K0043 K0044 K0045 K0046 K0047 K0048 K0049 K0050 K0051 K0052 K0053 K0054 K0055 K0056 K0057 K0058 claims GK0035 GK0036 GK0037 GK0038 GK0039 GK0040 GK0041 GK0042 GK0043 GK0044 GK0045 GK0046 GK0047`
    - `RESYNC gaslab-code base=e0b2c51a4f9b62b336d00f56297bb5f38b1e897e moved 0 changed 0 gone 20 claims re-keyed 0 crosscheck rows 0`
    - `dropped 13`
    - `wrote FACTS.csv and FACT_MEMBERS.csv`
    - `OK facts: 2217 facts, 4001 claims; domain code claims 964 each in one fact; status CONFIRMED 597, DESIGN_PARAMETER 810, PARTLY 810`
  - Step 7: `0 0`
  - Step 8: `49 passed in 9.49s`
  - Step 9 (`git status --porcelain`, captured before writing this RESULT file):
    ```
     M apps/wired/audit_tasks/codeaudit/candidates_gaslab.csv
     M apps/wired/audit_tasks/codeaudit/claims_gaslab.csv
     M apps/wired/audit_tasks/codeaudit/crosscheck_gaslab.csv
     M labs/gaslab/audit_tasks/wikiaudit/FACTS.csv
     M labs/gaslab/audit_tasks/wikiaudit/FACT_MEMBERS.csv
     D labs/gaslab/gaslab/ranking.py
     M labs/gaslab/gaslab/rule_engine.py
     D labs/gaslab/tests/unit/test_classify_top3.py
     D labs/gaslab/tests/unit/test_rank_candidates.py
     D labs/gaslab/tests/unit/test_t_aud_673_d13_timing_specific.py
     D labs/gaslab/tests/unit/test_t_aud_673_d14_catch_all_last.py
    ?? apps/wired/audit_tasks/progress_notes/T-AUD-1287.md
    ```

(Git branch/log paste skipped per `T-AUD-1287.go.txt` lane rule; Cowork commits and promotes.)

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Step 1 prints no line after deleting the 5 R1 files (base printed the 5 files only; P1). |
| 2 | MET | Step 2: `723 passed, 1 skipped, 5 deselected in 36.78s` (`B=743`, 20 deleted cases; P2). Step 3: `393 passed in 77.18s (0:01:17)`. Step 4: `210 passed in 27.05s` (P3). |
| 3 | MET | Step 7: `0 0` (P4). Step 8: `49 passed in 9.49s` (P5). |
| 4 | MET | Step 9 (`git status --porcelain`) lists only paths named in `### Files to touch ###` (plus this RESULT file written immediately after Step 9). |

## Decisions the task did not specify
- Removed the preceding space along with `` ``ranking._raw_score`` reads it;`` on line 31 of `labs/gaslab/gaslab/rule_engine.py` so the line has no trailing whitespace (`    Raw sum across units, so the ppm gases dominate.`).
- Ran Verification steps in plain PowerShell and `C:/4DApp/.venv/Scripts/python.exe` instead of Git Bash to obey the `T-AUD-1287.go.txt` stall guard.

## Pre-existing changes preserved
None; `git status --porcelain` was empty on `BASE` (`e0b2c51a`).

## Rollback
Restore the 5 deleted files and revert the 6 modified files from `e0b2c51a`, and remove the 2 untracked note/result files.

## Remaining risks or uncertainties
- Docs referencing `ranking.py` / `classify_top3` and the `gaslab-docs` register remain for T-AUD-1288 (explicitly out of scope here).
- No git commit was made in this worktree; Cowork stages the deletes, modifications, note, and result during promote.
