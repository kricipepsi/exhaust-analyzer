# Result

## Status
completed

## Summary
Implemented `RpmStateBucket.OFF_TEST_POINT` and the RPM-only bucketing pass in OBDLab so warm readings whose RPM matches no test-point band classify as `OFF_TEST_POINT` (reaching COMLab as `EngineStateBucket.OFF_TEST_POINT`), while readings at a test-point RPM with out-of-band load preserve their RPM test point.

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-07T16:24:20Z | 2026-12-07T16:27:08Z | 2.8 | ABSENT |

## Files changed
- `labs/obdlab/obdlab/schemas/vocabulary.py` (MODIFY — R1)
- `labs/obdlab/obdlab/core/state_bucketing.py` (MODIFY — R2)
- `labs/obdlab/tests/unit/test_state_bucketing.py` (MODIFY — R3a, R3b)
- `labs/obdlab/tests/unit/test_vocabulary.py` (MODIFY — R4)
- `labs/obdlab/wiki/OBDLab_KG_Wiki.md` (MODIFY — R4)
- `labs/obdlab/docs/OBD_VOCABULARY.md` (MODIFY — R4)
- `apps/wired/tests/test_composition.py` (MODIFY — R3c)
- `apps/wired/audit_tasks/progress_notes/T-AUD-194.md` (CREATE)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-194.md` (CREATE)

## Commands executed
- Baseline step 1: `cd labs/obdlab && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$PWD\labs\obdlab" C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q` → `564 passed, 2 skipped in 1.58s`
- Final step 1: `cd labs/obdlab && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$PWD\labs\obdlab" C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q` → `568 passed, 2 skipped in 1.78s`
- Final step 2:
  - `C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q apps/wired/tests` → `195 passed in 10.74s`
  - `cd labs/comlab && C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q tests registry` → `921 passed, 5 skipped in 12.17s`
  - `cd apps/ui && C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q` → `80 passed in 8.11s`
  - `git checkout -- labs/comlab/registry/docs/case_library.html`
- Final step 3: `C:/4DApp/.venv-loop/Scripts/ruff.exe check --no-cache labs/obdlab/obdlab/schemas/vocabulary.py labs/obdlab/obdlab/core/state_bucketing.py labs/obdlab/tests/unit/test_state_bucketing.py labs/obdlab/tests/unit/test_vocabulary.py apps/wired/tests/test_composition.py` → `All checks passed!`
- Mutant runs (m1, m2, m3) against step 1, each reverted after run.

## Validation evidence
- P1 before: `564 passed, 2 skipped`; P1 after: `568 passed, 2 skipped in 1.78s`
- P2 after: `195 passed in 10.74s`
- P3: comlab `921 passed, 5 skipped in 12.17s`; ui `80 passed in 8.11s`
- Ruff: `All checks passed!`

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1 printed `568 passed, 2 skipped in 1.78s` (includes 4 new R3a-b cases and `pid_case_17_ve_idle_collapse`) |
| 2 | MET | Step 2 printed `195 passed in 10.74s`, `921 passed, 5 skipped in 12.17s`, `80 passed in 8.11s` with no `failed` or `error` |
| 3 | MET | Step 3 ruff printed `All checks passed!` |
| 4 | MET | Mutants m1 (`9 failed`), m2 (`3 failed`), m3 (`2 failed`) all failed step 1 and were reverted; node ids recorded in `T-AUD-194.md` |

## Decisions the task did not specify
none

## Pre-existing changes preserved
none

## Rollback
`git restore labs/obdlab/obdlab/schemas/vocabulary.py labs/obdlab/obdlab/core/state_bucketing.py labs/obdlab/tests/unit/test_state_bucketing.py labs/obdlab/tests/unit/test_vocabulary.py labs/obdlab/wiki/OBDLab_KG_Wiki.md labs/obdlab/docs/OBD_VOCABULARY.md apps/wired/tests/test_composition.py` and remove the created note and result files.

## Remaining risks or uncertainties
none
