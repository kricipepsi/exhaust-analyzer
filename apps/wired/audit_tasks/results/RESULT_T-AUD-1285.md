# Result

## Status
completed

## Summary
Removed all `gaslab.ranking`, `rank_candidates`, and `classify_top3` imports, calls, assertions, and docstrings/names from the 10 slice-1 GASLab unit test files (T-AUD-1285, slice 1 of 4 of T-AUD-1119), preserving every `classify()` check against expected values and deleting `D = 17` ranking-only test cases. The GASLab suite moved from `761 passed, 1 skipped, 5 deselected` at base `95872e5a` to `744 passed, 1 skipped, 5 deselected` (`761 - 17 = 744`), with Step 1 empty and Step 3 clean (`All checks passed!`).

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | `2026-12-26T08:24:24Z` | `2026-12-26T08:26:54Z` | `2.5` | ABSENT |

## Files changed
Modified (10):
- `labs/gaslab/tests/unit/test_t_aud_1030_pair_resolution.py` (0 deleted; removed import and 4 parity asserts)
- `labs/gaslab/tests/unit/test_t_aud_1042_leak_vs_catalyst_pairs.py` (0 deleted; removed import and 2 parity asserts)
- `labs/gaslab/tests/unit/test_t_aud_1043_trim_split.py` (3 deleted: `rank_candidates` parametrized cases; updated docstring, removed import and branch)
- `labs/gaslab/tests/unit/test_t_aud_1069_ranking_evap_parity.py` (9 deleted: `test_ranked_first_matches_classify`; kept file with stub docstring referencing sibling `classify()` tests)
- `labs/gaslab/tests/unit/test_t_aud_1071_healthy_without_catalyst.py` (0 deleted; removed import, converted 2 asserts in `test_ranking_agrees_with_classify` to `classify()`)
- `labs/gaslab/tests/unit/test_t_aud_1144_closed_loop_proof.py` (0 deleted; removed import, converted `test_ranking_without_proof_is_not_normal` to `classify()`, updated docstring)
- `labs/gaslab/tests/unit/test_t_aud_1240_egr_stuck_closed_not_from_idle.py` (1 deleted: `test_ranking_never_lists_egr_stuck_closed`; removed import)
- `labs/gaslab/tests/unit/test_t_aud_673_d11_rank_step0.py` (3 deleted: `test_step0_matches_classify`; converted `test_no_match_is_unclassified_with_no_family` to `classify()`; removed `pytest` and ranking imports; updated docstring)
- `labs/gaslab/tests/unit/test_t_aud_673_d12_rank_passes_dna.py` (0 deleted; removed import, ranking call/comment/assert; updated docstrings)
- `labs/gaslab/tests/unit/test_t_aud_930_rank_follows_classify.py` (1 deleted: `test_d3_rank_candidates_follows_candidate_rank_order`; removed ranking and `_candidate_rank` imports; kept `classify()` assert in renamed `test_d3_classify_is_lean_misfire`; updated docstrings)

Created (2):
- `apps/wired/audit_tasks/progress_notes/T-AUD-1285.md`
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1285.md`

## Commands executed
1. Baseline git, preconditions, `gaslab.__file__`, Step 1 (`Select-String`), Step 2 (`pytest -p no:cacheprovider -q` from `labs/gaslab` with `PYTHONPATH` set to worktree labs/apps).
2. Per-file baseline count check (`pytest -p no:cacheprovider --collect-only -q` on each of the 10 files).
3. Verification steps 1–4 (`Select-String`, `pytest -p no:cacheprovider -q`, `ruff.exe check --select F401,F811,F841`, `git status --porcelain`).
4. Python timestamp delta computation for `## Time`.

(No git commit, push, switch, or checkout run; Cowork commits/promotes per lane instructions. Git branch/log paste skipped per lane instructions.)

## Validation evidence
- Base (`95872e5a`):
  - `gaslab.__file__`: `C:\4DApp\.agy\T-AUD-1285\labs\gaslab\gaslab\__init__.py`
  - Step 1 (BASE): 42 matching lines across all 10 files
  - Step 2 (BASE): `761 passed, 1 skipped, 5 deselected in 31.10s` (`PYTEST_EXIT=0`)
  - P3 per-file counts: `1030: 5, 1042: 24, 1043: 9, 1069: 9, 1071: 21, 1144: 4, 1240: 3, 673_d11: 4, 673_d12: 1, 930: 2`
- After edits:
  - Step 1: no output (`STEP1_EXIT=1`, 0 matches)
  - Step 2: `744 passed, 1 skipped, 5 deselected in 30.21s` (`STEP2_EXIT=0`; `761 - 17 = 744`)
  - Step 3: `All checks passed!` (`STEP3_EXIT=0`)
  - Step 4: `git status --porcelain` listed only the 10 modified test files and `apps/wired/audit_tasks/progress_notes/T-AUD-1285.md` (before creating this RESULT file).

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Step 1 printed nothing (`STEP1_EXIT=1`, 0 matches); base had 42 matching lines across all 10 files (P1). |
| 2 | MET | Step 2 printed `744 passed, 1 skipped, 5 deselected in 30.21s` (`B - D = 761 - 17 = 744`), 0 failed/error (P2). |
| 3 | MET | Step 3 printed `All checks passed!` (`STEP3_EXIT=0`). |
| 4 | MET | Step 4 (`git status --porcelain`) showed only paths in `### Files to touch ###` (10 modified test files + progress note + this RESULT). |

## Decisions the task did not specify
- `test_t_aud_1069_ranking_evap_parity.py`: kept the file in place with a short explanatory docstring (no banned tokens) rather than deleting the file, because `### Files to touch ###` marks it `MODIFY: R1-R4`.
- `test_t_aud_1144_closed_loop_proof.py`: converted `test_ranking_without_proof_is_not_normal` to call `classify()` per R1 rather than deleting it, even though `test_classify_without_proof_is_not_normal` checks the same call.
- `test_t_aud_673_d11_rank_step0.py`: deleted `test_step0_matches_classify` (3 cases, parity + `classify_top3` family check, no expected `classify()` signature) per R2, and converted `test_no_match_is_unclassified_with_no_family` (1 case, names `ChemicalSignature.UNCLASSIFIED`) to assert `classify(...)[0] == ChemicalSignature.UNCLASSIFIED` per R1.
- `test_t_aud_930_rank_follows_classify.py`: renamed `test_d3_rank_candidates_first_is_lean_misfire_and_matches_classify` to `test_d3_classify_is_lean_misfire` so the function name does not trigger Step 1 grep.

## Pre-existing changes preserved
None (`git status --porcelain` was clean on `95872e5a`).

## Rollback
In this worktree, `git restore` the 10 modified test files and remove the 2 newly created markdown files (`apps/wired/audit_tasks/progress_notes/T-AUD-1285.md` and `apps/wired/audit_tasks/results/RESULT_T-AUD-1285.md`).

## Remaining risks or uncertainties
- `test_t_aud_1069_ranking_evap_parity.py` now collects 0 tests; pytest exits 0 in the full suite, and running that file alone would exit 5. Direct `classify()` checks for T-AUD-1060 and T-AUD-1068 live in `test_t_aud_1060_egr_evap_maf_trim.py` and `test_t_aud_1068_evap_trim_fade.py`.
- `test_t_aud_673_d11_rank_step0.py` no longer asserts `classify_top3` family strings or Step 0 cranking/cold-open-loop parity (removed with `gaslab.ranking` per R2).
- Remaining ranking test references belong to T-AUD-1286, T-AUD-1287, and T-AUD-1288 (out of scope here).
