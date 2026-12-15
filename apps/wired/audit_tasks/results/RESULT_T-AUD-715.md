# Result

## Status
completed

## Summary
Aligned COMLab's fault-family set across `comlab.schemas.vocabulary.FaultFamily`, `comlab.schemas.response.FaultFamilyLit`, and `labs/comlab/docs/COMLab_LLD.md` so all three define the exact same 16 canonical fault families (adding `invalid_input`, `vacuum_leak`, `overheating`, and `charging_system` to `FaultFamily` with `# consumer:` comments and to `COMLab_LLD.md` §3.3 `FaultFamilyLit`). Added `labs/comlab/tests/unit/test_t_aud_715_family_set.py` enforcing enum == Literal == 16 canonical names == `COMLab_LLD.md`, and updated `labs/comlab/tests/unit/test_vocabulary.py` in place per R3 / lane rule 18.

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | `2026-12-13T23:09:13Z` | `2026-12-13T23:11:43Z` | `2.5` | `ABSENT` |

## Files changed
- `labs/comlab/comlab/schemas/vocabulary.py` (MODIFY) — added `INVALID_INPUT`, `VACUUM_LEAK`, `OVERHEATING`, `CHARGING_SYSTEM` to `FaultFamily` with `# consumer:` comments naming live emitting sites.
- `labs/comlab/comlab/schemas/response.py` (MODIFY) — annotated `FaultFamilyLit` to reference `vocabulary.FaultFamily` parity test while preserving explicit string literals.
- `labs/comlab/docs/COMLab_LLD.md` (MODIFY) — added `"invalid_input"`, `"vacuum_leak"`, `"overheating"`, `"charging_system"` to `FaultFamilyLit` at line 419.
- `labs/comlab/tests/unit/test_t_aud_715_family_set.py` (CREATE) — new unit test asserting `FaultFamily` enum == `FaultFamilyLit` == 16 canonical names == `COMLab_LLD.md` `FaultFamilyLit`.
- `labs/comlab/tests/unit/test_vocabulary.py` (MODIFY — existing test updated in place per R3 and lane rule 18) — updated `(V.FaultFamily, OBD, 12)` to `16` and added the 4 values to `_WIKI_PENDING` (keeping all other assertions intact).
- `apps/wired/audit_tasks/progress_notes/T-AUD-715.md` (CREATE) — baseline, readiness challenge, verification gate, code review, and time log.
- `apps/wired/audit_tasks/results/RESULT_T-AUD-715.md` (CREATE) — this result file.

## Commands executed
1. First action & preconditions:
   `git status --porcelain; git branch --show-current; git rev-parse --short HEAD; Select-String ...` (`BASE` = `f4b8ee25`, branch `agy/T-AUD-715`, clean tree, `checked`).
2. Baseline probe F-D2-8:
   `PYTHONPATH=C:\4DApp\.agy\T-AUD-715\labs\comlab PYTHONUTF8=1 C:/4DApp/.venv/Scripts/python.exe -X utf8 -B audit/recheck_20261213/probes_D2/F-D2-8.py`
3. Red-gate test run (before edits):
   `PYTHONPATH=C:\4DApp\.agy\T-AUD-715\labs\comlab PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q tests/unit/test_t_aud_715_family_set.py` (from `labs/comlab`)
4. Inner-loop lint/typecheck:
   `C:/4DApp/.venv/Scripts/python.exe -m py_compile ...`; `py -m ruff check ...`; `py -m ruff check --select S ...`; `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe ...`
5. Verification Step 1 (after edits):
   `PYTHONPATH=C:\4DApp\.agy\T-AUD-715\labs\comlab PYTHONUTF8=1 C:/4DApp/.venv/Scripts/python.exe -X utf8 -B audit/recheck_20261213/probes_D2/F-D2-8.py`
6. Verification Step 2 (from `labs/comlab`):
   `PYTHONPATH=C:\4DApp\.agy\T-AUD-715\labs\comlab PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q registry tests` followed by `git restore labs/comlab/registry/docs/case_library.html`
7. Verification Step 3 (from `apps/wired`):
   `PYTHONPATH=C:\4DApp\.agy\T-AUD-715\labs\comlab PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q`
8. Verification of new test (from `labs/comlab`):
   `PYTHONPATH=C:\4DApp\.agy\T-AUD-715\labs\comlab PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q tests/unit/test_t_aud_715_family_set.py`
9. Verification Step 4:
   `git diff HEAD --stat` and `git status --porcelain`

## Validation evidence
- **Before (base `f4b8ee25`):**
  - `F-D2-8.py`: `FaultFamily: 12 | FaultFamilyLit: 16 only_lit: ['charging_system', 'invalid_input', 'overheating', 'vacuum_leak']`, `DIFF labs/comlab/docs/COMLab_LLD.md:419 FaultFamilyLit doc=12 code=16`, `RESULT: PARTLY: KG files gone; FaultFamily 12 vs FaultFamilyLit 16 vs docs 12 remains`
  - `test_t_aud_715_family_set.py`: `2 failed in 0.44s` (lines 54 and 68).
- **After:**
  - `F-D2-8.py`: `FaultFamily: 16 | FaultFamilyLit: 16 only_lit: []`, `OK labs/comlab/docs/COMLab_LLD.md:419 FaultFamilyLit doc=16 code=16 @ labs\comlab\comlab\schemas\response.py:34`, `RESULT: defect gone` (exit 0).
  - `test_t_aud_715_family_set.py`: `2 passed in 0.37s` (exit 0).
  - `labs/comlab` (`registry tests`): `1093 passed, 5 skipped in 9.68s` (exit 0).
  - `apps/wired`: `212 passed in 8.12s` (exit 0).
  - `py_compile`: exit 0; `ruff check`: `All checks passed!`; `pyright`: `0 errors, 0 warnings, 0 informations`.

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | `F-D2-8.py` prints `FaultFamily: 16 \| FaultFamilyLit: 16 only_lit: []`, `OK labs/comlab/docs/COMLab_LLD.md:419 FaultFamilyLit doc=16 code=16`, `RESULT: defect gone` |
| 2 | MET | `labs/comlab/tests/unit/test_t_aud_715_family_set.py` failed on base (`2 failed`, lines 54 & 68) and passes after (`2 passed in 0.37s`) |
| 3 | MET | Step 2 `labs/comlab` (`1093 passed, 5 skipped in 9.68s`, exit 0); Step 3 `apps/wired` (`212 passed in 8.12s`, exit 0) |
| 4 | MET | `git diff HEAD --stat` and `git status --porcelain` contain only the paths in `### Files to touch ###` plus `labs/comlab/tests/unit/test_vocabulary.py` (existing test updated in place per R3 / lane rule 18) |

## Decisions the task did not specify
1. **Explicit string `Literal[...]` retained in `response.py`:** R1 states "Where practical, derive the Literal from the enum; otherwise add a test that asserts the two sets are equal." Because `pyright` rejects dynamic `Literal[*...]` expansion and `audit/scratch/D2/d2_enum_diff.py` parses `FaultFamilyLit` via regex `r'"([^"]*)"'` on the AST source of `Literal[...]`, `FaultFamilyLit` keeps explicit string literals and parity is enforced by `test_t_aud_715_family_set.py`.
2. **In-place update to `labs/comlab/tests/unit/test_vocabulary.py`:** Updated `FaultFamily` expected count from `12` to `16` and added the 4 values to `_WIKI_PENDING` (matching `mechanical_wear`, `cam_timing`, `non_starter`), authorised by R3 and lane rule 18 because `OBD_VOCABULARY.md` is outside `### Files to touch ###`.

## Pre-existing changes preserved
None (worktree started clean on `f4b8ee25`).

## Rollback
In this worktree (no commits made): `git restore labs/comlab/comlab/schemas/vocabulary.py labs/comlab/comlab/schemas/response.py labs/comlab/docs/COMLab_LLD.md labs/comlab/tests/unit/test_vocabulary.py` and remove the 3 created files (`labs/comlab/tests/unit/test_t_aud_715_family_set.py`, `apps/wired/audit_tasks/progress_notes/T-AUD-715.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-715.md`).

## Remaining risks or uncertainties
- `labs/comlab/docs/Vocabulary/SEMANTIC_CONTRACT.md:468` and `labs/comlab/docs/Vocabulary/OBD_VOCABULARY.md:257` still list 12 `FaultFamily` values (shown as `DIFF` lines in `F-D2-8.py` output); both files were outside `### Files to touch ###` for this row and remain tracked via `_WIKI_PENDING` in `test_vocabulary.py` for a follow-up doc-sync row.
