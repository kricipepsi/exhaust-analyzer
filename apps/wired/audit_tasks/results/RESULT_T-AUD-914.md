# Result

## Status
completed

## Summary
OBDLab no longer declares `ObdEmissionsView` (T-AUD-779 D5). The class (`dna_view.py:75-77`) and its re-export
(`schemas/__init__.py:8`, `:34`) are removed. The NEW test `labs/obdlab/tests/unit/test_t_aud_779_d5.py` was red on
BASE `145aecdf` for the intended reason. It is green after the fix, and the mutant check (revert R1) makes it red again.
The OBDLab suite gives `667 passed` (665 base + 2 new).

## Files changed
- `labs/obdlab/obdlab/schemas/dna_view.py`: class removed (3 lines).
- `labs/obdlab/obdlab/schemas/__init__.py`: import and `__all__` entry removed (2 lines).
- `labs/obdlab/tests/unit/test_t_aud_779_d5.py`: NEW, 2 tests.
- `apps/wired/audit_tasks/progress_notes/T-AUD-914.md`: NEW (commit 2).
- `apps/wired/audit_tasks/results/RESULT_T-AUD-914.md`: NEW (commit 2).

## Commands executed
- First action, Preconditions and Verification on BASE (output in the note, § Baseline).
- `grep -rn ObdEmissionsView labs apps --include=*.py`: before the fix, the class and 2 re-export lines only. After the fix, the new test only.
- `pytest -q tests/unit/test_t_aud_779_d5.py` on BASE: `2 failed`. After the fix: `2 passed`. Mutant: `2 failed`.
- `py_compile`, `ruff check`, `ruff check --select S`, `pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on the 3 code files.
- Import sanity: `$PY -c "import sys; sys.path[:0]=['.','apps/ui']; from wired import diagnose"`: `import ok`.
- `$PY audit/logic_20261213/probes/T-AUD-779/D5.py`: `ImportError: cannot import name 'ObdEmissionsView'`, which R1 expects.

## Validation evidence
- Verification 1: `667 passed in 5.04s` (base `665 passed in 2.38s`). No `failed`, no `error`.
- Verification 2 (after commit 1): only `?? apps/wired/audit_tasks/progress_notes/T-AUD-914.md`, which goes into commit 2.
  The parallel-row lines in the final status are listed under § Pre-existing changes preserved.
- Decisive failure on BASE: `AssertionError: assert not True ... hasattr(<module 'obdlab.schemas' ...>, 'ObdEmissionsView')`.
  After the fix, that failure is absent.
- ruff: all checks passed. ruff S: S101 x3 in the test file only (pytest `assert`, the same as the neighbour tests).
  pyright: 0 errors.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Verification 1 `667 passed`; Verification 2 has no line for this row's files after commit 2 |
| 2 | MET | Red on BASE: `2 failed`, `hasattr(...) is True` (note § Red gate); the mutant check is red too |
| 3 | MET | `git show --stat ce0a90c6`: the 3 code/test paths only; commit 2: the note and the RESULT only |

## Decisions the task did not specify
- The test also asserts that `"ObdEmissionsView"` is not in `obdlab.schemas.__all__`. R1 removes that entry too, so the
  check guards a partial revert.
- The repo-root `-- <paths>` pathspec commit follows § Context. `git add` came first, per AGENTS.md § git.

## Pre-existing changes preserved
Parallel-row files seen and left alone: `?? apps/wired/audit_tasks/progress_notes/T-AUD-903.md`,
`?? apps/wired/audit_tasks/progress_notes/T-AUD-915.md`, `?? labs/gaslab/tests/unit/test_t_aud_779_d6.py`. The
working-tree changes to `audit/logic_20261213/probes/T-AUD-777/D5.py` and `T-AUD-779/D7.py` seen mid-run were
committed by Cowork (`32af3fce`). Cowork also committed `bed4fe1c`. Both are Cowork commits on the shared branch, not
this row's.

## Rollback
`git -C C:/4DApp/repo revert <commit-2> ce0a90c6` on the task branch.

## Remaining risks or uncertainties
- The probe `T-AUD-779/D5.py` now raises `ImportError`. Cowork re-cuts it (R1, out of scope).
- Context use: ABSENT (no meter in this session).

## Branch and log
```text
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 145aecdf..HEAD   (before commit 2)
ce0a90c6 fix(T-AUD-914): remove orphan ObdEmissionsView from OBDLab (T-AUD-779 D5)
bed4fe1c audit: accept T-AUD-910 916
32af3fce audit: re-cut probes T-AUD-777/D5 and T-AUD-779/D7 to accept the area rows' alternative fixes (T-AUD-906, 916)
```
Commit 2 (the note and this RESULT) follows `ce0a90c6`. Its sha is in the final `git log`.
