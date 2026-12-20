# Result

## Status
completed

## Summary
Fixed `VL-003` in `labs/comlab/registry/rules/vacuum_leak.json` per R1: raised its `map_kpa` `gt` `GATING` threshold from `50.0` to `80.0` kPa (P3, near-atmospheric) and changed its `LEAN_MIXTURE` chemistry evidence tier from `DEFINITIVE` to `GATING`. Added the three R2 unit tests in `labs/comlab/registry/tests/test_t_aud_998_vl003_near_atmospheric.py` (verifying red gate on `BASE` and both R1 mutants), re-pinned the two R3 existing tests (`test_vacuum_leak_rules.py` and `test_t_aud_872_vl003_ceiling.py`), and recorded the three soft findings in `apps/wired/audit_tasks/progress_notes/T-AUD-998.blocker.json` (`stopped: false`, validator `OK`).

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-19T18:31:16Z | 2026-12-19T18:33:51Z | 2.6 | ABSENT |

## Files changed
- `labs/comlab/registry/rules/vacuum_leak.json` (MODIFIED: `VL-003` `LEAN_MIXTURE` tier `DEFINITIVE` -> `GATING`, `map_kpa` `gt` value `50.0` -> `80.0`)
- `labs/comlab/registry/tests/test_t_aud_998_vl003_near_atmospheric.py` (CREATED: R2(a), R2(b), R2(c))
- `labs/comlab/registry/tests/test_vacuum_leak_rules.py` (MODIFIED: R3 re-pin for `VL-003` `GATING` chemistry and `80.0` kPa `map_kpa` gate)
- `labs/comlab/registry/tests/test_t_aud_872_vl003_ceiling.py` (MODIFIED: R3 re-pin `map_kpa=60.0` -> `map_kpa=85.0`, keeping `assert vl3 > vl1`)
- `apps/wired/audit_tasks/progress_notes/T-AUD-998.md` (CREATED)
- `apps/wired/audit_tasks/progress_notes/T-AUD-998.blocker.json` (CREATED: 3 soft findings, `stopped: false`)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-998.md` (CREATED)

## Commands executed
- Baseline & preconditions: `git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD`, precondition file checks, `python -c "import registry; print(registry.__file__)"`
- Baseline verification: `pytest -p no:cacheprovider -q` in `labs/comlab/registry` (`829 passed, 5 skipped`), `D8.py` (`NOREPRO D8`), `git restore labs/comlab/registry/docs/case_library.html`
- Red gate on `BASE`: `pytest -p no:cacheprovider -v tests/test_t_aud_998_vl003_near_atmospheric.py` (`2 failed, 1 passed`)
- Pre-R3 suite check: `pytest -p no:cacheprovider -q` (`3 failed, 829 passed, 5 skipped` — only the 3 assertions in the 2 R3 files)
- Static checks: `py_compile` (exit 0), `py -m ruff check` (`All checks passed!`), `py -m ruff check --select S` (only `S101` in test files), `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` (`0 errors, 0 warnings, 0 informations`)
- Blocker validator: `validate_blocker_record.py apps/wired/audit_tasks/progress_notes/T-AUD-998.blocker.json` (`OK`, `1 record(s), 0 failing`)
- Mutant verification: in-memory revert of R1(a) and R1(b) confirmed R2(b) and R2(a) fail respectively
- Final `### Verification ###` steps 1–4

## Validation evidence
- Registry suite (`labs/comlab/registry`, `PYTHONPATH=C:/4DApp/.agy/T-AUD-998/labs/comlab`, `PYTHONDONTWRITEBYTECODE=1`, `pytest -p no:cacheprovider -q`): `832 passed, 5 skipped in 4.84s` (0 failed, 0 errors).
- Probe (`audit/logic_20261213/probes/T-AUD-776/D8.py`): `NOREPRO D8`.
- Red gate on `BASE` (`06a30e4b`):
  - `test_vl003_does_not_score_on_rich_mixture_high_map`: FAILED (`AssertionError: Expected VL-003 score None on RICH_MIXTURE, got 0.9`)
  - `test_vl003_does_not_score_on_lean_elevated_map_60_while_vl001_scores`: FAILED (`AssertionError: Expected VL-003 score None at MAP 60 kPa, got 0.9`)
  - `test_vl003_outscores_vl001_on_lean_near_atmospheric_map_85`: PASSED
- `labs/comlab/registry/docs/case_library.html` restored via `git restore`.

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Verification step 1 prints `832 passed, 5 skipped` (0 failed, 0 errors); step 2 prints `NOREPRO D8`; step 3 restores `case_library.html`; step 4 `git status --porcelain` shows only authorized task files (no commits run per worktree lane rule). |
| 2 | MET | On `BASE` (`06a30e4b`), R2(a) and R2(b) failed with `got 0.9` (assert `is None`), and PIN R2(c) passed (`2 failed, 1 passed`). Failure lines recorded in `T-AUD-998.md`. |
| 3 | MET | Only paths in `### Files to touch ###` plus `T-AUD-998.blocker.json` (authorized by header/lane rules) were written; Cowork commits on promotion per `T-AUD-998.go.txt`. |

## Decisions the task did not specify
- Proceeded despite `D8.py` already printing `NOREPRO D8` on `BASE` (because T-AUD-872 had already resolved `vl1 > vl3`), recording it as a soft `STATE-MISMATCH` finding in `T-AUD-998.blocker.json` because P2 and both decisive R2 tests failed on `BASE`.
- Kept the existing test function name `test_vl003_lean_mixture_definitive` in `test_vacuum_leak_rules.py` while updating its assertion and message to `GATING`, to minimize diff churn.
- Updated the docstring in `test_t_aud_872_vl003_ceiling.py::test_vl003_leads_vl001_on_probe_lean_reading` from `MAP 60` to `MAP 85` to match the R3 re-pin.

## Pre-existing changes preserved
None — worktree started clean at `06a30e4b`.

## Rollback
`git restore labs/comlab/registry/rules/vacuum_leak.json labs/comlab/registry/tests/test_vacuum_leak_rules.py labs/comlab/registry/tests/test_t_aud_872_vl003_ceiling.py` and remove the newly created test, progress note, blocker JSON, and RESULT files.

## Remaining risks or uncertainties
None for this row. `NEW-vacuum_leak-03` (MAP 60 in its notes) remains in `VL-003`'s `passes_cases` per task Context (Cowork re-labels cases after acceptance).
