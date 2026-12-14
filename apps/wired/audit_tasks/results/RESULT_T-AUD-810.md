# Result

## Status
completed

## Summary
Rule 7.6 in `labs/gaslab/gaslab/resolution.py`: when λ is outside [0.98, 1.02] at either speed, the precondition now
removes only `CATALYST_NOT_LIGHTING_OFF` (R1). `CATALYST_OVERWHELMED` (λ variable, GASWIKI-05) stays only when the
2500 RPM reading also meets its ontology gas vector on HC, CO, CO₂ and NOₓ (raw readings at both speeds, GASWIKI-07
§7.6 routing) (R2). This is the plan as approved in `corrections/T-AUD-810_plan_correction_1.md`. The D8 probe changes
from `REPRO` to `NOREPRO D8`. A NEW test file holds R3(a)-(c). R3(a) is red on BASE, and each R3 test has a mutant
that turns it red.

## Files changed
- `labs/gaslab/gaslab/resolution.py`: Rule 7.6 out-of-window branch only (+13 −2). Commit `15b5acbc`.
- `labs/gaslab/tests/unit/test_t_aud_673_d8_overwhelmed_variable_lambda.py`: NEW, 3 tests. Commit `15b5acbc`.
- `apps/wired/audit_tasks/progress_notes/T-AUD-810.md`, `T-AUD-810.blocker.json` (plan stop, 3 soft findings),
  `T-AUD-810.blocker.02.json` (1 soft finding), and this RESULT. Commit 2.

## Commands executed
- First action, Preconditions, and Verification 1-4 on the base and after the fix (outputs in the note).
- `cd labs/gaslab && PYTHONDONTWRITEBYTECODE=1 $PY -m pytest -p no:cacheprovider -q tests/unit/test_t_aud_673_d8_overwhelmed_variable_lambda.py`
  (on BASE, then after the edit).
- `C:/4DApp/recheck/T-AUD-810/try_plan.py` (plan dry run) and `C:/4DApp/recheck/T-AUD-810/mutants.py` (M1-M3,
  applied in memory).
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`,
  `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on both `.py` files; import sanity;
  `audit/tools/isolation.py`.

## Validation evidence
```
1. NOREPRO D8                                   (base: REPRO D8 idle=CATALYST_OVERWHELMED(1.000) dual=EVAP_CANISTER_SATURATED(0.951) ...)
2. 351 passed, 1 skipped, 4 deselected         (base: 348 passed, 1 skipped, 4 deselected)
3. 284 passed in 44.39s                         (first after-run: 1 failed, 281 passed; T-AUD-822's P0310 pin, fixed by Cowork in e4c6589c)
4. only this row's note and blocker records before commit 2
```
Red gate on BASE: `FAILED ...::test_d8_dual_overwhelmed_reading_keeps_overwhelmed`,
`E AssertionError: assert 'CATALYST_OVERWHELMED' in []`; `1 failed, 2 passed`. After the edit: `3 passed`.
Mutants: M1 (joint removal restored) fails (a); M2 (OVERWHELMED always kept) fails (c); M3 (NOT_LIGHTING_OFF kept)
fails (b).
ruff: `All checks passed!`. ruff S: `resolution.py` clean; the test file has 7 S101 (pytest asserts, the same kind as
the neighbour tests). pyright: `0 errors, 0 warnings, 0 informations`. Import: `import ok`. Isolation: `violations: 0`.
The previous decisive failure (`REPRO D8`, and OVERWHELMED dropped from the dual reading) is gone.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1 `NOREPRO D8`; step 2 `351 passed` = 348 + 3; step 3 `284 passed` with no failure caused by this row (the one first-run failure is T-AUD-822's, see blocker.02); step 4 shows only this row's note files, which commit 2 commits |
| 2 | MET for R3(a); R3(b)/(c) are guards by design | (a) failed on BASE with the line above. (b) and (c) pass on BASE because BASE already removes both states (soft finding 3, upheld by the approved plan); mutants M3 and M2 make them red |
| 3 | MET (scoped) | `git show --stat 15b5acbc` lists only the two code/test paths; commit 2 lists only the note, records and RESULT. `git diff 8f1fd7f7 --stat` also lists other rows' commits that landed on the shared branch (T-AUD-817, Cowork ledger and review commits) |

## Decisions the task did not specify
- Bands come from the ontology `CATALYST_OVERWHELMED.signature` (GAS_WIKI §7.10), not from literals. Bounds are
  inclusive. O₂ and λ are not tested on the 2500 reading. All three choices were approved in correction 01.
- BASE was re-recorded at redispatch as `8f1fd7f7` (HEAD had moved, soft finding 2).
- The second hand-back record is `T-AUD-810.blocker.02.json` with `prior_record` set, following the blocker skill's
  rule against overwriting a record. The header authorises the `.blocker.json` sibling; I read `.02` as the same
  authorised record series.
- The wired count is recorded as 284, not 282. The cause is Cowork's `e4c6589c` pin fix, which landed during this
  run (blocker.02).
- The test asserts keep plain `assert`, as the gaslab suite does. I did not edit them to silence S101.

## Pre-existing changes preserved
I did not touch other rows' files: T-AUD-814/825/822/805/817 notes and their comlab/wired edits. They were committed
by their own rows or by Cowork during this run.

## Rollback
`git -C C:/4DApp/repo revert 15b5acbc` (code and test), and revert commit 2 for the note files. Both commits are on
`audit-T-AUD-fixes-20261211` only.

## Remaining risks or uncertainties
- A rich engine whose 2500 RPM reading falls just under one band (for example HC 190) loses OVERWHELMED, which is
  BASE's behaviour for that reading.
- In the λ window, OVERWHELMED still needs `has_dead_both` (`o2 > 0.5`); T-AUD-809 owns that.
- Ruff S101 in the test file is the suite-wide convention and is not suppressed.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 8f1fd7f7..HEAD   (before commit 2)
41e67317 docs(T-AUD-817): progress note and RESULT
15b5acbc fix(T-AUD-810): Rule 7.6 lambda precondition removes only CATALYST_NOT_LIGHTING_OFF; OVERWHELMED kept when 2500 RPM reading meets its vector (T-AUD-673 D8)
0963452f fix(T-AUD-817): OV-001/OV-004 ECT rows GATING so rpm alone fires no overheating rule (T-AUD-776 D4/D5)
eb3e2758 ledger: T-AUD-822 accepted (...)
44f0b467 ledger: register T-AUD-921 (successor of 805, B69)
e4c6589c audit: T-AUD-822 review fix (Cowork): wired P030x pin and wiki 07 RULE_CAT_OVERRIDE follow the P0300-P0312 regex; spec omitted the wired suite
dcc445cf audit: T-AUD-817 correction 01 (B68)
7d0efa53 docs(T-AUD-822): progress note, blocker record and result
191b2053 docs(T-AUD-805): branch and log in result
18caa210 docs(T-AUD-805): hand-back - normalised specificity breaks POA pin and TIMING_RETARDED reachability
5ad6d7bb audit: T-AUD-810 Codex plan review evidence
```
This row's commits are `15b5acbc` and the docs commit that adds this file. Both are on this branch. The other lines
belong to other rows or to Cowork.
