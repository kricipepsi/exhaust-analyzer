# Result

## Status
completed

## Summary
I applied R1-R10 to `labs/vinlab/vinlab/overlay/cylinder_heuristic.py` and R11 to the two test files. The heuristic
now gives the TecDoc 1Q2019 majority count and layout for the T-AUD-415 cases. The VINLab suite is
`441 passed, 8 skipped` (P2 + 21). DNALab and wired are unchanged from P2. I made one soft spec finding: R12 predicts
23 red-gate failures, and the run gives 22 (see the decisions below).

## Files changed
- `repo/labs/vinlab/vinlab/overlay/cylinder_heuristic.py` (R1-R10)
- `repo/labs/vinlab/tests/unit/test_cylinder_heuristic.py` (R11: 4 corrected tests, `import pytest`, 21-case parametrised test)
- `repo/labs/vinlab/tests/unit/test_decoder.py` (R11: Aston Martin → 8, docstring)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-429.md` (new)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-429.blocker.json` (new; soft-only record, authorised by the header)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-429.md` (new)

## Commands executed
- First action and Preconditions, as written in the task.
- Red gate: `cd labs/vinlab && pytest -p no:cacheprovider -q tests/unit/test_cylinder_heuristic.py tests/unit/test_decoder.py`
  → `22 failed, 108 passed, 2 skipped`.
- Verification steps 1-3, as written in the task.
- `py -m ruff check --select S` (3 files), `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe cylinder_heuristic.py`.
- The blocker validator → `OK`.

## Validation evidence
- Step 1: `441 passed, 8 skipped in 15.10s`
- Step 2: `27 passed in 0.76s`, `209 passed in 17.68s`
- Step 3: `All checks passed!`
- Previous decisive failure is gone: the 22 red-gate failures (the P1 values) are now green. The P1 after-probe gives
  M73B54 12 V12, VK56DE 8 V8, G6BA 6 V6, B8444S 8 V8, 2JZGE 6 I6 brand_rule, KLZE 6 V6.
- pyright: 0 errors. ruff S: S101 only (asserts in tests), 248 → 250 from the new test.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | step 1 `441 passed, 8 skipped`, 0 failed |
| 2 | MET | step 2 `27 passed`, `209 passed` (= P2) |
| 3 | MET | step 3 `All checks passed!` |
| 4 | MET | note sections `## R12 red gate` and `## VERIFICATION GATE` |

## Decisions the task did not specify
- R12 count: 22 failures, not 23. `test_dacia_renault_i3` with its R11 inputs (`H4BT` 0.9 DACIA) passes on the
  unmodified module through the 0.9 L fallback (3 I3). I kept the test as R11 writes it; after R10 it passes through
  the brand rule. This is recorded as a SOFT `UNSATISFIABLE` finding in `progress_notes/T-AUD-429.blocker.json`.
- No commit: Verification expects `git status` to list the changed files. The work is uncommitted on `fix/T-AUD-429`.
- R3 layout as a dict lookup `{3: "I3", 4: "I4", 6: "V6", 8: "V8"}`, which is the R3 mapping word for word.
- R2 V10 return uses `_induction(code, "BMW", "V10")`, the same form as the other branches.

## Pre-existing changes preserved
none: the tree was clean at First action (`git status --porcelain` empty).

## Rollback
`git -C C:/4DApp/repo restore labs/vinlab/vinlab/overlay/cylinder_heuristic.py labs/vinlab/tests/unit/test_cylinder_heuristic.py labs/vinlab/tests/unit/test_decoder.py`,
and archive the note, the blocker record and this RESULT.

## Remaining risks or uncertainties
- By design (task Context): an Aston Martin V12 above 5.0 L now gets V8, and a VW 1.2 TSI I4 gets I3.
- `_displacement_fallback` with 0.8 < disp ≤ 1.2 now gives I4. That changes the guess for every brand that falls
  through to it in that band, as R1 requires.

## Branch and log
```
$ git -C C:/4DApp/repo branch --show-current
fix/T-AUD-429
$ git -C C:/4DApp/repo log --oneline audit-T-GASA-59..HEAD
a07dd1d1 T-AUD-429: author task (VINLab cylinder heuristic TecDoc fixes)
```
No commit by this session. HEAD is unchanged from First action.
