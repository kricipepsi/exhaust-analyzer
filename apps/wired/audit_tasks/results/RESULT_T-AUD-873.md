# Result

## Status
blocked

## Summary
The R1 fix (the `rpm lt 400` rows of NS-001 and NS-002 changed from SUGGESTIVE to GATING) turns probe D9 to `NOREPRO D9`. The new test fails on BASE for the intended reason and passes after the fix. The fix also fails two accepted wired tests that do not assert the D9 defect: `apps/wired/tests/test_t_coma_3b_cranking_gas.py::test_real_003_flooded_names_ns002` and `::test_case_007_no_fuel_names_ns001`. R3 makes that a hand-back stop (b). The cause: the shim reads rpm only from the freeze frame (`labs/comlab/registry/integration_shim.py:363`), but both corpus cases carry `engine_rpm` under `obd`. Also, REAL-003 has rpm 800. Hard blocker: `progress_notes/T-AUD-873.blocker.json` (validator OK). No commit was made.

## Files changed
- `apps/wired/audit_tasks/progress_notes/T-AUD-873.md` (CREATE, untracked)
- `apps/wired/audit_tasks/progress_notes/T-AUD-873.blocker.json` (CREATE, header-authorised)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-873.md` (CREATE)
- `labs/comlab/registry/rules/non_starter.json`: edited, then restored with `git restore`. The patch is kept at `C:/4DApp/recheck/T-AUD-873/non_starter_rpm_gating.patch`.
- `labs/comlab/registry/tests/test_t_aud_776_d9.py`: written, then moved to `C:/4DApp/recheck/T-AUD-873/` because it is red on BASE.

## Commands executed
First action, Preconditions, Verification steps 1-5 on BASE and again with the patch. Red run of the new test. Attribution run of `test_t_coma_3b_cranking_gas.py` with `non_starter.json` restored. Corpus rpm extraction through `v7.load_corpus`. Blocker validator. Exact outputs are in the progress note.

## Validation evidence
- BASE `57c18af9`: step 1 `REPRO D9 rpm 800 co2 12 -> NS-001 0.8, NS-002 0.8 ...`; step 2 `746 passed, 5 skipped`; step 4 `284 passed`.
- With the patch: step 1 `NOREPRO D9`; step 2 `1 failed, 749 passed, 5 skipped` (`test_ns001_rpm_suggestive`, an R3 re-pin candidate); step 4 `2 failed, 294 passed` (the two T-COMA-3b tests).
- Without the patch: `test_t_coma_3b_cranking_gas.py` gives `5 passed`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | NOT MET | Step 1 reached NOREPRO with the patch, but step 4 had 2 failures; the patch is reverted |
| 2 | MET | The new test failed on BASE with `assert 0.8 is None` for NS-001 and NS-002 (progress note, Red run) |
| 3 | NOT RUN | No commit made |

## Decisions the task did not specify
- Kept the `co2 lt 5.0` row SUGGESTIVE. R1 names only the rpm gate.
- Moved the red-on-BASE test and the reverted patch to `C:/4DApp/recheck/T-AUD-873/`, so that parallel rows on the shared branch do not see this row's failures.
- Registry base count 746, not 744: compared against the measured base.

## Pre-existing changes preserved
I did not touch the files of parallel rows: `apps/ui/ui_payload.py`, `apps/wired/wired/composition.py`, `labs/comlab/comlab/schemas/ingestion.py`, `apps/ui/tests/test_t_aud_677_d2.py`, `apps/wired/tests/test_t_aud_676_d2.py`, `labs/comlab/tests/test_t_aud_778_d4.py`, and progress notes T-AUD-853/855/880. Some were committed by those rows during this session.

## Rollback
Nothing to roll back: no commit, and `non_starter.json` is at BASE. To resume: `git apply C:/4DApp/recheck/T-AUD-873/non_starter_rpm_gating.patch` and copy the archived test back.

## Remaining risks or uncertainties
- Cowork must rule: make the shim read rpm from live OBD `engine_rpm` as well; rule on REAL-003 (`will_not_start` at rpm 800); or authorise re-pinning the T-COMA-3b tests.
- `test_ns001_rpm_suggestive` (and maybe an NS-002 twin) needs the R3 re-pin once the fix proceeds.
- pyright on the new test: NOT RUN (stopped first).

Branch: `audit-T-AUD-fixes-20261211`. `git log --oneline 57c18af9..HEAD` holds only parallel-row commits. This row made none.
