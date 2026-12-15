# Result

## Status
completed

## Summary
`build_diagnose_payload` now emits the five C9 counters as `int`. The four counters `stored_dtc_count`,
`pending_dtc_count`, `permanent_dtc_count` and `warmup_cycles_since_clear` are no longer in the float loop. A second
loop sends whole values as `int` and raises `ValueError` on a non-whole value. `miles_since_clear` is
`round(float(km) / KM_PER_MILE)` (an int) with no `float()` around it. The probe `T-AUD-677/D2` now prints `NOREPRO D2`.

## Files changed
- `apps/ui/ui_payload.py` (MODIFY, R1)
- `apps/ui/tests/test_t_aud_677_d2.py` (CREATE, R2, 7 tests)
- `apps/wired/audit_tasks/progress_notes/T-AUD-855.md` (CREATE)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-855.md` (CREATE)
- No R3 re-pin.

## Commands executed
- First action and Preconditions (see the note, Baseline).
- The four Verification steps on BASE `57c18af9` and after the fix.
- The NEW test on BASE (red), the mutant (`git restore --source=57c18af9 apps/ui/ui_payload.py`, then `git restore`).
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, pyright 1.1.410, the deployed-layout import.

## Validation evidence
1. Probe: base `REPRO D2 {... all 'float'} (miles_since_clear=737.0)`; after `NOREPRO D2 {'stored_dtc_count': 'int', 'pending_dtc_count': 'int', 'permanent_dtc_count': 'int', 'warmup_cycles_since_clear': 'int', 'miles_since_clear': 'int'}`.
2. apps/ui: base `148 passed`; after `155 passed in 22.32s` (148 + 7 NEW). No failed, no error.
3. apps/wired: base `284 passed`; after `2 failed, 294 passed`. The 2 failures (`test_t_coma_3b_cranking_gas.py::test_real_003_flooded_names_ns002`, `::test_case_007_no_fuel_names_ns001`, `'NS-NO-RULE' != 'NS-00x'`) come from a parallel row's uncommitted edit to `labs/comlab/registry/rules/non_starter.json`. This row did not touch that file, and the test has no reference to the UI payload or the counters (evidence in the note). The +12 tests come from parallel rows on the same branch.
4. `git status --porcelain`: no line for this row's files after commit 2. Parallel-row lines are left alone: ` M apps/wired/wired/composition.py`, ` M labs/comlab/comlab/schemas/ingestion.py`, ` M labs/comlab/registry/rules/non_starter.json`, `?? apps/wired/audit_tasks/progress_notes/T-AUD-853.md`, `?? .../T-AUD-873.md`, `?? .../T-AUD-880.md`, `?? apps/wired/tests/test_t_aud_676_d2.py`, `?? labs/comlab/registry/tests/test_t_aud_776_d9.py`, `?? labs/comlab/tests/test_t_aud_778_d4.py`.
- Previous decisive failure absent: before the fix, the NEW test failed on `assert <class 'float'> is int` (`type(737.0)`). After the fix it passes. In the mutant run, 5 tests failed and 2 passed, and the decisive case was among the failures.
- ruff: `All checks passed!` (both files, and the S rules on the code file). pyright: `0 errors, 0 warnings, 0 informations`. Import: `import ok`.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET for steps 1, 2 and 4. Step 3 is red only because of a parallel row (cited above) | Verification output above |
| 2 | MET | NEW test on BASE: `AssertionError: assert <class 'float'> is int` (type(737.0)). Mutant: 5 failed |
| 3 | MET | `git show --stat 0624a311`: only `apps/ui/ui_payload.py` and `apps/ui/tests/test_t_aud_677_d2.py`. Commit 2: only the note and this RESULT |

## Decisions the task did not specify
- Non-whole counter (2.5, NaN, inf) on a direct call: it raises `ValueError("<field> must be a whole number, got 2.5")`, applying R1's "raise the same way" rule. This module already rejects bad text with a `float()` `ValueError` in the same loop. Truncation (`int(2.5) == 2`) would fabricate a count, and keeping it as a float is the defect itself. The form cannot send such a value (`number_input(step=1)`).
- A whole value given as a float or as text (`2.0`, `"40"`) is sent as int.
- The decisive test asserts `type(...) is int` as well as `== 737`, because `737.0 == 737` holds on the base.

## Pre-existing changes preserved
The parallel-row files listed under Validation step 4 are untouched. The parallel commits `6e947f55` (T-AUD-853) and
`e5061b21` (T-AUD-880) on the same branch are untouched.

## Rollback
`git -C C:/4DApp/repo revert <commit 2> 0624a311` on `audit-T-AUD-fixes-20261211` (local; nothing pushed).

## Remaining risks or uncertainties
- A direct caller that passes a non-whole counter now gets `ValueError` instead of a float. `validate_widgets` calls
  `build_diagnose_payload`, so it would raise on such input too, as it already does on non-numeric text.
- The wired-suite step stays red until the parallel row that edits `non_starter.json` lands or reverts its change.
- The triage row cites `:1251`/`:1255`; at BASE the lines were `:1252`/`:1256` (off by one; this did not affect the fix).

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 57c18af9..HEAD
0624a311 fix(T-AUD-855): UI payload emits the C9 counters as int (T-AUD-677 D2)
e5061b21 fix(T-AUD-880): ... (parallel row, not this task)
6e947f55 fix(T-AUD-853): ... (parallel row, not this task)
# plus commit 2 of this row (docs: note and RESULT), which sits on top of 0624a311; see git log
```
