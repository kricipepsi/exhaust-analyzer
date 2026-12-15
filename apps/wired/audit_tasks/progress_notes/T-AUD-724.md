# T-AUD-724 — COMLab tests no wired (`R0-2`)

## Readiness challenge

- **(a) Starting state matches task:** `git status --porcelain` is clean; branch is `agy/T-AUD-724` (expected per lane worktree rules); `BASE` is `f4b8ee25`; all 4 precondition files exist (`checked`); probe `audit/recheck_20261213/probes_D3_R0/R0-2.py` reports P0's exact 4 violations (`test_abstain_margin_002.py:19`, `test_tunable_reweight.py:23-25`, exit 1).
- **(b) Test fails for intended reason:** `audit/recheck_20261213/probes_D3_R0/R0-2.py` fails with `violations: 4` and `isolation.py exit 1` because `labs/comlab/tests/unit/test_tunable_reweight.py` imports `v7.load_corpus`, `wired.composition`, and `fl_tasks.score_v3_yardstick`, and `labs/comlab/tests/unit/test_abstain_margin_002.py` imports `fl_tasks.score_v3_yardstick`.
- **(c) Independently derived decisive expected value compared with test:** Moving both files out of `labs/comlab/tests/unit/` to `apps/wired/tests/` removes all 4 foreign imports under `labs/comlab/`, so `isolation.py` will report `violations: 0` (exit 0); `test_tunable_reweight.py` has 2 tests and `test_abstain_margin_002.py` has 2 tests (4 tests total), so `labs/comlab` will drop by 4 (`1091 -> 1087 passed, 5 skipped`) and `apps/wired` will rise by 4 (`212 -> 216 passed`).
- **(d) No contradiction or missing decision prevents implementation:** R1 specifies `git mv` of both files into `apps/wired/tests/` fixing only import/fixture paths while keeping all assertions unchanged; R2 authorises referencing COMLab test helpers under `labs/comlab/tests/` from the repo root and recording it.
- **(e) Teach-back:** Move `labs/comlab/tests/unit/test_tunable_reweight.py` and `labs/comlab/tests/unit/test_abstain_margin_002.py` to `apps/wired/tests/` via `git mv`, updating only their repo-root depth (`parents[4]` -> `parents[3]`) and COMLab test-helper path setup while preserving every assertion. The decisive checks are `R0-2.py` printing `violations: 0`, `labs/comlab` passing with 4 fewer tests (`1087 passed, 5 skipped`), and `apps/wired` passing with 4 more tests (`216 passed`).

## Assumptions worked past

1. **Base `labs/comlab` test count (`1091` vs spec's `1093`):** On `BASE` `f4b8ee25`, `cd labs/comlab && pytest -p no:cacheprovider -q registry tests` reports `1091 passed, 5 skipped` rather than the spec's parenthetical `(base 1093 passed, 5 skipped)`. Proceeding against the measured base (`1091 -> 1087`, `-4` tests) and `apps/wired` (`212 -> 216`, `+4` tests).
2. **R2 COMLab test helpers in `test_abstain_margin_002.py`:** `test_abstain_margin_002.py` imports `_mock_v2_output` from `labs/comlab/tests/unit/test_abstain_family_margin.py` and `_make_request`, `_sanitized` from `labs/comlab/tests/unit/test_fault_atlas_router.py`. Per R2, we reference `WORKSPACE_ROOT / "labs/comlab"` from the repo root (`Path(__file__).resolve().parents[3]`) before importing `tests.unit.test_abstain_family_margin` and `tests.unit.test_fault_atlas_router` (and record this here and in the RESULT).
3. **Worktree lane rules:** Per `T-AUD-724.go.txt`, no `git commit`/`git checkout` is run; `git restore labs/comlab/registry/docs/case_library.html` is used after the `labs/comlab` registry test run to restore CRLF rewrites.

## Baseline (on `f4b8ee25`)

- **Clock start (UTC):** `2026-12-13T22:49:42Z`
- **Verification step 1 (`R0-2.py`):**
```text
labs\comlab\tests\unit\test_abstain_margin_002.py:19	comlab -> fl_tasks.score_v3_yardstick
labs\comlab\tests\unit\test_tunable_reweight.py:23	comlab -> v7.load_corpus
labs\comlab\tests\unit\test_tunable_reweight.py:24	comlab -> wired.composition
labs\comlab\tests\unit\test_tunable_reweight.py:25	comlab -> fl_tasks.score_v3_yardstick
violations: 4
isolation.py exit 1
```
- **Baseline `labs/comlab` (`registry tests`):** `1091 passed, 5 skipped in 10.25s`
- **Baseline `apps/wired`:** `212 passed in 8.59s`

## VERIFICATION GATE

- **Verdict:** `CLEAN`
- **Step 1 (`R0-2.py` / `audit/tools/isolation.py`):**
  ```text
  violations: 0
  isolation.py exit 0
  ```
  (Down from baseline `violations: 4`, `isolation.py exit 1`.)
- **Step 2 (`labs/comlab` pytest `registry tests` + `git restore labs/comlab/registry/docs/case_library.html`):**
  `1087 passed, 5 skipped in 8.01s` (base `1091 passed, 5 skipped`; `-4` moved tests: `test_tunable_reweight_recovered_cases`, `test_tunable_reweight_neighbour_cases`, `test_v2_family_aware_margin_002_boundary`, `test_scoreboard_top3_family_count_ignores_abstain_flag`).
- **Step 3 (`apps/wired` pytest):**
  `216 passed in 9.54s` (base `212 passed`; `+4` moved tests, all 4 verified individually with `pytest -v tests/test_tunable_reweight.py tests/test_abstain_margin_002.py` -> `4 passed in 1.64s`).
- **Static checks (inner loop):**
  - `py_compile`: exit 0 on both moved files.
  - `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`: `0 errors, 0 warnings, 0 informations` on both moved files.
  - `py -m ruff check apps/wired/tests/test_abstain_margin_002.py`: `All checks passed!` (exit 0).
  - `apps/wired/tests/test_tunable_reweight.py`: only line 8 (`WORKSPACE_ROOT`) was modified per R1; pre-existing `I001`/`W293` on untouched lines left untouched to avoid drive-by reformatting.
  - `py -m ruff check --select S`: only `S101` (`assert` in pytest assertions), zero other security findings.

## CODE REVIEW

- **Axis 1 — Scope (PASS):** Only the two test files named in `### Files to touch ###` were moved via `git mv`, plus this progress note and `results/RESULT_T-AUD-724.md`. No assertions were altered, weakened, or removed. No out-of-scope files were touched.
- **Axis 2 — Contracts (PASS):** No production schema or payload contract changed.
- **Axis 3 — Provenance (PASS):** No numeric threshold or domain literal changed.
- **Axis 4 — Boundaries (PASS):** `audit/tools/isolation.py` reports `violations: 0` across all 7 labs. `test_abstain_margin_002.py` loads COMLab test helpers (`_mock_v2_output` from `labs/comlab/tests/unit/test_abstain_family_margin.py` and `_make_request`, `_sanitized` from `labs/comlab/tests/unit/test_fault_atlas_router.py`) by repo-root path (`WORKSPACE_ROOT / "labs/comlab/tests/unit/..."`) per R2, restoring `sys.modules` and `sys.path` cleanly in `finally:`.
- **Axis 5 — Tests (PASS):** All 4 moved tests collect and pass under `apps/wired/tests/` (`216 passed`), and `labs/comlab` collects and passes cleanly (`1087 passed, 5 skipped`). No network access used.
- **Axis 6 — Structural craft (PASS):** Minimal diff; `test_tunable_reweight.py` has a 1-line path-depth update (`parents[4]` -> `parents[3]`), and `test_abstain_margin_002.py` isolates its COMLab helper load without polluting `sys.modules["tests"]`.

## Time

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-13T22:49:42Z | 2026-12-13T22:52:42Z | 3.0 | ABSENT |
