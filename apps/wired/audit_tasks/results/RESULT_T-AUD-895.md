# Result

## Status
partial

The code fix and the tests are done and green. Verification step 1 (probe `NOREPRO D4`) is NOT MET because of a spec
defect, recorded soft in `progress_notes/T-AUD-895.blocker.json`: the probe sends no OBD input, so no correct fix can
change its output.

## Summary
`_diagnose` now writes a valid `number_of_banks` override into a copy of `obd_inputs` when an OBD dict is sent, and it
keeps the `vin_dna` write. The bank-2 required-key gate (`_obd_required_keys`) and OBDLab now see the override. The
`# consumer:` comment names these real readers; the comment on the `vin_dna` write no longer claims a GASLab consumer.

## Files changed
- `apps/wired/wired/composition.py` (`:211-218`, R1)
- `apps/wired/tests/test_t_aud_676_d4.py` (NEW, R2: 1 decisive case, 2 guards)
- `apps/wired/audit_tasks/progress_notes/T-AUD-895.md`, `T-AUD-895.blocker.json`, this RESULT

## Commands executed
- First action, Preconditions, Verification 1-3 on BASE and after (outputs in the note).
- `pytest -q tests/test_t_aud_676_d4.py` on BASE code (red) and after (green, with `test_t_aud_260_bank_override.py`: 6 passed).
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright` (BASE copy and edited file),
  deployed-layout import, `audit/tools/isolation.py`.

## Validation evidence
- V1: `REPRO D4 override number_of_banks 1 vs 2 changes only ['.user_input_echo_audit.groups[0].fields.override_number_of_banks'] ...` (base and after).
- V1 with the `OBD` fixture added to the probe input: override 1 gives `Enter: pid_wideband_equivalence_ratio`;
  override 2 gives `Enter: pid_wideband_equivalence_ratio, shrtft2, longft2`.
- V2: base `316 passed in 75.87s`; after `319 passed in 70.92s` (316 + 3 NEW), no failed, no error.
- V3: after commit 1, no line for this row's code files. Lines from parallel rows: `M  apps/wired/audit_tasks/results/RESULT_T-AUD-900.md`,
  `?? apps/wired/audit_tasks/progress_notes/T-AUD-893.{md,blocker.json}`, `?? apps/wired/audit_tasks/results/RESULT_T-AUD-893.md`
  (left alone; some were committed by their rows during this run).
- Red line on BASE: `E AssertionError: assert 'MW-006' == 'OBD_INPUT_INCOMPLETE'` (1 failed, 2 passed).
- pyright: the same 7 errors as BASE (line numbers +4), 0 in the NEW test. ruff: clean; `--select S` gives S101 on test
  asserts only. Import: `import ok`. Isolation: `violations: 0`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | NOT MET | V2 and V3 print their after-state; V1 still prints `REPRO D4`, because the probe sends no `obd` key (`grep -n '"obd"' audit/logic_20261213/probes/T-AUD-676/D4.py` gives no match). Soft UNSATISFIABLE finding |
| 2 | MET | decisive case fails on BASE with `assert 'MW-006' == 'OBD_INPUT_INCOMPLETE'`; guards pass on BASE |
| 3 | MET | `git show --stat fb31ddbf`: only `apps/wired/wired/composition.py` and `apps/wired/tests/test_t_aud_676_d4.py` |

## Decisions the task did not specify
- I did not build an OBD dict from the override when no OBD input is sent. That would make V1 print `NOREPRO`, but it
  turns every gas-only session with the override into an `OBD_INPUT_INCOMPLETE` abort. The UI Basic mode sends the
  override whenever a PID $13 box is ticked (`apps/ui/ui_payload.py:1115-1116`).
- The override goes into a copy of the OBD dict; the caller's `raw_inputs["obd"]` is not changed (guard test 3).
- The decisive test observes the gate through the `OBD_INPUT_INCOMPLETE` remediation text, which names the missing
  bank-2 keys.
- No R3 re-pin was needed; no existing test asserted the defect.
- Base suite count is 316, not 313 (parallel rows added tests before BASE).

## Pre-existing changes preserved
Parallel-row files (T-AUD-889, 893, 900, and the untracked comlab/dtclab test files seen at baseline) were not staged
or edited. Commit 1 used a pathspec because another row had a file staged in the shared index.

## Rollback
`git -C C:/4DApp/repo revert fb31ddbf` on `audit-T-AUD-fixes-20261211` (or revert the docs commit for the note and
RESULT).

## Remaining risks or uncertainties
- The probe stays REPRO until Cowork gives it an OBD input. The extra run above shows the expected change then.
- `baseline.sh` NOT RUN: the task's Verification does not name it; the whole `apps/wired` suite ran.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 2ae84331..HEAD   (this row's commits: fb31ddbf and eef0b853; the others are parallel rows)
632f9963 audit: accept T-AUD-900
c5782e31 audit: re-cut probe T-AUD-774/D9 to compare code with the docstring value (T-AUD-900 review)
eef0b853 docs(T-AUD-895): progress note, blocker record and RESULT
c9809937 docs(T-AUD-901): tracer docstring names the real no-op fallbacks (T-AUD-774 D10)
fb31ddbf fix(T-AUD-895): number_of_banks override reaches obd_inputs (T-AUD-676 D4)
27c7af32 docs(T-AUD-893): progress note, blocker record and RESULT
8ad18396 docs(T-AUD-900): RESULT branch and log
c1cf171a docs(T-AUD-900): progress note, blocker record and RESULT
1cbba12d audit: close T-AUD-902 done-superseded (DISPUTE upheld, J2012 P0024/P0025 are VVT); register T-AUD-985
0bda3f2f audit: accept T-AUD-887 892 894 897 899 911
58180f66 fix(T-AUD-893): DTCLab sanitizer forwards the DNA euro era to evaluate_monitor (T-AUD-675 D3)
f65511f2 fix(T-AUD-900): PowerLossAnalytics docstring gives 8-cyl reference case as 11.7% (T-AUD-774 D9)
2417a88f docs(T-AUD-889): RESULT branch and log
c718ddb3 docs(T-AUD-889): progress note and RESULT
96670a08 fix(T-AUD-889): drop five unread PIDs from _PID_DISPATCH (T-AUD-672 D13)
```
