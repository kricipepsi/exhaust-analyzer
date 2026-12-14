# Result

## Status
completed

## Summary
Added `"registry/tests"` to `labs/comlab/pyproject.toml` `[tool.pytest.ini_options].testpaths` so plain `pytest` in `labs/comlab` (and therefore `audit/tools/baseline.sh`) collects both `tests` and `registry/tests` (1100 passed, 5 skipped total). Added an optional `output_path: Path | None = None` parameter to `labs/comlab/registry/tools/render_case_library.py:main()` (preserving the default `registry/docs/case_library.html` for CLI runs) and updated all 4 tests in `labs/comlab/registry/tests/test_render_case_library.py` to render under pytest's `tmp_path` without modifying the tracked `labs/comlab/registry/docs/case_library.html`.

## Files changed
- `labs/comlab/pyproject.toml` (MODIFIED: `testpaths = ["tests", "registry/tests"]`)
- `labs/comlab/registry/tools/render_case_library.py` (MODIFIED: added `output_path: Path | None = None` to `main()`, defaulting to `registry_dir / "docs" / "case_library.html"`)
- `labs/comlab/registry/tests/test_render_case_library.py` (MODIFIED: updated all 4 existing tests in place to use `tmp_path / "case_library.html"` via `main(output_path=html_path)`, keeping every assertion unchanged)
- `apps/wired/audit_tasks/progress_notes/T-AUD-735.md` (CREATED)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-735.md` (CREATED)

## Commands executed
- Baseline (`0af4a30d`):
  - `git status --porcelain`; `git branch --show-current`; `git rev-parse --short HEAD`
  - Preconditions existence check (`labs/comlab/pyproject.toml`, `labs/comlab/registry/tests/test_render_case_library.py`, `audit/tools/baseline.sh`, `audit/recheck_20261213/probes_P1-P5/F-P2-1.py`)
  - Baseline Step 1: `cd labs/comlab` + `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=C:/4DApp/.agy/T-AUD-735/labs/comlab C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q` + `git status --porcelain labs/comlab/registry/docs/`
  - Baseline Step 2: `C:/4DApp/.venv/Scripts/python.exe -X utf8 -B audit/recheck_20261213/probes_P1-P5/F-P2-1.py` (filtered `registry/tests`)
- Inner loop:
  - `C:/4DApp/.venv/Scripts/python.exe -m py_compile labs/comlab/registry/tools/render_case_library.py labs/comlab/registry/tests/test_render_case_library.py`
  - `py -m ruff check labs/comlab/registry/tools/render_case_library.py labs/comlab/registry/tests/test_render_case_library.py`
  - `py -m ruff check --select S labs/comlab/registry/tools/render_case_library.py labs/comlab/registry/tests/test_render_case_library.py`
  - `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe labs/comlab/registry/tools/render_case_library.py labs/comlab/registry/tests/test_render_case_library.py`
- Post-edit Verification (Steps 1–3 + `git diff HEAD --stat`):
  - Step 1: `cd labs/comlab` + `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=C:/4DApp/.agy/T-AUD-735/labs/comlab C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q` + `git status --porcelain labs/comlab/registry/docs/`
  - Step 2: `C:/4DApp/.venv/Scripts/python.exe -X utf8 -B audit/recheck_20261213/probes_P1-P5/F-P2-1.py` (filtered `registry/tests`)
  - Step 3: `git status --porcelain` and `git diff HEAD --stat`

## Validation evidence
- **Step 1 (before -> after):**
  - Before: `412 passed in 6.71s`, `git status --porcelain labs/comlab/registry/docs/` empty (`registry/tests` uncollected)
  - After: `1100 passed, 5 skipped in 9.36s`, `git status --porcelain labs/comlab/registry/docs/` empty (`''`)
- **Step 2 (before -> after):**
  - Before: `labs/comlab/registry/tests: 49 test files; collected by baseline: False`
  - After: `labs/comlab/registry/tests: 49 test files; collected by baseline: True`
- **Step 3 (`git status --porcelain` + `git diff HEAD --stat`):**
  - `git diff HEAD --stat`:
    - `labs/comlab/pyproject.toml | 2 +-`
    - `labs/comlab/registry/tests/test_render_case_library.py | 24 +++++++++++-----------`
    - `labs/comlab/registry/tools/render_case_library.py | 7 ++++---`
    - `3 files changed, 17 insertions(+), 16 deletions(-)`
  - `git status --porcelain` lists only the 3 modified files plus the progress note and this RESULT file.
- **Lint / typecheck:** `py_compile` exit 0; `ruff check` `All checks passed!`; `ruff check --select S` 0 findings in `render_case_library.py` (9 pre-existing `S101` asserts in pytest file `test_render_case_library.py`); `pyright` `0 errors, 0 warnings, 0 informations`.

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Step 1 printed `1100 passed, 5 skipped in 9.36s` with empty `git status --porcelain labs/comlab/registry/docs/`; Step 2 printed `labs/comlab/registry/tests: 49 test files; collected by baseline: True`. |
| 2 | MET | `git diff HEAD --stat` lists only `labs/comlab/pyproject.toml`, `labs/comlab/registry/tests/test_render_case_library.py`, and `labs/comlab/registry/tools/render_case_library.py`, all authorised by `### Files to touch ###`. |

## Decisions the task did not specify
- Named the new optional parameter on `render_case_library.main()` `output_path: Path | None = None` (defaulting to `registry_dir / "docs" / "case_library.html"` when `None`), allowing both `main()` (unchanged CLI default) and `main(output_path=html_path)` from tests.

## Pre-existing changes preserved
none (clean worktree at `0af4a30d`).

## Rollback
In the worktree, `git restore labs/comlab/pyproject.toml labs/comlab/registry/tools/render_case_library.py labs/comlab/registry/tests/test_render_case_library.py` and remove the untracked note and RESULT files.

## Remaining risks or uncertainties
none.
