# Result

## Status
completed

## Summary
Documented `ERR-CONTRACT-003` (`downstream_trim_role != NONE` when `downstream_o2_present == False`, raised only on the `vehicle_dna` request shape because the `metadata` shape cannot carry sensor flags) in `COMLab_HLD.md` (§4.1 step 1) and both error tables of `COMLab_PRD.md` (§4.2 and §6.2), and added unit tests in `labs/comlab/tests/unit/test_t_aud_717_err_contract_003.py` covering both non-`NONE` roles raising `ERR-CONTRACT-003` and the `NONE`/`False` and non-`NONE`/`True` guards. No production code was changed (per R1), and an in-memory mutant deleting the validator's raise killed both decisive cases.

## Files changed
- `labs/comlab/docs/COMLab_HLD.md` (modified: §4.1 step 1 ERR-CONTRACT list near `ERR-CONTRACT-002`)
- `labs/comlab/docs/COMLab_PRD.md` (modified: §4.2 COMLab gates table and §6.2 error copy map near `ERR-CONTRACT-002`)
- `labs/comlab/tests/unit/test_t_aud_717_err_contract_003.py` (created: 5 unit tests for `ERR-CONTRACT-003` and guards)
- `apps/wired/audit_tasks/progress_notes/T-AUD-717.md` (created: baseline, readiness, mutant, verification gate, code review, time)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-717.md` (created: this result)

No R3 re-pins were required.

## Commands executed
- Baseline git check & UTC clock: `git status --porcelain; git branch --show-current; git rev-parse --short HEAD` (`agy/T-AUD-717`, `0541d451`)
- Preconditions check: `labs/comlab/docs/COMLab_HLD.md`, `labs/comlab/docs/COMLab_PRD.md` → `checked`
- `PYTHONPATH` check: `C:/4DApp/.venv/Scripts/python.exe -c "import comlab; print(comlab.__file__)"` → `C:\4DApp\.agy\T-AUD-717\labs\comlab\comlab\__init__.py`
- Baseline & after doc counts for `ERR-CONTRACT-003` in `COMLab_HLD.md` and `COMLab_PRD.md`
- Baseline & after `labs/comlab` pytest suite: `PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q`
- Scoped pytest: `tests/unit/test_t_aud_717_err_contract_003.py`
- Static checks: `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`
- Deployed-layout import sanity: `from wired import diagnose`
- Lab isolation: `C:/4DApp/.venv/Scripts/python.exe audit/tools/isolation.py`
- In-memory mutant check (deleting `raise ValueError(...)` in `_downstream_trim_role_implies_sensor`)
- Probe (recorded per R1, not a gate): `C:/4DApp/.venv/Scripts/python.exe audit/recheck_20261213/probes_D2/F-D2-12.py`

## Validation evidence
- Verification step 1 (`ERR-CONTRACT-003` occurrences):
  - BASE: `labs/comlab/docs/COMLab_HLD.md:0`, `labs/comlab/docs/COMLab_PRD.md:0`
  - AFTER: `labs/comlab/docs/COMLab_HLD.md:1`, `labs/comlab/docs/COMLab_PRD.md:2` (meets HLD `>= 1`, PRD `>= 2`)
- Verification step 2 (`labs/comlab` pytest suite):
  - BASE: `1293 passed, 5 skipped in 10.76s`
  - AFTER: `1298 passed, 5 skipped in 10.69s` (base + 5 new tests, 0 failed, 0 errors)
- Scoped new test file: `5 passed in 0.47s`
- In-memory mutant (validator raise removed): `2 failed, 3 passed in 0.45s` (`MUTANT_EXIT_CODE: 1`; both decisive parametrized cases failed with `Failed: DID NOT RAISE ValidationError`)
- `py_compile`: exit 0; `ruff check`: `All checks passed!`; `ruff check --select S`: 5 × S101 (`assert`, pytest convention); `pyright`: `0 errors, 0 warnings, 0 informations`
- Deployed-layout import sanity: `diagnose_ok: True`
- `isolation.py`: `violations: 1` (pre-existing `labs/comlab/registry/tests/test_t_aud_775_d8.py:5`, `<= 4`)
- Probe `F-D2-12.py` (after): reports `comlab tests naming ERR-CONTRACT-003: ['labs/comlab/tests/unit/test_t_aud_717_err_contract_003.py']`, `HLD/PRD that name ERR-CONTRACT-003: ['COMLab_HLD.md', 'COMLab_PRD.md']`, and still reports `not through metadata` (the documented design per R1).

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Verification step 1: HLD `1` (`>= 1`), PRD `2` (`>= 2`); step 2: `1298 passed, 5 skipped` (base `1293` + 5 new, no `failed`/`error`); step 3: `git status --porcelain` shows only this task's 5 write-scope paths (commits deferred to Cowork per lane rules). |
| 2 | MET | On BASE, Verification step 1 failed (`0`/`0`). Because R1 forbids changing production code (`_downstream_trim_role_implies_sensor` already raises `ERR-CONTRACT-003` on BASE), R2's mutant check proves the decisive test: deleting the validator's raise fails both decisive cases (`2 failed, 3 passed`, `Failed: DID NOT RAISE ValidationError`). |
| 3 | MET | All 5 modified/created paths are explicitly listed in `### Files to touch ###`; no other files modified or untracked (`case_library.html` untouched). |

## Decisions the task did not specify
- Added a dedicated sibling row for `ERR-CONTRACT-003` immediately below the `ERR-CONTRACT-001`/`002` row in `COMLab_PRD.md` §4.2 (rather than crowding the `001`/`002` cell), so the user-facing copy matches the `002` row style and `grep -c 'ERR-CONTRACT-003'` yields `2` across the two PRD tables.
- Parametrized the decisive test over both non-`NONE` `DownstreamTrimRole` values (`CATALYST_MONITOR_ONLY`, `SECONDARY_FUEL_TRIM`) and added a positive guard for non-`NONE` with `downstream_o2_present=True` alongside the required `NONE`/`False` guard.
- Ran the R2 mutant check in memory rather than writing a scratch file on disk, to comply with the lane rule forbidding writes outside the worktree.

## Pre-existing changes preserved
None; worktree was clean at BASE `0541d451`.

## Rollback
In this worktree (no commits made per lane rules):
- `git restore labs/comlab/docs/COMLab_HLD.md labs/comlab/docs/COMLab_PRD.md`
- Remove untracked `labs/comlab/tests/unit/test_t_aud_717_err_contract_003.py`, `apps/wired/audit_tasks/progress_notes/T-AUD-717.md`, and `apps/wired/audit_tasks/results/RESULT_T-AUD-717.md`.

## Remaining risks or uncertainties
None.
