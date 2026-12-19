# Result

## Status
completed

## Summary
- **R1:** In `labs/gaslab/gaslab/resolution.py::apply_differentiators`, inserted the 3-line idle-only guard directly before `# Catalyst dual-idle weak-vs-dead logic (Rule 7.6)` so that when `reading_high` is `None` or `INVALID` and `"RICH_MIXTURE"` is in `survivors`, `"CAM_TIMING_RETARDED_MAP"` is removed from `survivors`. No other production lines were changed.
- **R2:** Added `labs/gaslab/tests/unit/test_t_aud_996_cam_map_idle_only.py` with 3 tests: two parametrized R2(a) idle-only overlap cases asserting `classify(...)[0] == RICH_MIXTURE`, `rank_candidates(...)[0].signature == RICH_MIXTURE`, and `CAM_TIMING_RETARDED_MAP` absent from ranked signatures; and one R2(b) case reusing the reading pair from `test_rule_engine.py::test_cam_map_fallback_needs_partial_normalisation` to confirm the 2500 RPM cam-MAP route still holds.
- **R3:** Ran `apps/wired/v7/run_suite.py` before and after; score is unchanged (`Accuracy Cases: 120/274 passed (43.80%)`).

## Files changed
- `labs/gaslab/gaslab/resolution.py` (modified: R1 only)
- `labs/gaslab/tests/unit/test_t_aud_996_cam_map_idle_only.py` (created)
- `apps/wired/audit_tasks/progress_notes/T-AUD-996.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-996.md` (created)

## Commands executed
- Baseline checks (`git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD`, anchor counts, preconditions, `gaslab.__file__` import check).
- Baseline Verification steps 3 and 4 on `BASE` (`87cd2018`).
- Red gate: `pytest -p no:cacheprovider -v tests/unit/test_t_aud_996_cam_map_idle_only.py` on `BASE`.
- Static checks: `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`.
- After Verification steps 1–5.

## Validation evidence
- Step 1 (`T-AUD-996` count in `resolution.py`): base `0`; after `1`.
- Step 2 (`test_t_aud_996_cam_map_idle_only.py` + `test_rule_engine.py`): after `126 passed in 1.05s` (no `failed`).
- Step 3 (full `labs/gaslab` suite): base `665 passed, 1 skipped, 4 deselected in 32.25s`; after `668 passed, 1 skipped, 4 deselected in 32.08s` (no `failed` or `error`).
- Step 4 (`apps/wired/v7/run_suite.py` `Accuracy Cases:`):
  - Before (`BASE`): `Accuracy Cases: 120/274 passed (43.80%)`
  - After: `Accuracy Cases: 120/274 passed (43.80%)`
- Red gate / mutant (deleting R1 lines = `BASE`): both R2(a) parametrized cases failed (`CAM_TIMING_RETARDED_MAP != RICH_MIXTURE`); R2(b) passed.
- Static checks: `py_compile` exit 0, `ruff check` passed, `ruff check --select S` on `resolution.py` passed, `pyright` 0 errors.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | Verification steps 1–4 match expected after-state (`1`, `126 passed`, `668 passed, 1 skipped, 4 deselected`, `Accuracy Cases: 120/274 passed (43.80%)`); step 5 `git status --porcelain` shows only the 4 files in `Files to touch` |
| 2 | MET | On `BASE`, both R2(a) cases failed (`CAM_TIMING_RETARDED_MAP` vs `RICH_MIXTURE`) and R2(b) passed; after R1, all 3 pass |
| 3 | MET | Only the 4 paths in `### Files to touch ###` were modified/created (uncommitted in agy worktree per lane rules for Cowork promotion) |

## Decisions the task did not specify
- Reused `test_cam_map_fallback_needs_partial_normalisation` (lines 1574–1594 of `test_rule_engine.py`) for R2(b) rather than `test_cam_timing_retarded_map_partially_normalises` (lines 999–1017, Euro 2), because it uses the exact `_dna()` defaults specified in R2.

## Pre-existing changes preserved
None existed; the worktree started clean at `87cd2018`.

## Rollback
In this worktree, restore `labs/gaslab/gaslab/resolution.py` and remove the three new files (no commits were created per lane rules).

## Remaining risks or uncertainties
None for this scope; other cam pairs are out of scope (T-AUD-997).

Codex second review: APPROVE (`recheck/codex/T-AUD-996_review.md`). Cowork re-ran in the worktree: gaslab 668/1/4, v7 120/274.
