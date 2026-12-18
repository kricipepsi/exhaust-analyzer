# Result

## Status
completed

## Summary
Removed the `_sort_key` re-sort (and unused `_sort_key` helper) in `gaslab.ranking.rank_candidates()` so it returns `ranked` in `rule_engine._candidate_rank` order (matching `classify()`, catch-all last) while preserving `raw_score`, `specificity_inverse`, `_raw_score`, and `_specificity`. On the T-AUD-673 D3 reading (`hc=250, co=0.05, co2=11.0, o2=5.0, nox=100`, D3 DNA), `rank_candidates(...)[0].signature` is now `LEAN_MISFIRE`, matching `classify()`. Added `test_t_aud_930_rank_follows_classify.py` (2 tests) and re-pinned `test_rank_candidates.py::test_ordering_deterministic` under R3 (soft SCOPE finding).

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| precheck + implement + verify | 2026-12-16T22:39:01Z | 2026-12-16T22:41:49Z | 2.8 | ABSENT |

## Files changed
- `labs/gaslab/gaslab/ranking.py` (modified: return `ranked` in `_candidate_rank` order; remove unused `_sort_key`; update docstring)
- `labs/gaslab/tests/unit/test_t_aud_930_rank_follows_classify.py` (created: 2 tests covering the D3 decisive case and `_candidate_rank` ordering guard)
- `labs/gaslab/tests/unit/test_rank_candidates.py` (modified: R3 re-pin of `test_ordering_deterministic` to `_candidate_rank` order; soft SCOPE finding)
- `apps/wired/audit_tasks/progress_notes/T-AUD-930.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-930.md` (created)

## Commands executed
- First action (`git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD`), UTC timestamp, precondition (`Test-Path labs/gaslab/gaslab/ranking.py`), `PYTHONPATH` import check (`gaslab.__file__`).
- Baseline Verification step 1 (`pytest -p no:cacheprovider -q` in `labs/gaslab`).
- Base probe of `classify()` and `rank_candidates()` on the D3 reading.
- Red gate on `BASE` (`pytest -p no:cacheprovider -q tests/unit/test_t_aud_930_rank_follows_classify.py`).
- Static checks: `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`.
- Final Verification steps 1 and 2 (`pytest -p no:cacheprovider -q` in `labs/gaslab`, `git status --porcelain`).

## Validation evidence
- **Baseline (BASE `0541d451`)**: `599 passed, 1 skipped, 4 deselected in 23.19s`.
- **Red gate on BASE**: `2 failed in 0.53s` — `test_d3_rank_candidates_first_is_lean_misfire_and_matches_classify` failed with `AssertionError: assert <ChemicalSignature.LEAN_MIXTURE: 'LEAN_MIXTURE'> == <ChemicalSignature.LEAN_MISFIRE: 'LEAN_MISFIRE'>` (and `test_d3_rank_candidates_follows_candidate_rank_order` failed with the same index-0 mismatch).
- **After fix (Verification step 1)**: `601 passed, 1 skipped, 4 deselected` (`+2 passed`, `0 failed`, `0 error`). The previous decisive failure is gone.
- **Verification step 2 (`git status --porcelain`)**: only the 5 authorised paths for T-AUD-930 (worktree lane; Cowork commits on promotion).
- **Static checks**: `py_compile` exit 0; `ruff check` `All checks passed!`; `ruff check --select S labs/gaslab/gaslab/ranking.py` `All checks passed!`; `pyright` `0 errors, 0 warnings, 0 informations`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Verification step 1: `601 passed, 1 skipped, 4 deselected` (base `599` + 2 new tests, 0 failed/error). Verification step 2: `git status --porcelain` shows only this row's 5 authorised files (no `git commit` per `T-AUD-930.go.txt`). |
| 2 | MET | Red gate on BASE `0541d451`: `test_d3_rank_candidates_first_is_lean_misfire_and_matches_classify` failed with `AssertionError: assert <ChemicalSignature.LEAN_MIXTURE: 'LEAN_MIXTURE'> == <ChemicalSignature.LEAN_MISFIRE: 'LEAN_MISFIRE'>`. |
| 3 | MET | Modified/created files are strictly the paths authorised in `### Files to touch ###` (`ranking.py`, `test_t_aud_930_rank_follows_classify.py`, R3 re-pin `test_rank_candidates.py`, progress note, RESULT). |

## Decisions the task did not specify
- Removed `_sort_key` from `labs/gaslab/gaslab/ranking.py` after verifying it had no other references (explicitly permitted by `### Files to touch ###`).
- Re-pinned `labs/gaslab/tests/unit/test_rank_candidates.py::test_ordering_deterministic` to `_candidate_rank` order as directed by R1 even though it happened to pass on `_reading()` by coincidence, so the test asserts the actual invariant rather than the removed raw-score sort.
- Per `T-AUD-930.go.txt` lane rules, no git commits were created and the git branch/log paste is omitted; Cowork promotes and commits from the `agy/T-AUD-930` worktree.

## Pre-existing changes preserved
None existed: `git status --porcelain` was empty at First action.

## Rollback
In this worktree before promotion: `git restore labs/gaslab/gaslab/ranking.py labs/gaslab/tests/unit/test_rank_candidates.py` and remove the 3 untracked files (`test_t_aud_930_rank_follows_classify.py`, `T-AUD-930.md`, `RESULT_T-AUD-930.md`). After Cowork promotion, revert the promoted commit(s) on `audit-T-AUD-fixes-20261211`.

## Remaining risks or uncertainties
None. No production code imports `gaslab.ranking` (`labs/gaslab/docs/DLD_GASLab.md:70`), and `classify_top3()` consumes `rank_candidates()`'s `raw_score` and `specificity_inverse` fields which are unchanged.

## Cowork review note (2026-12-17)
- Second review (Opus 5.5, read-only claude -p): APPROVE, recheck/codex/T-AUD-930_review.md (classify_top3 is order-independent; ties keep ontology order).
- R3 re-pin of test_rank_candidates.py::test_ordering_deterministic is its own commit (soft SCOPE). Cowork ran the new tests on 0541d451: the decisive test fails (LEAN_MIXTURE ranked first).
