# Result

## Status
completed

## Summary
Implemented per-vehicle curb (`idle_rpm_low`) and high-idle (`idle_rpm_high`) RPM bucketing with default fallback bands (`[650, 900]` and `[2500, 3000]`) and the `2000` RPM EU high-idle floor across `ObdLabDnaView`, `apps/wired/wired/composition.py`, `state_bucketing.py`, `obd_translation_rules.yaml`, and `vocabulary.py`, and added/updated the R5 unit, DNA-view, logset, and wired composition tests.

phase | start (UTC) | end (UTC) | minutes | context at end
---|---|---|---|---
implement+verify | 2026-12-07T15:06:58Z | 2026-12-07T15:11:24Z | 4.43 | ABSENT

## Files changed
- `labs/obdlab/obdlab/schemas/dna_view.py` (modified — added `idle_rpm_low` and `idle_rpm_high` to `ObdLabDnaView`)
- `labs/obdlab/obdlab/core/state_bucketing.py` (modified — added `_DNA_FIELDS`, `fallback` -> `BETWEEN` handling, `AT_LEAST` operator, updated `compute_bucket` docstring)
- `labs/obdlab/obdlab/config/obd_translation_rules.yaml` (modified — updated `STABILIZED_IDLE` and `REGULATORY_HIGH_IDLE` RPM conditions and added `source` note)
- `labs/obdlab/obdlab/schemas/vocabulary.py` (modified — updated `RpmStateBucket` comments for `STABILIZED_IDLE` and `REGULATORY_HIGH_IDLE`)
- `labs/obdlab/tests/unit/test_state_bucketing.py` (created — 7 R5 unit tests)
- `labs/obdlab/tests/unit/test_dna_view.py` (modified — added `"idle_rpm_low"` and `"idle_rpm_high"` to `expected`)
- `labs/obdlab/tests/pid_logset/logset.json` (modified — `pid_case_18_maf_contamination` `engine_rpm` `2400` -> `2700`)
- `apps/wired/wired/composition.py` (modified — passed `idle_rpm_low` and `idle_rpm_high` in `_build_obd_dna_view`)
- `apps/wired/tests/test_composition.py` (modified — added `test_obd_dna_view_carries_idle_speeds`)
- `apps/wired/audit_tasks/progress_notes/T-AUD-128.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-128.md` (created)
- `C:/4DApp/recheck/T-AUD-128/after.json` (created by Verification step 4)

## Commands executed
- Baseline First action, Preconditions, and Verification steps 1–2 (`557 passed, 2 skipped`; wired `193 passed`; ui `80 passed`)
- Red-gate scoped pytest on `test_state_bucketing.py`, `test_dna_view.py`, and `test_composition.py` (`test_curb_idle_per_vehicle_dna_value`, `test_high_idle_default_excludes_2400_when_view_none`, `test_obd_lab_dna_view_fields`, and `test_obd_dna_view_carries_idle_speeds` failed as intended)
- Mutant runs M1–M4 against `test_state_bucketing.py` and `test_composition.py` (each reverted immediately after observing failure)
- Final Verification steps 1–4 + `git status --porcelain`

## Validation evidence
- Step 1 (`labs/obdlab` pytest): `564 passed, 2 skipped in 1.91s` (before: `557 passed, 2 skipped in 1.81s`; previous red-gate failures in `test_state_bucketing.py` and `test_dna_view.py` now pass)
- Step 2 (`apps/wired/tests` and `apps/ui` pytest): `194 passed in 10.63s` (before: `193 passed in 10.90s`; `test_obd_dna_view_carries_idle_speeds` now passes) and `80 passed in 8.08s` (before: `80 passed in 8.20s`)
- Step 3 (`ruff check --no-cache` on the 7 touched `.py` files): `All checks passed!`
- Step 4 (`verdicts.py` -> `C:/4DApp/recheck/T-AUD-128/after.json`, then `corpus_delta.py`):
  `changed 0 of 314`
  `family accuracy 223 of 314 (before 223)`
  `gained 0 lost 0`

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Verification step 1 prints `564 passed, 2 skipped in 1.91s` (P1 after), covering the 7 new tests in `test_state_bucketing.py`, updated `test_obd_lab_dna_view_fields`, and updated `pid_case_18_maf_contamination`. |
| 2 | MET | Verification step 2 prints `194 passed in 10.63s` (`apps/wired/tests`) and `80 passed in 8.08s` (`apps/ui`), matching P2 after with no `failed` or `error`. |
| 3 | MET | Verification step 3 prints `All checks passed!`. |
| 4 | MET | Verification step 4 prints `changed 0 of 314`, `family accuracy 223 of 314 (before 223)`, and `gained 0 lost 0`. |
| 5 | MET | Mutants M1–M4 all failed their targeted tests (M1: test 3 + test 1 failed; M2: all 7 failed including test 5; M3: test 6 failed; M4: `test_obd_dna_view_carries_idle_speeds` failed), each reverted and recorded in `apps/wired/audit_tasks/progress_notes/T-AUD-128.md`. |

## Decisions the task did not specify
- `grep -c "stress_idle_rpm_target" labs/obdlab/obdlab/core/state_bucketing.py` printed `3` (2 docstring lines + 1 tuple literal in `_condition_matches`) rather than `1`; applied R3 to the module-level `_DNA_FIELDS` constant and `_condition_matches` (the helper called by `_rule_matches` where the one-name tuple resided).
- In `tests/unit/test_state_bucketing.py`, tests 1 and 2 set `caplog.set_level(logging.INFO)` so `bucket_fallback` (`logger.info`) would actually be captured if emitted.

## Pre-existing changes preserved
Working tree started clean on `agy/T-AUD-128`; no unrelated files were modified.

## Rollback
In Cowork/git lane: `git restore` the 8 modified tracked files and remove `labs/obdlab/tests/unit/test_state_bucketing.py`, `apps/wired/audit_tasks/progress_notes/T-AUD-128.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-128.md`, and `C:/4DApp/recheck/T-AUD-128/after.json`.

## Remaining risks or uncertainties
None.
