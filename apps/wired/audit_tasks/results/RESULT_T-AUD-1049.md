# Result

## Status
completed

## Summary
Added the `@pytest.mark.slow` KR1 boundary-grid rate ratchet test in `labs/gaslab/tests/generative/test_t_aud_1049_kr1_rate.py`. It runs `BoundaryGenerator(build_gaslab_descriptor())`, filters to points that construct a valid `GasReading` and pass `sample_validity(reading) != SampleValidity.INVALID`, applies the ruled containing-box oracle (`_containing_boxes`, `_d_ok` copied from `probe_4_option_rates.py`), and asserts `n == 428` and `correct >= 399` with the `PRD_GASLab` KR1 95% target in the failure message. Verified the R3 mutant (old geometric oracle `actual == box`) fails at `269/428 = 62.9%`, restored the ruled oracle, and passed all Verification steps.

## Files changed
- `labs/gaslab/tests/generative/test_t_aud_1049_kr1_rate.py` (CREATED)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1049.md` (CREATED)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1049.md` (CREATED)

## Commands executed
- Baseline & preconditions: `git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD`, precondition file checks, `gaslab`/`harness` worktree import check, and baseline `labs/gaslab` unit suite (`672 passed, 1 skipped, 4 deselected in 29.76s`).
- `py_compile` & `ruff.exe check labs/gaslab/tests/generative/test_t_aud_1049_kr1_rate.py` (`All checks passed!`).
- Initial slow test run: `pytest -p no:cacheprovider -q tests/generative/test_t_aud_1049_kr1_rate.py -m slow` (`1 passed in 81.30s`).
- R3 mutant run (`actual == box` for inside points): `pytest -p no:cacheprovider -q tests/generative/test_t_aud_1049_kr1_rate.py -m slow` (`1 failed in 76.61s`, `AssertionError: KR1 269/428 = 62.9%; target 95 % (PRD_GASLab KR1); ratchet floor 399`).
- Final Verification Step 1 (after restoring ruled oracle): `pytest -p no:cacheprovider -q tests/generative/test_t_aud_1049_kr1_rate.py -m slow` (`1 passed in 77.17s (0:01:17)`).
- Final Verification Step 2: `pytest -p no:cacheprovider -q tests` from `labs/gaslab` (`672 passed, 1 skipped, 5 deselected in 29.80s`).
- Final Verification Step 3: `C:/4DApp/.venv-loop/Scripts/ruff.exe check labs/gaslab/tests/generative/test_t_aud_1049_kr1_rate.py` (`All checks passed!`).
- Final Verification Step 4: `git status --porcelain`.

## Validation evidence
- Step 1: `1 passed in 77.17s (0:01:17)` (exit 0).
- Step 2: `672 passed, 1 skipped, 5 deselected in 29.80s` (exit 0; matches baseline `672 passed, 1 skipped`, +1 deselected for the new slow test, 0 failed).
- Step 3: `All checks passed!` (exit 0).
- Step 4: `git status --porcelain` shows only the three new files of this row (uncommitted per `.go.txt` lane rules).
- R3 Mutant: `1 failed in 76.61s (0:01:16)` (exit 1) with `AssertionError: KR1 269/428 = 62.9%; target 95 % (PRD_GASLab KR1); ratchet floor 399`.

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Verification Step 1: `1 passed in 77.17s`; Step 2: `672 passed, 1 skipped, 5 deselected in 29.80s`; Step 3: `All checks passed!`; Step 4: `git status --porcelain` shows only the 3 task files (uncommitted per lane rules). |
| 2 | MET | R3 mutant (`verdict["actual"] == verdict["box"]` for inside points) failed with `AssertionError: KR1 269/428 = 62.9%; target 95 % (PRD_GASLab KR1); ratchet floor 399` (`1 failed in 76.61s`), recorded in `apps/wired/audit_tasks/progress_notes/T-AUD-1049.md`, and restored. |

## Decisions the task did not specify
- Named the single test function `test_kr1_rate_ratchet` and module helpers `_containing_boxes`, `_d_ok`, `_DIM_ATTR`, `_EXPECTED_VALID_POINTS`, `_RATCHET_FLOOR` to match sibling `test_boundary.py` style and satisfy ruff/typing cleanly.
- Used `zip(report.cases, report.verdicts, strict=True)` so any length mismatch between cases and verdicts fails loudly.
- Followed `.go.txt` lane rules: worked on `agy/T-AUD-1049` without committing, set `PYTHONPATH` to worktree `harness` and `labs/gaslab`, and omitted git branch/log lines from this RESULT.

## Pre-existing changes preserved
None (`git status --porcelain` was clean at start).

## Rollback
Delete the three untracked files created by this task (`labs/gaslab/tests/generative/test_t_aud_1049_kr1_rate.py`, `apps/wired/audit_tasks/progress_notes/T-AUD-1049.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-1049.md`).

## Remaining risks or uncertainties
None. The ratchet pins today's `399/428` (`93.2%`) rate until later rows raise it toward the `>= 95%` KR1 target.
