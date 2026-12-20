# Result

## Status
completed

## Summary
Implemented T-AUD-1004 so `OV-003` (head gasket / internal coolant leak) requires `COOLANT_LEAK_INTERNAL` chemistry (`GATING`) with `confidence_ceiling: 0.88`, while `OV-001` (classic overheating) carries `ect_c gt 115.0` (`DEFINITIVE`, `OBD_VOCABULARY §23.1`) so severe ECT without coolant chemistry routes to `OV-001` (including under `NORMAL_OPERATION` gas with elevated idle RPM). Added the 4-case test suite `test_t_aud_1004_ov003_needs_coolant_chemistry.py` and re-pinned the two R3-named SUGGESTIVE tests to `EvidenceTier.GATING` (recorded as soft `SCOPE` findings in `T-AUD-1004.blocker.json`).

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | `2026-12-18T21:36:49Z` | `2026-12-18T21:39:58Z` | `3.1` | `ABSENT` |

## Files changed
- `labs/comlab/registry/rules/overheating.json` (MODIFIED: R1 edits to OV-001 and OV-003 only)
- `labs/comlab/registry/tests/test_t_aud_1004_ov003_needs_coolant_chemistry.py` (CREATED: R2 cases a-d)
- `labs/comlab/registry/tests/test_overheating_rules.py` (MODIFIED: R3 re-pin `test_ov003_coolant_leak_internal_suggestive` -> `test_ov003_coolant_leak_internal_gating`)
- `labs/comlab/registry/tests/test_t_aud_1010_ov003_no_p0117.py` (MODIFIED: R3 re-pin `test_ov003_retains_ect_definitive_and_coolant_leak_suggestive` -> `test_ov003_retains_ect_definitive_and_coolant_leak_gating`)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1004.md` (CREATED)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1004.blocker.json` (CREATED: 2 soft `SCOPE` findings per R3)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1004.md` (CREATED)

## Commands executed
- First action & preconditions: `git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD`, precondition file checks, `PYTHONPATH="$PWD\labs\comlab" C:/4DApp/.venv/Scripts/python.exe -c "import registry; print(registry.__file__)"`
- Baseline verification (on `BASE` `ed73c4ef`): steps 1-4 of `### Verification ###` + `git restore labs/comlab/registry/docs/case_library.html`
- Red gate (on `BASE`): `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$PWD\labs\comlab" C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -v --tb=short registry/tests/test_t_aud_1004_ov003_needs_coolant_chemistry.py`
- Post-R1 check (before R3 re-pins): full `labs/comlab` pytest suite confirming only the 2 R3 tests failed (`2 failed, 1328 passed, 5 skipped`)
- Static checks: `py_compile`, `py -m ruff check`, `py -m ruff check --select S --ignore S101`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`, `validate_blocker_record.py`
- Final verification: steps 1-4 of `### Verification ###` + `git restore labs/comlab/registry/docs/case_library.html`

## Validation evidence
- Step 1 (`registry/tests/test_t_aud_1004_ov003_needs_coolant_chemistry.py`):
  - BASE (red gate): `3 failed, 1 passed in 0.72s` — (a) failed (`OV-003: 0.82` scored without coolant chemistry), (b) failed (`assert 'OV-003' == 'OV-001'`), (c) failed (`0.82 != 0.88`), (d) passed.
  - AFTER: `4 passed in 0.45s`
- Step 2 (`labs/comlab` pytest suite):
  - BASE: `1326 passed, 5 skipped in 11.28s`
  - AFTER: `1330 passed, 5 skipped in 10.88s` (`case_library.html` restored via `git restore`)
- Step 3 (`apps/wired` pytest suite):
  - BASE: `325 passed in 44.48s`
  - AFTER: `325 passed in 43.30s`
- Static gates: `py_compile` exit 0, `ruff check` All checks passed, `ruff check --select S --ignore S101` All checks passed, `pyright` 0 errors/warnings, `validate_blocker_record.py` `OK` (`1 record(s), 0 failing`).

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Step 1 `4 passed in 0.45s`; Step 2 `1330 passed, 5 skipped in 10.88s` (base 1326 + 4); Step 3 `325 passed in 43.30s`; Step 4 `git status --porcelain` shows only authorised write scope (commits deferred to Cowork per agy lane override). |
| 2 | MET | Red gate on `BASE` (`ed73c4ef`): (a) failed with `OV-003: 0.82` > `OV-001: 0.8`, (b) failed with `assert 'OV-003' == 'OV-001'`, (d) passed; recorded in `progress_notes/T-AUD-1004.md`. |
| 3 | MET | Only paths named in `### Files to touch ###` plus header-authorised `T-AUD-1004.blocker.json` were modified/created. |

## Decisions the task did not specify
- Rewrote OV-003's description last sentence to state that `COOLANT_LEAK_INTERNAL` is `GATING` (required so severe ECT without coolant chemistry does not claim a head gasket) and that the `0.88` ceiling sits above OV-001's `0.85` (below raw `0.90`).
- Left commits uncommitted on branch `agy/T-AUD-1004` per the agy lane override in `C:\4DApp\.agy\T-AUD-1004.go.txt` (Cowork promotes into `audit-T-AUD-fixes-20261211`).

## Pre-existing changes preserved
None — `git status --porcelain` was empty at `BASE` (`ed73c4ef`).

## Rollback
`git restore labs/comlab/registry/rules/overheating.json labs/comlab/registry/tests/test_overheating_rules.py labs/comlab/registry/tests/test_t_aud_1010_ov003_no_p0117.py` and remove the untracked new test, progress note, blocker JSON, and RESULT files.

## Remaining risks or uncertainties
None in scope. Out-of-scope items (MW-003 cross-family score vs OV-003, OV-001 at ECT 108-115 under `NORMAL_OPERATION` tracked by T-AUD-1020, GASLab triangle gate tracked by T-AUD-1019) remain unchanged.
