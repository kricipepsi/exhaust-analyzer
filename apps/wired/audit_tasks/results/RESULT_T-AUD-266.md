# Result

## Status
completed

## Summary
A technician can now tick a "PIDs $30/$31 not supported by this car" checkbox in the C9 block. When it is ticked, the payload sends `obd.clear_counters_unsupported_bool=True`, wired carries it to COMLab's `OBDLiveDataPayload`, and `_health_confirmation_state` treats the reset-age counters as passed. It does this only when the flag is True/1.0 and both counters are empty. Entered counters always win over the flag. All other C9 checks are unchanged. An empty counter field without the flag still abstains.

Branch: `fix/T-AUD-266`
```
$ git -C repo branch --show-current
fix/T-AUD-266
$ git -C repo log --oneline fix/T-AUD-265..HEAD
b496e0c7 feat(T-AUD-266): C9 counters-unsupported flag skips PID $30/$31 reset age when both are empty
e8e558ba T-AUD-266: task file and sidecar (C9 counters-unsupported flag)
```
(e8e558ba is Cowork's task-file commit, already on the branch at dispatch.)

## Files changed
- `apps/ui/app.py`: checkbox (key `adv_clear_counters_unsupported`, label L1), caption L2 when ticked, module default, widgets entry (R1).
- `apps/ui/ui_payload.py`: `FIELD_HELP["clear_counters_unsupported"]`, payload key on tick, send trigger excludes the flag (R2).
- `apps/wired/wired/composition.py`: carry in `_run_obdlab` (R3).
- `labs/comlab/comlab/schemas/ingestion.py`: `clear_counters_unsupported_bool: bool | None` (R3).
- `labs/comlab/registry/integration_shim.py`: `_PID_DISPATCH` entry and the `counters_ok` gate term (R3, R4).
- NEW tests: `apps/ui/tests/test_t_aud_266_counters_unsupported.py` (5), `apps/wired/tests/test_t_aud_266_counters_flag.py` (2), `labs/comlab/registry/tests/test_t_aud_266_c9_counters_unsupported.py` (5).
- `apps/wired/audit_tasks/progress_notes/T-AUD-266.md`, this RESULT (not committed; Cowork commits after review).

## Commands executed
First action and Preconditions; Verification steps 2-4 before any edit; step 1 red; edits; step 1 green; four shim mutants (a Python script that rewrites the file, runs pytest on the shim test file, then restores it); Verification steps 1-5; `ruff --select S`; pyright (also on a base copy under `C:/4DApp/recheck/t266/`); import sanity; anti-orphan grep.

## Validation evidence
- Before: `131 passed` / `198 passed` / `965 passed, 5 skipped` (P1-P3 reproduced).
- Red: `8 failed, 4 passed` (intended reasons, listed in the note).
- After: step 1 `12 passed`; step 2 `136 passed`; step 3 `200 passed`; step 4 `970 passed, 5 skipped`; step 5 `All checks passed!`.
- Previous decisive failure absent: flag + no counters + healthy now returns `SYSTEM_HEALTH_CONFIRMED` (it returned ABSTAIN on the base).

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | step 1 `12 passed in 1.81s`, no failed/error |
| 2 | MET | step 2 `136 passed` = 131 + 5 |
| 3 | MET | step 3 `200 passed` = 198 + 2 |
| 4 | MET | step 4 `970 passed, 5 skipped` = 965 + 5 |
| 5 | MET | step 5 `All checks passed!` |
| 6 | MET | M0-M3 each give `1 failed, 4 passed`, failing only the named test (note § Mutation runs) |

## Decisions the task did not specify
- The flag alone does not trigger sending the `obd` block (excluded from the send condition, as `number_of_banks` is). Reason: R4 says the flag alone is not C9 data, and a lone flag would otherwise run OBDLab with no measured value.
- The UI test file adds `apps/ui` to `sys.path`, because Verification step 1 runs from the repo root, where `ui_payload` cannot be imported.
- The FIELD_HELP entry uses `options=["Checked", "Unchecked"]`, as the other checkbox entries do, so the tooltip does not print a `None–None` range.
- I added two tests beyond R5: `test_help_names_both_pids` and `test_flag_dispatches_from_obd`, plus `test_absent_flag_stays_none` in wired.
- Guard tests 4n/4r were not modified, because both stayed green without a registration.

## Pre-existing changes preserved
` M apps/wired/audit_tasks/DISPATCH.md` (Cowork's dispatch edit) left as found and not staged. First Action deviation: the `adv_km_since_clear` count is 3, not 2 (the module default at line 142). Recorded as SOFT.

## Rollback
`git -C repo revert b496e0c7` on `fix/T-AUD-266`, or reset the branch to e8e558ba. Do not touch `main`.

## Remaining risks or uncertainties
- pyright shows 6 errors in composition.py. They are pre-existing: the base copy shows the same 6, and the new line adds none.
- The session clock gives 4 minutes from first action to commit. I recorded it as measured.
