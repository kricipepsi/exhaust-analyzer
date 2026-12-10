# Result

## Status
completed

## Summary
For an empty candidate set after step 4, GASLab `classify` now returns `ChemicalSignature.UNCLASSIFIED` with the
reading's validity (R1, operator rule 8). Before, it returned `NORMAL_OPERATION`. The `UNCLASSIFIED` reachability
deferral is removed and the emitted-value count is 35 (R3). The NEW test was red on the base and is green after.
Steps 1-7 match the base, plus the NEW test. No v7 case moved (P4 = 0). No register moved, so there is no commit 2.

## Files changed
- `repo/labs/gaslab/gaslab/rule_engine.py`: one line (R1).
- `repo/labs/gaslab/tests/unit/test_rule_engine.py`: NEW `test_t_aud_374_empty_candidates_unclassified`.
- `repo/labs/gaslab/tests/unit/test_rule_engine_reachability.py`: `DEFERRED_UNREACHABLE = set()`.
- `repo/labs/gaslab/tests/unit/test_validators.py`: `34` -> `35` in the final assert and its message.
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-374.md`, `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-374.md` (CREATE).
- Registers (five CSVs): not changed. Both dry runs are clean and nothing moved.

## Commands executed
- First action, Preconditions, and Verification steps 1-8 exactly as written in the task, with `$PY=C:/4DApp/.venv/Scripts/python.exe`.
- Base v7 run: `v7/run_suite.py` -> `BASE_RUN: 20261210_095704`. After run: `20261210_095929`.
- NEW test on base: `pytest -q tests/unit/test_rule_engine.py -k t_aud_374` -> `1 failed` (`- UNCLASSIFIED + NORMAL_OPERATION`).
- `resync_register.py --register gaslab-code|gaslab-docs --base d1bdf969` (dry run).
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath ...` on the four .py files.

## Validation evidence
- Step 1: `285 passed, 2 skipped, 4 deselected` (base `284 passed, 2 skipped, 4 deselected` = P1, +1 for the NEW test).
- Step 2: `1002 passed, 5 skipped` (P2). Step 3: `200 passed` (P3). No `failed` in any of them.
- Step 4: fault_family 93, fault_code 175, state 10, confidence 132, perception_gap 75, demotion_note_contains 5. This is the same as the base.
- Step 5: only `compared 314`. The fields are filled (outcome 314/314, dimensions 314/314, verdict 311/314 non-null), so the match is not None==None.
- Step 6: four `CLAIMS OK` lines. Step 7: `OK facts: 2087 facts, 3803 claims; ...`.
- Step 8: `git status --porcelain` prints nothing after commit 3.
- The previous decisive failure is gone: the NEW test failed on the base with `NORMAL_OPERATION` and passes now.
- Lint: ruff clean. ruff S: rule_engine.py clean. The tests have S101 only (base 182, now 184: the NEW test's 2 asserts). pyright: 0 errors.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | NEW test `1 failed` on base, passes after; steps 1-3 have no `failed` |
| 2 | MET | `git diff d1bdf969 --stat -- labs/gaslab/gaslab`: `rule_engine.py | 2 +-`, the R1 line only |
| 3 | MET | step 5 printed only `compared 314` |
| 4 | MET | four `CLAIMS OK`; `OK facts` |
| 5 | MET | step 8 empty after commit 3; all commits on `audit-T-AUD-374` |

## Decisions the task did not specify
- The NEW test also asserts `validity == SampleValidity.VALID`, because the Goal says "with the reading's validity".
  Independent check: `sample_validity` of this reading is `VALID` and `_definitive_match` returns `None`.
- In the reachability file, I removed the set entry with its inline comment and kept the block comment above the set.
- No register moved, so I applied no register and made no commit 2 (R5 says to apply each register "that moved or changed").

## Pre-existing changes preserved
None existed: the tree was clean at the First action.

## Rollback
On `audit-T-AUD-374`, run `git revert` on each commit below. `main` is untouched.

## Remaining risks or uncertainties
- `family_map.SIGNATURE_TO_FAMILY` has no `UNCLASSIFIED` key. Its only subscript reader is `ranking.py:268`, which
  never receives `classify` output: `rank_candidates` has its own `NORMAL_OPERATION` fallback. So no KeyError path
  opens now. A future caller that maps `classify` output through `SIGNATURE_TO_FAMILY` must handle `UNCLASSIFIED`
  (R2/T-AUD-373 territory).
- The v7 corpus does not reach the empty-candidate branch (P4). Only the unit tests and the reachability probe grid
  exercise it.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-374
$ git -C repo log --oneline d1bdf969..HEAD   (before commit 3; commit 3 adds this note and RESULT)
63e63ee1 fix(T-AUD-374): emit UNCLASSIFIED for an empty GASLab candidate set
```
