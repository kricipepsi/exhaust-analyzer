# T-AUD-715 — Progress Note (comlab family set, F-D2-8)

## Baseline

- Start UTC: `2026-12-13T23:09:13Z`
- Branch: `agy/T-AUD-715` (worktree; expected per lane rules)
- `BASE`: `f4b8ee25`
- `git status --porcelain`: empty (clean)
- Preconditions: `checked` (all 4 files present)
- Anchors:
  - `labs/comlab/comlab/schemas/vocabulary.py:218`: `class FaultFamily(StrEnum):` (12 values)
  - `labs/comlab/comlab/schemas/response.py:34`: `FaultFamilyLit = Literal[  # lld: §3.3 FaultFamilyLit` (16 values)
  - `labs/comlab/docs/COMLab_LLD.md:419`: `FaultFamilyLit = Literal[...]` (12 values)

Baseline probe `F-D2-8.py`:
```text
kg dir exists: False | FaultFamily: 12 | FaultFamilyLit: 16 only_lit: ['charging_system', 'invalid_input', 'overheating', 'vacuum_leak']
OK      labs/comlab/docs/Vocabulary/SEMANTIC_CONTRACT.md:468 FaultFamily doc=12 code=12 @ labs\comlab\comlab\schemas\vocabulary.py:218
OK      labs/comlab/docs/Vocabulary/OBD_VOCABULARY.md:257 FaultFamily doc=12 code=12 @ labs\comlab\comlab\schemas\vocabulary.py:218
DIFF    labs/comlab/docs/COMLab_LLD.md:419 FaultFamilyLit doc=12 code=16 @ labs\comlab\comlab\schemas\response.py:34 only_code=['invalid_input', 'vacuum_leak', 'overheating', 'charging_system']
RESULT: PARTLY: KG files gone; FaultFamily 12 vs FaultFamilyLit 16 vs docs 12 remains
```

Red-gate run on base (`tests/unit/test_t_aud_715_family_set.py`, 2 failed):
- `tests/unit/test_t_aud_715_family_set.py:54`: `AssertionError: FaultFamily enum vs FaultFamilyLit drift: only_enum=[], only_lit=['charging_system', 'invalid_input', 'overheating', 'vacuum_leak']`
- `tests/unit/test_t_aud_715_family_set.py:68`: `AssertionError` — `COMLab_LLD.md` `FaultFamilyLit` missing `'overheating'`, `'vacuum_leak'`, `'invalid_input'`, `'charging_system'`

## Readiness challenge

- (a) Starting state matches task: `BASE` `f4b8ee25` is clean on worktree branch `agy/T-AUD-715`, `FaultFamily` has 12 values, `FaultFamilyLit` has 16 values (`only_lit: ['charging_system', 'invalid_input', 'overheating', 'vacuum_leak']`), and `COMLab_LLD.md:419` lists 12 values.
- (b) Test fails for intended reason: both tests in `labs/comlab/tests/unit/test_t_aud_715_family_set.py` fail on the base with the exact 4 missing values (`charging_system`, `invalid_input`, `overheating`, `vacuum_leak`).
- (c) Independently derived decisive expected value compared with test: `registry/schema_v2.py` (`FaultFamily`) and `comlab/schemas/response.py` (`FaultFamilyLit`) both define the same 16 families (12 original + `invalid_input`, `vacuum_leak`, `overheating`, `charging_system`), matching `EXPECTED_FAULT_FAMILIES` in the test and `P0` in the task.
- (d) No contradiction or missing decision prevents implementation: `labs/comlab/tests/unit/test_vocabulary.py:41` pins `FaultFamily` count to 12 and checks `OBD_VOCABULARY.md` via `_WIKI_PENDING`; updating it in place is authorised by R3 and lane rule 18.
- (e) Teach-back: We align `comlab.schemas.vocabulary.FaultFamily`, `comlab.schemas.response.FaultFamilyLit`, and `labs/comlab/docs/COMLab_LLD.md` around the single 16-member fault-family set, adding `# consumer:` comments for the 4 newly added enum members and updating `test_vocabulary.py` in place. The decisive checks are `F-D2-8.py` reporting `RESULT: defect gone` (enum 16, Literal 16, LLD doc 16), the new `test_t_aud_715_family_set.py` passing, and both `labs/comlab` and `apps/wired` pytest suites passing.

## Assumptions worked past

1. **Keeping `FaultFamilyLit` as explicit string `Literal[...]` (per R1 "Where practical, derive the Literal from the enum; otherwise add a test that asserts the two sets are equal"):** Python static type checking (`pyright`) rejects dynamic `Literal[*...]` expansion, and `audit/scratch/D2/d2_enum_diff.py` parses `FaultFamilyLit` via regex `r'"([^"]*)"'` on the AST source of `Literal[...]`. Keeping explicit string literals in `response.py` with a cross-reference comment to `FaultFamily` and enforcing equality in `test_t_aud_715_family_set.py` satisfies pyright, Pydantic v2, `d2_enum_diff.py`, and R1.
2. **Updating `labs/comlab/tests/unit/test_vocabulary.py` in place:** `test_vocabulary.py:41` pins `(V.FaultFamily, OBD, 12)` and asserts every non-`_WIKI_PENDING` value appears in `OBD_VOCABULARY.md` (which is not in `### Files to touch ###`). Per R3 and lane rule 18, update count `12 -> 16` and add the 4 values to `_WIKI_PENDING` (matching the existing `mechanical_wear`/`cam_timing`/`non_starter` pattern), keeping every other assertion intact.

## VERIFICATION GATE

- **Step 1 (`F-D2-8.py`, `PYTHONPATH=C:\4DApp\.agy\T-AUD-715\labs\comlab`):** PASS (exit 0)
  ```text
  kg dir exists: False | FaultFamily: 16 | FaultFamilyLit: 16 only_lit: []
  DIFF    labs/comlab/docs/Vocabulary/SEMANTIC_CONTRACT.md:468 FaultFamily doc=12 code=16 @ labs\comlab\comlab\schemas\vocabulary.py:218 only_code=['invalid_input', 'vacuum_leak', 'overheating', 'charging_system']
  DIFF    labs/comlab/docs/Vocabulary/OBD_VOCABULARY.md:257 FaultFamily doc=12 code=16 @ labs\comlab\comlab\schemas\vocabulary.py:218 only_code=['invalid_input', 'vacuum_leak', 'overheating', 'charging_system']
  OK      labs/comlab/docs/COMLab_LLD.md:419 FaultFamilyLit doc=16 code=16 @ labs\comlab\comlab\schemas\response.py:34
  RESULT: defect gone
  ```
- **NEW test (`labs/comlab/tests/unit/test_t_aud_715_family_set.py`):** PASS (`2 passed in 0.37s`; previously failed on base with `2 failed`)
- **Step 2 (`labs/comlab` pytest `registry tests` + `git restore labs/comlab/registry/docs/case_library.html`):** PASS (`1093 passed, 5 skipped in 9.68s`, exit 0)
- **Step 3 (`apps/wired` pytest, `PYTHONPATH=C:\4DApp\.agy\T-AUD-715\labs\comlab`):** PASS (`212 passed in 8.12s`, exit 0)
- **Inner-loop lint & typecheck:**
  - `py_compile` on all 4 touched `.py` files: PASS (exit 0)
  - `py -m ruff check`: PASS (`All checks passed!`, exit 0)
  - `py -m ruff check --select S`: 0 findings on production files (`vocabulary.py`, `response.py`); S101 (`assert`) only in test files
  - `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`: PASS (`0 errors, 0 warnings, 0 informations`, exit 0)
- **Step 4 (`git diff HEAD --stat` & `git status --porcelain`):** confirmed only authorized paths modified/created (see RESULT).
- **Verdict:** `CLEAN`

## CODE REVIEW

1. **Scope (BLOCKING):** PASS — only the task's `### Files to touch ###` plus `labs/comlab/tests/unit/test_vocabulary.py` (existing test pinning the old 12-member count, authorised by R3 and lane rule 18) were touched. No drive-by refactors.
2. **Contracts (BLOCKING):** PASS — all 4 new `FaultFamily` members (`INVALID_INPUT`, `VACUUM_LEAK`, `OVERHEATING`, `CHARGING_SYSTEM`) carry inline `# consumer:` comments naming live emitting sites (`lab_pipeline_aggregator.py:295`, `delta_engine.py:543`, `fault_atlas_router.py:324`, and the 4 `registry/rules/*.json` files).
3. **Provenance (BLOCKING):** PASS — no uncited numeric literals introduced; enum count `16` cites LLD §3.1/§3.3 and `T-AUD-715`.
4. **Boundaries (BLOCKING):** PASS — no cross-lab imports added; `FaultFamily` and `FaultFamilyLit` remain within `comlab.schemas`.
5. **Tests:** PASS — unit tests use no network, failed on base for the exact defect (red gate), and pass after.
6. **Structural craft:** PASS — `FaultFamilyLit` stays explicit `Literal[...]` (preserving `pyright`, Pydantic v2, `get_args`, and `d2_enum_diff.py` compatibility) while parity with `FaultFamily` and `COMLab_LLD.md` is mechanically enforced by `test_t_aud_715_family_set.py`.

## Time

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | `2026-12-13T23:09:13Z` | `2026-12-13T23:11:43Z` | `2.5` | `ABSENT` |
