# Result

## Status
completed

## Summary
Implemented T-AUD-694 (`F-C3-13` misfire tag gating and `F-C3-17` whole-string DTC regex matching) in `labs/dtclab`:
- Gated `CYLINDER_FLUID_MISFIRE` in `evaluate_coolant_dtc_context` behind an explicit `coolant_evidence: bool = False` parameter so closed-loop `P0300`–`P0309` without coolant data emit `MISFIRE_HISTORY` only.
- Switched both production `DTC_REGEX` match calls (`dtc_ingestion_gate.py` and `payload.py`) from `.match(code)` to `.fullmatch(code)` so `'P0171\n'` is rejected while `'P0171'` is accepted and `vocabulary.py` stays in sync with `DTC_VOCABULARY.md §10`.
- Added 5 unit regression tests in `labs/dtclab/tests/unit/test_t_aud_694_tag_regex.py` (all 5 failed on base, all 5 pass after) and updated the two existing `labs/dtclab` tests/fixtures that pinned the old `CYLINDER_FLUID_MISFIRE` behaviour in place.

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-13T21:40:23Z | 2026-12-13T21:43:52Z | 3.5 | ABSENT |

## Files changed
- `labs/dtclab/dtclab/core/freeze_frame_extractor.py` (MODIFIED: R1 — added `coolant_evidence: bool = False` gate for `CYLINDER_FLUID_MISFIRE`)
- `labs/dtclab/dtclab/core/dtc_ingestion_gate.py` (MODIFIED: R2 — `_COMPILED_REGEX.match(code)` -> `_COMPILED_REGEX.fullmatch(code)`)
- `labs/dtclab/dtclab/schemas/payload.py` (MODIFIED: R2 — `_COMPILED_DTC_REGEX.match(code)` -> `_COMPILED_DTC_REGEX.fullmatch(code)`)
- `labs/dtclab/tests/unit/test_t_aud_694_tag_regex.py` (CREATED: R3 — 5 regression tests for F-C3-13 and F-C3-17)
- `labs/dtclab/tests/generative/test_combinatorial.py` (MODIFIED: R3 — updated `test_cylinder_fluid_misfire_cross_field` in place to assert `CYLINDER_FLUID_MISFIRE` is not emitted without coolant evidence; kept all other assertions)
- `labs/dtclab/tests/regression/fixtures/case_02_misfire_false_lean.json` (MODIFIED: R3 — removed `CYLINDER_FLUID_MISFIRE` from `expected_routing_tags` for closed-loop `P0300`+`P0171` without coolant data; kept all other fields)
- `apps/wired/audit_tasks/progress_notes/T-AUD-694.md` (CREATED)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-694.md` (CREATED)

## Commands executed
- First action & preconditions check (`git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD`, `DTC_REGEX` search, precondition file checks)
- Baseline probes: `F-C3-13.py`, `F-C3-17.py`
- Red gate: `pytest -p no:cacheprovider -q --tb=line tests/unit/test_t_aud_694_tag_regex.py` (5 failed in 0.23s)
- Inner-loop quality checks: `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`
- Verification steps 1–4 + worktree `PYTHONPATH` probe verification for steps 1–2 + `git diff HEAD --stat` + step 5 `git status --porcelain`

## Validation evidence
- **Step 1 (`F-C3-13.py`):**
  - Baseline: FAILED (`P0300`, `P0301`, `P0304` -> `['MISFIRE_HISTORY', 'CYLINDER_FLUID_MISFIRE']`).
  - After fix (worktree `PYTHONPATH=$PWD\labs\dtclab`, `-X utf8 -B`): `F-C3-13: report probe PASSED (defect not reproduced)` (EXIT 0).
  - Note: with `-I` in this worktree, Python ignores `PYTHONPATH`/cwd and resolves `dtclab` via `.venv`'s editable install pointing at `C:/4DApp/repo/labs/dtclab`; once Cowork promotes the worktree changes into `C:/4DApp/repo`, `-I` will run against the promoted code.
- **Step 2 (`F-C3-17.py`):**
  - Baseline: FAILED (`confirmed_dtcs=['P0171\n'] routing_tags=['LEAN_HISTORY']`).
  - After fix (worktree `PYTHONPATH=$PWD\labs\dtclab`, `-X utf8 -B`): raises `dtclab.core.dtc_ingestion_gate.DTCFormatError: DTC 'P0171\n' does not match ^[BCPU][0-3][0-9A-F]{3}$ (mode $03)` at `dtc_ingestion_gate.py:52` (`'P0171\n'` is rejected at ingestion — not in `confirmed_dtcs` and gives no routing tag).
- **Step 3 (`labs/dtclab` pytest):** `599 passed in 3.67s` (base `594 passed` + 5 NEW tests).
- **Step 4 (`apps/wired` pytest):** `212 passed in 8.18s` (matches base `212 passed`).
- **Static checks:** `py_compile` EXIT 0, `ruff check` All checks passed, `ruff check --select S` All checks passed, `pyright` 0 errors / 0 warnings.

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | `F-C3-13.py` prints `F-C3-13: report probe PASSED (defect not reproduced)` and `F-C3-17.py` raises `DTCFormatError` rejecting `'P0171\n'` against worktree `labs/dtclab` (`PYTHONPATH=$PWD\labs\dtclab`). |
| 2 | MET | `labs/dtclab/tests/unit/test_t_aud_694_tag_regex.py` failed 5/5 on base (assertions recorded in progress note) and passed 5/5 after the fix. |
| 3 | MET | `labs/dtclab`: `599 passed in 3.67s`; `apps/wired`: `212 passed in 8.18s`. |
| 4 | MET | `git diff HEAD --stat` and `git status --porcelain` list only authorised task paths (plus the two existing `labs/dtclab` test/fixture updates authorised by R3 and lane rules). |

## Decisions the task did not specify
1. **Coolant evidence parameter (R1):** Added `coolant_evidence: bool = False` to `evaluate_coolant_dtc_context` so callers without coolant evidence (including out-of-scope `data_fusion_sanitizer.py`, which passes 2 positional args) abstain from emitting `CYLINDER_FLUID_MISFIRE`, while callers with confirmed coolant evidence can pass `coolant_evidence=True`.
2. **Whole-string regex strategy (R2):** Used `.fullmatch(code)` in `dtc_ingestion_gate.py` and `payload.py` instead of changing `$` to `\Z` in `vocabulary.py`, preserving `DTC_VOCABULARY.md §10` parity and `test_vocabulary.py::test_dtc_regex_matches_vocab`.
3. **Existing pinned tests/fixtures (R3):** Updated `labs/dtclab/tests/generative/test_combinatorial.py::test_cylinder_fluid_misfire_cross_field` and `labs/dtclab/tests/regression/fixtures/case_02_misfire_false_lean.json` in place, keeping every other assertion/field intact.

## Pre-existing changes preserved
None (`git status --porcelain` was clean at start).

## Rollback
In the worktree (or after promotion on `audit-T-AUD-fixes-20261211`), revert the 5 modified files with `git restore` and remove the 3 created files (`test_t_aud_694_tag_regex.py`, progress note, RESULT).

## Remaining risks or uncertainties
- `labs/dtclab/dtclab/core/data_fusion_sanitizer.py` is outside `### Files to touch ###` and currently calls `evaluate_coolant_dtc_context(dtc, freeze_frame.fuel_system_status)` without a coolant-evidence source. When DTCLab/COMLab later wires a concrete coolant-evidence signal (e.g., concurrent coolant/overheat DTCs or coolant-loss evidence), it can pass `coolant_evidence=True` to `evaluate_coolant_dtc_context`.
- In this git worktree, `python -I -B` probes import `dtclab` from `.venv`'s editable install pointing to `C:/4DApp/repo/labs/dtclab`; re-running steps 1–2 with `-I -B` after Cowork promotes the changes into `C:/4DApp/repo` will verify the promoted install directly.
