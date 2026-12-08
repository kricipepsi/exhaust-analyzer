# T-AUD-266 progress note: C9 counters-unsupported flag

## Readiness challenge
(a) Starting state: MATCHES with two soft deviations. Branch `fix/T-AUD-266`, HEAD e8e558ba (task-file commit on top of base fix/T-AUD-265 = 521d3819). P1 `131 passed`, P2 `198 passed`, P3 `965 passed, 5 skipped` reproduced. Deviations: `grep -c adv_km_since_clear apps/ui/app.py` prints 3, not 2 (the third hit is the module-level `adv_km_since_clear = None` at line 142); `git status --porcelain` shows ` M apps/wired/audit_tasks/DISPATCH.md` (Cowork's dispatch edit, preserved and not committed).
(b) The new tests fail before the code exists for the intended reason (shim: CONFIRMED expected, ABSTAIN returned because counters are None; payload: key absent; wired: field absent on OBDLiveDataPayload; AppTest: checkbox absent). Red run recorded below.
(c) Decisive value derived independently: _C9_HEALTHY minus the two counters plus flag 1.0 -> all R4 conditions hold (readiness 1.0, DTCs 0, margin 20 >= 10, trims 0, delta 0 <= 5) -> SYSTEM_HEALTH_CONFIRMED; same without flag -> counters None -> ABSTAIN. Tests assert exactly these.
(d) No contradiction prevents implementation. R1-R5 fix every choice.
(e) Teach-back: a ticked "PIDs $30/$31 not supported" box sends obd.clear_counters_unsupported_bool=True through wired and COMLab, and the C9 gate then treats the two reset-age counters as passed only when both are absent. The decisive check is the shim test pair: flag + no counters + healthy confirms, no flag + no counters abstains, and entered counters or bad readiness still abstain.

## Assumptions worked past
- First action count 3 vs 2: SOFT, the extra hit is the module-level default; the anchor exists where R1 says. Settled by `grep -n adv_km_since_clear apps/ui/app.py` (lines 142, 766, 903).
- DISPATCH.md modification is pre-existing (Cowork). Preserved, not staged.

## Signatures and boundaries
- No new function. `_health_confirmation_state(obs: _Observation) -> HealthConfirmationState | None` unchanged signature.
- New fields: `OBDLiveDataPayload.clear_counters_unsupported_bool: bool | None = None`; `_PID_DISPATCH["clear_counters_unsupported_bool"]`; `FIELD_HELP["clear_counters_unsupported"]`; widget key `clear_counters_unsupported`.
- Boundaries: flag None/absent (unticked) -> no skip; flag True/1.0 with one counter entered -> counters must pass on their values; flag only, no other C9 data -> shim returns None (flag not in the early-return check).
- Verification step 1 runs from the repo root, where `apps/ui` is not on `sys.path`. The new UI test inserts its own `apps/ui` dir before importing `ui_payload`, so step 1 collects it (the first red run failed with `ModuleNotFoundError: No module named 'ui_payload'`).
- The flag alone does not make the UI send an `obd` block: like `number_of_banks`, it is excluded from the "a live OBD value is typed" send trigger. Reason: R4 says the flag alone is not C9 data; a lone flag would otherwise start OBDLab with no measured value.

## Red run (before code)
`8 failed, 4 passed`. Failures: KeyError on the payload key and FIELD_HELP; AppTest found no checkbox; `OBDLiveDataPayload` has no attribute; the shim returned ABSTAIN where CONFIRMED was expected; `_PID_DISPATCH` KeyError. The 4 that passed are the absence PIN (unticked -> no key) and the three mutant-killers, which pass on the base by design and are proved by the mutant runs below.

## Mutation runs (criterion 6), shim test file only
| mutant | output line | killed by |
|---|---|---|
| M0 no skip (base gate) | `1 failed, 4 passed` FAILED test_flag_without_counters_confirms | test_flag_without_counters_confirms |
| M1 skip without the flag | `1 failed, 4 passed` FAILED test_no_flag_without_counters_abstains | test_no_flag_without_counters_abstains |
| M2 flag overrides entered counters | `1 failed, 4 passed` FAILED test_entered_counters_win_over_flag | test_entered_counters_win_over_flag |
| M3 flag bypasses readiness | `1 failed, 4 passed` FAILED test_flag_does_not_bypass_readiness | test_flag_does_not_bypass_readiness |
The file was restored from memory after each run; `git diff --stat` on the shim was unchanged afterwards (8 insertions, 4 deletions).

## VERIFICATION GATE
| step | expected | printed |
|---|---|---|
| 1 | `<n> passed` | `12 passed in 1.81s` (n = 12: UI 5, wired 2, COMLab 5) |
| 2 | `136 passed` (131 + 5) | `136 passed in 10.52s` |
| 3 | `200 passed` (198 + 2) | `200 passed in 8.07s` |
| 4 | `970 passed, 5 skipped` (965 + 5) | `970 passed, 5 skipped in 9.32s`; case_library.html restored |
| 5 | `All checks passed!` | `All checks passed!` |
Status after: only the write scope plus Cowork's pre-existing ` M apps/wired/audit_tasks/DISPATCH.md`.
Previous decisive failure absent: `test_flag_without_counters_confirms` (ABSTAIN on base) now passes.
Extra gates: import sanity `import ok`; `ruff --select S` 1 production hit (app.py S110), also present on the base; the rest are S101 asserts in tests. pyright: 6 errors in composition.py, 6 on the base copy too (lines 270, 638-648); none on the new line 650. Anti-orphan: the new payload field is read by `_health_confirmation_state` via `_PID_DISPATCH`; the widget key is read by `build_diagnose_payload`; the FIELD_HELP entry is read by app.py.

## CODE REVIEW
- Scope: every changed line traces to R1-R5. Out-of-scope items untouched (5/200 thresholds and AND unchanged; no PID $4E; no v3 reports).
- Contracts: the new mirror field and composition line carry the C9 consumer comment, as their neighbours do.
- Fail closed: no flag -> unchanged gate; flag + one entered counter -> the counters must pass on their values; the flag is not in the early `return None` check.
- Guard tests 4n/4r needed no registration (both suites green unchanged). Not modified.
- Verdict: CLEAN.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to commit | 2026-12-08T14:28:02Z | 2026-12-08T14:32:45Z | 4 | ABSENT |
Minutes computed with `date -u` arithmetic. The clock reading looks short against the work done; it is recorded as measured.
