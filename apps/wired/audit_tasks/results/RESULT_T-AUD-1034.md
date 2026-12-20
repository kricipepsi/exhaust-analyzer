# Result

## Status
completed

## Summary
Dropped weak VDS engine-map rows (`majority_share < 0.50`) before the H1 CSV fuel guard in `labs/vinlab/vinlab/decoder.py` so weak non-petrol rows no longer reject petrol VINs (such as real petrol BMW `4USFE43527LY77280`, weak diesel key `FE435` 0.333). Re-pinned `test_weak_diesel_row_does_not_reject`, added `4USFE43527LY77280` to `test_petrol_vin_still_decodes`, and updated the corresponding clauses in `HLD_VINLab.md` and `VIN_VOCABULARY.md`.

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| baseline + edit + verify | 2026-12-19T07:38:54Z | 2026-12-19T07:43:22Z | 4.5 | ABSENT (CLI session does not expose context %) |

## Files changed
- `labs/vinlab/vinlab/decoder.py` (R1)
- `labs/vinlab/tests/unit/test_t_vina_11c_weak_share.py` (R2)
- `labs/vinlab/tests/unit/test_h1_diesel_map_rows.py` (R2)
- `labs/vinlab/docs/HLD_VINLab.md` (R3)
- `labs/vinlab/docs/VIN_VOCABULARY.md` (R3)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1034.md` (progress note)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1034.md` (this result)

## Commands executed
- First action & preconditions: `git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD`, grep count for `"H1 reads a weak row first"`, file existence check, `PYTHONPATH` import check.
- Baseline Verification (on `BASE` `6cdc7410`): Step 1 (`decode('4USFE43527LY77280')`), Step 3 (`labs/vinlab` pytest), Step 4 (`apps/wired` pytest).
- Red gate (R2 tests on `BASE` `decoder.py`): `pytest -p no:cacheprovider -q tests/unit/test_t_vina_11c_weak_share.py tests/unit/test_h1_diesel_map_rows.py --tb=line`.
- Static checks: `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on all 3 touched `.py` files.
- After-edit Verification: Steps 1–5 (`decode('4USFE43527LY77280')`, targeted pytest, full `labs/vinlab` pytest, full `apps/wired` pytest, `git status --porcelain`).

## Validation evidence
- Step 1 (`decode('4USFE43527LY77280')`):
  - Base: `vinlab.decoder.VINDecodeError: Fuel type out of scope`
  - After: `BMW 2007 PARTIAL`
- Step 2 (targeted pytest: `test_t_vina_11c_weak_share.py`, `test_h1_diesel_map_rows.py`):
  - Base (R2 tests before R1): `2 failed, 13 passed in 0.76s` (`test_weak_diesel_row_does_not_reject` and `test_petrol_vin_still_decodes[4USFE43527LY77280]` failed with `VINDecodeError: Fuel type out of scope`)
  - After: `15 passed in 0.77s`
- Step 3 (`labs/vinlab` full pytest):
  - Base: `451 passed, 8 skipped in 9.55s`
  - After: `452 passed, 8 skipped in 8.26s`
- Step 4 (`apps/wired` full pytest):
  - Base: `337 passed in 89.84s (0:01:29)`
  - After: `337 passed in 71.51s (0:01:11)`
- Static checks: `py_compile` exit 0; `ruff check` `All checks passed!`; `ruff check --select S` 0 findings on `decoder.py`; `pyright` `0 errors, 0 warnings, 0 informations`.

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Step 1 prints `BMW 2007 PARTIAL` (was `VINDecodeError: Fuel type out of scope`); Step 2 prints `15 passed in 0.77s`; Step 3 prints `452 passed, 8 skipped in 8.26s` (was `451 passed, 8 skipped`); Step 4 prints `337 passed in 71.51s` (matches `BASE` `337 passed`, 0 failed/error); Step 5 `git status --porcelain` shows only the 7 authorised paths (no commit run per lane rules). |
| 2 | MET | On `BASE` (`6cdc7410`) with R2 tests applied before R1, `pytest` failed both `test_weak_diesel_row_does_not_reject` and `test_petrol_vin_still_decodes[4USFE43527LY77280]` with `vinlab.decoder.VINDecodeError: Fuel type out of scope` (`2 failed, 13 passed in 0.76s`). |
| 3 | MET | `git status --porcelain` confirms only the 7 paths listed in `### Files to touch ###` were modified or created (Cowork commits on promotion per lane rules). |

## Decisions the task did not specify
- Removed the unused `VINDecodeError` import in `labs/vinlab/tests/unit/test_t_vina_11c_weak_share.py` after replacing `test_h1_reads_a_weak_row_first`, and updated the file's module docstring first line to match the new H1 ordering, so `ruff check` passes cleanly.
- Recorded `apps/wired` suite count as `337 passed` (observed on `BASE` `6cdc7410` and after) rather than the `420 passed` "at authoring" figure; 0 tests failed or errored.

## Pre-existing changes preserved
None (`git status --porcelain` was clean on `BASE`).

## Rollback
`git restore labs/vinlab/vinlab/decoder.py labs/vinlab/tests/unit/test_t_vina_11c_weak_share.py labs/vinlab/tests/unit/test_h1_diesel_map_rows.py labs/vinlab/docs/HLD_VINLab.md labs/vinlab/docs/VIN_VOCABULARY.md` and remove the untracked progress note and RESULT file.

## Remaining risks or uncertainties
None.
