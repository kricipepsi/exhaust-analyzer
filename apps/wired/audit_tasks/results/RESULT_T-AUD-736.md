# Result

## Status
completed

## Summary
Added `labs/comlab/registry/tests/test_t_aud_736_c_branch_bodies.py` (4 test cases, no production code changes) to execute all four previously dead reachable C-branch bodies of `labs/comlab/registry/integration_shim.py` `_score_rule` (`if@1070`, `if@1082`, `if@1083`, `if@1086`). `F-P4-7.py tests registry/tests` moved from `17 of 21` to `21 of 21` C-branch bodies executed (0 unreachable bodies).

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-18T19:07:45Z | 2026-12-18T19:11:20Z | 3.6 | ABSENT |

## Files changed
- `labs/comlab/registry/tests/test_t_aud_736_c_branch_bodies.py` (CREATE)
- `apps/wired/audit_tasks/progress_notes/T-AUD-736.md` (CREATE)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-736.md` (CREATE)
- `labs/comlab/registry/docs/case_library.html` (restored via `git restore` after registry suite run; clean in `git status`)

No R3 re-pins were needed. No production code files were modified.

## Commands executed
- Baseline First action & PYTHONPATH check (`agy/T-AUD-736`, BASE `fc640122`, `comlab`/`registry` resolved inside worktree).
- Baseline probe & suites (`F-P4-7.py tests registry/tests`, `labs/comlab/registry` pytest, `git restore`, `labs/comlab` pytest).
- Inner loop on `labs/comlab/registry/tests/test_t_aud_736_c_branch_bodies.py`: `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`, scoped `pytest`.
- In-memory mutant checks for `if@1070` and `if@1083` against `test_t_aud_736_c_branch_bodies.py`.
- Final Verification steps 1–5.

## Validation evidence
- **Step 1 (`F-P4-7.py tests registry/tests`)**:
  - Base: `pytest exit 0; _score_rule lines executed: 82; C-branch bodies executed: 17 of 21` (`DEAD`: `if@1070`, `if@1082`, `if@1083`, `if@1086`).
  - After: `pytest exit 0; _score_rule lines executed: 89; C-branch bodies executed: 21 of 21` (all 21 `RUN`, 0 unreachable).
- **Step 2 (`labs/comlab/registry` pytest)**:
  - Base: `782 passed, 5 skipped in 3.16s`.
  - After: `786 passed, 5 skipped in 3.34s` (+4 NEW tests).
- **Step 3 (`git restore labs/comlab/registry/docs/case_library.html`)**: exit 0, clean.
- **Step 4 (`labs/comlab` pytest)**:
  - Base: `1304 passed, 5 skipped in 8.90s`.
  - After: `1308 passed, 5 skipped in 9.39s` (+4 NEW tests).
- **Step 5 (`git status --porcelain`)**: shows only the 3 created files in write scope (uncommitted per agy lane rules).
- **Mutant check (R2)**:
  - Commenting out `if@1070` body (`return None` → `pass`) fails `test_c3_prunes_sf001_and_sf002_when_c6_not_decisive` (`AssertionError: assert 0.95 is None`, `1 failed, 3 passed`).
  - Commenting out `if@1083` body (`c5_active_decisive = False` → `pass`) fails `test_c4_leak_overrides_c5_when_both_decisive` (`AssertionError: assert None == 0.951 ± 9.5e-07`, `1 failed, 3 passed`).
- **Static checks**: `py_compile` exit 0; `ruff check` `All checks passed!`; `ruff check --select S` S101 `assert` only (test file); `pyright` `0 errors, 0 warnings, 0 informations`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Verification steps 1–5 all match expected after-state: `21 of 21` C-branch bodies executed, `786 passed, 5 skipped` (registry), `case_library.html` restored, `1308 passed, 5 skipped` (comlab), clean write-scope `git status --porcelain`. |
| 2 | MET | On BASE `fc640122`, `F-P4-7.py` reported `17 of 21` (`DEAD`: `if@1070`, `if@1082`, `if@1083`, `if@1086`); R2 in-memory mutant checks confirmed removing `if@1070` or `if@1083` causes the corresponding new test to fail. |
| 3 | MET | Only paths in `### Files to touch ###` were created/touched (Cowork commits on promotion per agy lane rules). |

## Decisions the task did not specify
- Added a 4th case (`test_c5_and_c4_persist_lean_concordant_keeps_c5_boost`) to cover the concordant `PERSIST_LEAN` else-path of `if@1082` in addition to `if@1083` (`LEAK`) and `if@1086` (`PERSIST_BIAS`), giving 4 tests for the 4 previously dead branches.
- Ran R2 mutant checks in memory rather than writing a scratch file to disk, respecting the agy lane rule not to write outside the working directory or outside `### Files to touch ###`.

## Pre-existing changes preserved
None (worktree started clean at `fc640122`).

## Rollback
Remove the three untracked files (`labs/comlab/registry/tests/test_t_aud_736_c_branch_bodies.py`, `apps/wired/audit_tasks/progress_notes/T-AUD-736.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-736.md`).

## Remaining risks or uncertainties
None. Note that inside `if@1086` (`elif c4_state == C4SignalState.PERSIST_BIAS: c4_active_decisive = False`), `c5_active_decisive` remains `True`, so downstream `elif c4_active_decisive:` (line 1099) and `if not c5_active_decisive and not c4_active_decisive:` (line 1118) are already skipped regardless of `c4_active_decisive`; `test_c4_persist_bias_yields_to_c5_when_both_decisive` executes the branch and pins C5's documented override outcome (`LC-001` boosted to `0.95`, `SF-001` pruned).
