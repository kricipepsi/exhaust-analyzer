# Result

## Status
completed

## Summary
Added `apps/ui` to `PKGS` and `PYTHONUTF8=1` to the pytest loop in `audit/tools/baseline.sh` (R1), and updated `testpaths` in `apps/wired/pyproject.toml` to `["tests", "v7/tests"]` (R2). No new tests were added (R3). Both `apps/ui/tests` (26 test files) and `apps/wired/v7/tests` (12 test files) now report `collected by baseline: True` in `F-P2-1.py`, `apps/wired` passes 283 tests, and `apps/ui` passes 144 tests.

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement+verify | 2026-12-14T10:02:06Z | 2026-12-14T10:04:09Z | 2.05 | ABSENT |

## Files changed
- `audit/tools/baseline.sh` (modified: added `apps/ui` to `PKGS`; added `PYTHONUTF8=1` to pytest command in loop)
- `apps/wired/pyproject.toml` (modified: `testpaths = ["tests", "v7/tests"]`)
- `apps/wired/audit_tasks/progress_notes/T-AUD-755.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-755.md` (created)

## Commands executed
- Baseline / first action:
  - `git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD`
  - Preconditions check for `audit/tools/baseline.sh`, `apps/wired/pyproject.toml`, `audit/recheck_20261213/probes_P1-P5/F-P2-1.py`
  - `C:/4DApp/.venv/Scripts/python.exe -X utf8 -B audit/recheck_20261213/probes_P1-P5/F-P2-1.py`
- Verification:
  - Step 1: `C:/4DApp/.venv/Scripts/python.exe -X utf8 -B audit/recheck_20261213/probes_P1-P5/F-P2-1.py 2>&1 | Select-String -Pattern 'apps/(ui|wired/v7)/tests'`
  - Step 2: `(cd apps/wired) PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q`
  - Step 3: `(cd apps/ui) PYTHONDONTWRITEBYTECODE=1 PYTHONUTF8=1 C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q`
  - Step 4: `git diff HEAD --stat` and `git status --porcelain`

## Validation evidence
- Baseline (`BASE` `0af4a30d`):
  - `apps/ui/tests: 26 test files; collected by baseline: False`
  - `apps/wired/v7/tests: 12 test files; collected by baseline: False`
- After edits:
  - Step 1 (exit 0):
    - `apps/ui/tests: 26 test files; collected by baseline: True`
    - `apps/wired/v7/tests: 12 test files; collected by baseline: True`
  - Step 2 (exit 0): `283 passed in 37.40s`
  - Step 3 (exit 0): `144 passed in 15.93s`
  - Step 4: `git diff HEAD --stat` lists only `apps/wired/pyproject.toml` and `audit/tools/baseline.sh`; `git status --porcelain` lists only the 4 authorized paths in `### Files to touch ###`.

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Step 1 prints `apps/ui/tests: 26 test files; collected by baseline: True` and `apps/wired/v7/tests: 12 test files; collected by baseline: True` (both were `False` on base). |
| 2 | MET | Step 2 (`apps/wired`) prints `283 passed in 37.40s` (>= 273 passed, exit 0); Step 3 (`apps/ui`) prints `144 passed in 15.93s` (exit 0). |
| 3 | MET | `git diff HEAD --stat` lists only `apps/wired/pyproject.toml` and `audit/tools/baseline.sh`; `git status --porcelain` lists only the 4 paths in `### Files to touch ###`. |

## Decisions the task did not specify
- Left `audit/tools/baseline.sh` line 13 (`python audit/tools/erosion.py $PKGS apps/ui`) untouched because `### Files to touch ###` authorizes modifying only `PKGS` and the pytest line.

## Pre-existing changes preserved
None (working tree was clean at `BASE` `0af4a30d`).

## Rollback
Restore the two modified files and remove the two created docs on the worktree (`git restore audit/tools/baseline.sh apps/wired/pyproject.toml` and remove `apps/wired/audit_tasks/progress_notes/T-AUD-755.md` and `apps/wired/audit_tasks/results/RESULT_T-AUD-755.md`).

## Remaining risks or uncertainties
- Follow-up wish: in `audit/tools/baseline.sh` line 13, `python audit/tools/erosion.py $PKGS apps/ui` now receives `apps/ui` twice (once via `$PKGS` and once explicitly), so `erosion.py` prints the `apps/ui` row twice. Dropping the trailing `apps/ui` from line 13 can be handled in a follow-up row if desired.
