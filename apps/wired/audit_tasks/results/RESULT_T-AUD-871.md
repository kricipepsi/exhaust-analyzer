# Result

T-AUD-871 (T-AUD-776 D7): SF-009 abstains on the heater DTC P0053, so SF-007 leads `sensor_fault`.

## Status
completed

## Summary
SF-009 in `labs/comlab/registry/rules/sensor_fault.json` gets one `dtc_evidence` row
`{"dtc_codes": ["P0053"], "strategy": "none_present", "tier": "GATING", "wiki_ref": "DTC_VOCABULARY \u00a74"}`, in the form
of the SF-001 row at `:28-35`. Its description gets one clause: "A heater DTC (P0053) routes to SF-007." No weight,
ceiling or gate value changed. With P0053 and o2_voltage 0.1 V, SF-009 is no longer scored and SF-007 (0.70) wins. The probe
now prints `NOREPRO D7`. One existing pin was re-pinned under R3 in a separate commit (soft SCOPE finding, recorded in
`progress_notes/T-AUD-871.blocker.json`, validator `OK`).

## Files changed
- `labs/comlab/registry/rules/sensor_fault.json`: R1 row and description clause (commit `9c854b70`)
- `labs/comlab/registry/tests/test_t_aud_776_d7.py`: NEW, decisive and guard tests (commit `9c854b70`)
- `labs/comlab/registry/tests/test_t_aud_108_o2_dtc_ranking.py`: R3 re-pin. The SF-009 case of
  `test_o2_circuit_dtc_rows_exact` moved to the new `test_sf009_dtc_rows_exact`, which pins the exact two rows (commit `cff818e7`)
- `apps/wired/audit_tasks/progress_notes/T-AUD-871.md`, `T-AUD-871.blocker.json`, this RESULT (commit 3)

## Commands executed
- First action, Preconditions and Verification steps 1-4 on BASE `28666d97` (output in the note's Baseline section)
- `pytest -q tests/test_t_aud_776_d7.py` on BASE (red), then after R1
- Verification steps 1-4 after the fix
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath ...` on the touched `.py` files
- `validate_blocker_record.py progress_notes/T-AUD-871.blocker.json` -> `OK`

## Validation evidence
- Step 1: BASE `REPRO D7 P0053 + o2 0.1 V -> SF-009 0.82 > SF-007 0.7000000000000001 ...`; after: `NOREPRO D7`.
- Step 2: BASE `765 passed, 5 skipped in 7.67s`; after: `767 passed, 5 skipped in 7.28s` (765 + 2 new; the re-pin is net 0). No `failed` or `error`.
- Step 3: no output.
- Step 4 after the commits (none of these lines belong to this row except its uncommitted note, blocker and result, which commit 3 adds):
```
 M apps/ui/app.py
 M labs/gaslab/gaslab/rule_engine.py
?? apps/ui/tests/test_t_aud_780_d4.py
?? apps/wired/audit_tasks/progress_notes/T-AUD-871.blocker.json
?? apps/wired/audit_tasks/progress_notes/T-AUD-871.md
?? apps/wired/audit_tasks/progress_notes/T-AUD-884.blocker.json
?? apps/wired/audit_tasks/progress_notes/T-AUD-884.md
?? apps/wired/audit_tasks/progress_notes/T-AUD-888.md
?? apps/wired/audit_tasks/progress_notes/T-AUD-890.md
?? labs/gaslab/tests/test_t_aud_673_d17.py
```
  Parallel-row lines: `apps/ui/app.py`, `apps/ui/tests/test_t_aud_780_d4.py`, `labs/gaslab/gaslab/rule_engine.py`,
  `labs/gaslab/tests/test_t_aud_673_d17.py`, and the T-AUD-884/888/890 notes. Earlier lines `labs/comlab/comlab/core/fault_atlas_router.py`
  and `labs/comlab/tests/test_t_aud_671_d15.py` were also from a parallel row. This row left them all alone.
- Previous decisive failure absent: the R2 decisive test on BASE failed with
  `AssertionError: assert 'SF-009' not in {'SF-007', 'SF-009'}`; after R1 it passes.
- Lint: ruff clean; `--select S` only S101 (pytest asserts); pyright 0 errors in the new file, 1 pre-existing error at
  `test_t_aud_108_o2_dtc_ranking.py:30` (line not changed by this row).

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | Verification steps 1-4 above: `NOREPRO D7`, `767 passed, 5 skipped`, restore silent, no line for this row's code files |
| 2 | MET | On BASE: `test_p0053_sf007_leads_and_sf009_abstains` failed, `assert 'SF-009' not in {'SF-007', 'SF-009'}` (`1 failed, 1 passed`). This is the R2 mutant (R1 reverted) |
| 3 | MET | `git show --stat 9c854b70 cff818e7`: only `sensor_fault.json`, `test_t_aud_776_d7.py`, and the R3 re-pin `test_t_aud_108_o2_dtc_ranking.py` |

## Decisions the task did not specify
- R3 applicability: `test_o2_circuit_dtc_rows_exact[SF-009]` pinned SF-009 to exactly its pre-fix single DTC row, which is
  the D7 defect state. I treated it as an R3 re-pin (soft SCOPE in the blocker record), not a stop (b).
- Re-pin form: I moved the SF-009 case out of the single-row parametrize into a dedicated exact two-row test. I did not
  loosen the shared assertion, so the other three rules keep their exact one-row pins.
- "SF-007 leads `sensor_fault`" is tested as the registry router's `winner_rule_id == "SF-007"`, with SF-009 absent from `scored_rules`.
- The R2 mutant: the BASE red run is the mutant (R1 reverted, test present). I did not run a separate hand-made revert.
- Verification step 2 has a 600 s timeout, above the 5-minute limit. I ran it literally, and the suite took about 8 s.
- The blocker JSON is committed with the note in commit 3.

## Pre-existing changes preserved
I did not touch the parallel rows' files listed under Step 4. `case_library.html` was restored after each suite run.

## Rollback
`git -C C:/4DApp/repo revert cff818e7 9c854b70` on `audit-T-AUD-fixes-20261211` (re-pin first, then the fix).

## Remaining risks or uncertainties
- If Cowork rules that the 108 pin is not an R3 case, revert `cff818e7` alone and rule on the spec.
- With P0053 **and** P0131 together, SF-009 now abstains too (the GATING row excludes it). R1 mandates this, and it is not tested further here.
- The claim registers and wiki audit CSVs are not resynced (out of scope; Cowork's).

## Branch and log
```
$ git -C C:/4DApp/repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C C:/4DApp/repo log --oneline 28666d97..HEAD
cff818e7 test(T-AUD-871): R3 re-pin test_t_aud_108_o2_dtc_ranking::test_o2_circuit_dtc_rows_exact SF-009 case to two-row form (new test_sf009_dtc_rows_exact)
9c854b70 fix(T-AUD-871): SF-009 abstains on heater DTC P0053 so SF-007 leads (T-AUD-776 D7)
```
(plus commit 3, the note, blocker record and this RESULT)
