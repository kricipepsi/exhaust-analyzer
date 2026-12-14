# T-AUD-735 — comlab registry tests in gate

## Baseline (2026-12-14T09:58:43Z)

- Branch: `agy/T-AUD-735` (worktree; expected per lane rules)
- `BASE`: `0af4a30d`
- `git status --porcelain`: clean (empty)
- Preconditions: `checked` (no `MISSING` line)
- Verification step 1 (base, `labs/comlab` pytest): `412 passed in 6.71s`; `git status --porcelain labs/comlab/registry/docs/`: clean (empty, because `registry/tests` is not collected)
- Verification step 2 (base, `F-P2-1.py`): `labs/comlab/registry/tests: 49 test files; collected by baseline: False`

## Readiness challenge

- (a) Starting state matches task: clean worktree at `0af4a30d` on `agy/T-AUD-735` (lane-expected), all 4 precondition files exist, `labs/comlab/pyproject.toml` has `testpaths = ["tests"]`, `render_case_library.main()` takes no output path parameter, and `test_render_case_library.py` writes directly to `registry/docs/case_library.html`.
- (b) Test fails for intended reason: `pytest` in `labs/comlab` collects only `tests` (`412 passed`) instead of `tests` + `registry/tests`, and `F-P2-1.py` reports `labs/comlab/registry/tests: 49 test files; collected by baseline: False`.
- (c) Independently derived decisive expected value compared with test: `F-P2-1.py` parses `labs/comlab/pyproject.toml` `tool.pytest.ini_options.testpaths` and checks whether `(REPO / "labs/comlab/registry/tests").resolve()` is covered; adding `"registry/tests"` flips `collected by baseline:` to `True`, and redirecting `test_render_case_library.py` to `tmp_path / "case_library.html"` keeps `git status --porcelain labs/comlab/registry/docs/` empty while running ~1093+ passed tests across both suites.
- (d) No contradiction or missing decision prevents implementation: R1–R4 and `### Files to touch ###` are consistent and authorise all three target files (`pyproject.toml`, `render_case_library.py`, `test_render_case_library.py`).
- (e) Teach-back: Adding `"registry/tests"` to `labs/comlab/pyproject.toml` `testpaths` brings the ~690 registry tests into the default `labs/comlab` pytest gate, and adding an optional `output_path: Path | None = None` parameter to `render_case_library.main()` lets `test_render_case_library.py` write under `tmp_path` without modifying the tracked `registry/docs/case_library.html`. Decisive checks are `pytest` in `labs/comlab` passing all collected tests with clean `git status --porcelain labs/comlab/registry/docs/` and `F-P2-1.py` printing `collected by baseline: True`.

## Assumptions worked past

- `main(output_path: Path | None = None) -> None` accepts `output_path` as an optional keyword/positional parameter defaulting to `None` (which resolves to `registry_dir / "docs" / "case_library.html"`, preserving the CLI default).
- In `test_render_case_library.py`, all four test functions receive pytest's `tmp_path` fixture and pass `output_path=tmp_path / "case_library.html"` to `main(...)`.
- Per lane rules (`T-AUD-735.go.txt`), pytest and probes are run with `PYTHONPATH=C:/4DApp/.agy/T-AUD-735/labs/comlab` (and without `-I`) so the worktree's `registry.tools.render_case_library` is imported instead of the editable install in `C:/4DApp/repo`.

## VERIFICATION GATE

- **Verdict:** `CLEAN`
- **Step 1 (`labs/comlab` pytest + docs status):**
  - Command: `cd labs/comlab && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=C:/4DApp/.agy/T-AUD-735/labs/comlab C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q` + `git status --porcelain labs/comlab/registry/docs/`
  - Before (base `0af4a30d`): `412 passed in 6.71s`, docs status clean (`registry/tests` not collected)
  - After: `1100 passed, 5 skipped in 9.36s` (412 lab tests + 688 passed / 5 skipped = 693 registry tests), docs status empty (`''`)
- **Step 2 (`F-P2-1.py` probe):**
  - Command: `C:/4DApp/.venv/Scripts/python.exe -X utf8 -B audit/recheck_20261213/probes_P1-P5/F-P2-1.py` (filtered for `registry/tests`)
  - Before (base `0af4a30d`): `labs/comlab/registry/tests: 49 test files; collected by baseline: False`
  - After: `labs/comlab/registry/tests: 49 test files; collected by baseline: True`
- **Step 3 (`git status --porcelain` + `git diff HEAD --stat`):**
  - Modified: `labs/comlab/pyproject.toml`, `labs/comlab/registry/tools/render_case_library.py`, `labs/comlab/registry/tests/test_render_case_library.py`
  - Untracked: `apps/wired/audit_tasks/progress_notes/T-AUD-735.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-735.md`
  - All paths within `### Files to touch ###`.
- **Static checks (edited `.py` files):**
  - `py_compile`: exit 0
  - `py -m ruff check`: `All checks passed!` (exit 0)
  - `py -m ruff check --select S`: 0 findings in `render_case_library.py`; 9 pre-existing `S101` (`assert`) lines in pytest file `test_render_case_library.py`
  - `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`: `0 errors, 0 warnings, 0 informations` (exit 0)

## CODE REVIEW

- **Scope (BLOCKING):** PASS. Only the 3 authorised code/config files were edited (+17/-16 lines total); no out-of-scope files or drive-by refactors.
- **Contracts (BLOCKING):** PASS. `render_case_library.main(output_path: Path | None = None) -> None` preserves the exact CLI default (`registry_dir / "docs" / "case_library.html"`) when called with no arguments; `output_path` is consumed by all 4 tests in `test_render_case_library.py`.
- **Provenance (BLOCKING):** PASS. No numeric literals added or changed.
- **Boundaries (BLOCKING):** PASS. No cross-lab imports added.
- **Tests:** PASS. No new tests added (R4); all 4 existing tests in `test_render_case_library.py` retain every assertion and write only under `tmp_path`.
- **Structural craft (WARNING):** PASS. Minimal, readable diff matching surrounding style.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implementation & verification | 2026-12-14T09:58:43Z | 2026-12-14T10:00:05Z | 1.4 | ABSENT |

