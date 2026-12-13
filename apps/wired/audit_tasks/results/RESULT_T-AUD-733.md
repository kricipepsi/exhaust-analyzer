# Result

## Status
completed

## Summary
Updated `test_mode06_fuzz` in `labs/dtclab/tests/generative/test_fuzz.py` so that when `DataFusionSanitizer.sanitize(...)` does not raise `(ValueError, TypeError)`, the test validates the returned object against `DTCLabPayload` (`isinstance` + `DTCLabPayload.model_validate(result.model_dump())`) and asserts the fuzzed `mid_key` is absent from `validated.mode_06_monitors`. Removed the bare `except Exception: pass` and placed the assertions in `else:` so `AssertionError` and `pydantic.ValidationError` cannot be swallowed. Named the fail-open mutant in the test docstring.

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement+verify | 2026-12-13T22:25:52Z | 2026-12-13T22:27:24Z | 1.53 | ABSENT |

## Files changed
- `labs/dtclab/tests/generative/test_fuzz.py` (MODIFY — updated existing `test_mode06_fuzz` in place)
- `apps/wired/audit_tasks/progress_notes/T-AUD-733.md` (CREATE)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-733.md` (CREATE)

## Commands executed
- First action & preconditions: `git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD`, P0 search in `labs/dtclab/tests/generative/test_fuzz.py`, precondition file check
- Baseline Step 1: `PYTHONUTF8=1 PYTHONPATH=C:/4DApp/.agy/T-AUD-733/labs/dtclab C:/4DApp/.venv/Scripts/python.exe -X utf8 -B audit/scratch/P2/probes/probe_mode06_fuzz.py`
- Inner loop: `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on `labs/dtclab/tests/generative/test_fuzz.py`
- Verification Step 1: `PYTHONUTF8=1 PYTHONPATH=C:/4DApp/.agy/T-AUD-733/labs/dtclab C:/4DApp/.venv/Scripts/python.exe -X utf8 -B audit/scratch/P2/probes/probe_mode06_fuzz.py 2>&1 | Select-Object -Last 12`
- Verification Step 2: `(cd labs/dtclab && PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q)`
- Verification Step 3: `git diff HEAD --stat` and `git status --porcelain`

## Validation evidence
- **Baseline (before edit):** `probe_mode06_fuzz.py` printed `fail-open mutant: test_mode06_fuzz passed 6/6 cases` (exit 0).
- **Step 1 (after edit):** `probe_mode06_fuzz.py` exited 1 with `AssertionError: bad_key_no_TID: expected DTCLabPayload, got NoneType` at `labs/dtclab/tests/generative/test_fuzz.py:221`; the fail-open mutant is caught and does not print `passed 6/6`.
- **Step 2 (after edit):** `599 passed in 3.66s` (0 failed, 0 errors) in `labs/dtclab`.
- **Step 3 (after edit):** `git diff HEAD --stat` shows only `labs/dtclab/tests/generative/test_fuzz.py`; `git status --porcelain` shows only `labs/dtclab/tests/generative/test_fuzz.py`, `apps/wired/audit_tasks/progress_notes/T-AUD-733.md`, and `apps/wired/audit_tasks/results/RESULT_T-AUD-733.md`.
- **Lint/type checks:** `py_compile` exit 0; `ruff check` exit 0 (`All checks passed!`); `ruff check --select S` only standard test `S101` (`assert`) and pre-existing `S311` (line 254); `pyright` 0 errors in edited lines (3 pre-existing `tests.conftest` import errors on line 21).

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Verification Step 1 (`probe_mode06_fuzz.py`) exits 1 with `AssertionError: bad_key_no_TID: expected DTCLabPayload, got NoneType` (fail-open mutant caught; does not print `passed 6/6`). |
| 2 | MET | Verification Step 2 (`labs/dtclab` pytest suite) prints `599 passed in 3.66s` (0 failed, 0 errors). |
| 3 | MET | Verification Step 3 (`git diff HEAD --stat` and `git status --porcelain`) lists only paths in `### Files to touch ###`. |

## Decisions the task did not specify
- Placed the post-call validation in `else:` of `try ... except (ValueError, TypeError):` and removed the bare `except Exception: pass` so that `AssertionError` and `pydantic.ValidationError` (a `ValueError` subclass) are never swallowed on the non-raising path.
- Used `DTCLabPayload.model_validate(result.model_dump())` after `isinstance(result, DTCLabPayload)` so that even a `DTCLabPayload.model_construct(...)` mutant bypassing Pydantic validation is re-validated against the schema, followed by `assert mid_key not in validated.mode_06_monitors` to catch silent coercion of bad margin values under a valid MID key.

## Pre-existing changes preserved
None (worktree started clean at `e03bc7b6`).

## Rollback
`git restore labs/dtclab/tests/generative/test_fuzz.py` and remove untracked `apps/wired/audit_tasks/progress_notes/T-AUD-733.md` and `apps/wired/audit_tasks/results/RESULT_T-AUD-733.md`.

## Remaining risks or uncertainties
None.
