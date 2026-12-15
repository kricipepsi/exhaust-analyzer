# Result

## Status
completed

## Summary
The WORN_PISTON_RINGS high-idle route CO box (`gas_lab_ontology.yaml:411`) is now `{ min: 0.8, max: 1.5 }` and cites `GAS_VOCABULARY §10.2 mild_rich.max (W1620, T-AUD-557)` (R1). The NEW test `test_t_aud_557_rings_2500_co` failed on BASE `b08cca35` for the intended reason and passes now. The v7 corpus delta is zero: no case moved, and the per-dimension counts did not change. The wiki register is re-keyed (C1459), W1620 `value` is `0.8 – 1.5`, and the facts are rebuilt with no status count change.

## Files changed
- `labs/gaslab/gaslab/data/gas_lab_ontology.yaml`: line 411 only (commit 1).
- `labs/gaslab/tests/unit/test_ontology.py`: + `test_t_aud_557_rings_2500_co` (commit 1).
- `labs/gaslab/audit_tasks/wikiaudit/candidates.csv`: C1459 hash and text (commit 2, by `resync_register.py --apply`).
- `labs/gaslab/audit_tasks/wikiaudit/claims.csv`: W1620 `value` only (commit 2).
- `FACTS.csv`, `FACT_MEMBERS.csv`: `facts.py build` rewrote them byte-identical. There is no diff, so nothing was committed.
- `apps/wired/audit_tasks/progress_notes/T-AUD-557.md` and this RESULT (commit 3).

## Commands executed
First action, Preconditions, Verification 1-3, 6, 7 and the base corpus run (see the note § Baseline). The red-gate pytest `-k t_aud_557` on BASE. The R1 edit. Steps 1-5. Commit 1. `resync_register.py --register wiki --base b08cca35` (dry run, then `--apply`). The W1620 edit by `C:/4DApp/recheck/t557_claims.py` (Python `csv`, field-by-field compare). `facts/facts.py build`. Commit 2. The full Verification 1-8. py_compile, ruff, `ruff --select S`, pyright on the test file.

## Validation evidence
- Red on BASE: `AssertionError: assert {'min': 0.8, 'max': 15.0} == {'min': 0.8, 'max': 1.5}`; `1 failed, 16 deselected`.
- Step 1 gaslab: `292 passed, 3 skipped, 4 deselected` (base `291 passed, 3 skipped, 4 deselected`). No `failed`.
- Step 2 comlab: `1057 passed, 5 skipped` (base same). Step 3 wired: `212 passed` (base same).
- Step 4, per-dimension failure counts, base (`20261212_002109`, a second base run; identical to `BASE_RUN`) -> after (`20261212_002438`):
  fault_family 86 -> 86, fault_code 149 -> 149, state 7 -> 7, confidence 111 -> 111, perception_gap 67 -> 67, demotion_note_contains 5 -> 5.
- Step 5, `BASE_RUN: 20261212_002027` vs `20261212_002438`: no case line printed, then `compared 314`. Step 5 printed no moved case, so the list of cases is empty.
- Resync dry run: one line, `CHANGED C1459 gaslab/data/gas_lab_ontology.yaml:411->411 co: { min: 0.8, max: 1.5 } ...`, then `moved 0 changed 1 gone 0 claims re-keyed 1`. No GONE line.
- Step 6: `CLAIMS OK` for comlab (745/795), gaslab (188/191), rest (406/447) and vinlab (135/135).
- Step 7: `OK facts: 2081 facts, 3803 claims; domain code claims 923 each in one fact; status CONFIRMED 437, CONTRADICTED 15, DESIGN_PARAMETER 756, OPEN 175, PARTLY 698`. Every status count is the same as on BASE. **No status count changed.**
- Step 8: `git status --porcelain` showed only the note before commit 3.
- Test file: py_compile OK, `ruff check` passed, pyright `0 errors, 0 warnings`. `ruff --select S` gives 34 S101 (pytest assert). 33 of these were already on BASE.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Red on BASE (above). Green after: step 1 `292 passed` and steps 2-3 `passed`, with no `failed`. |
| 2 | MET | `git diff b08cca35 --stat -- labs/gaslab/gaslab/data`: 1 file, 1 insertion, 1 deletion, at line 411 (the R1 line). |
| 3 | MET | Step 5 printed no case. The counts before and after are listed above. |
| 4 | MET | Four `CLAIMS OK` lines, and `OK facts: ...`. |

## Decisions the task did not specify
- The First action sends the base corpus output to /dev/null. To get the base counts, I ran the base corpus a second time (`20261212_002109`), before any edit. Step 5 between the two base runs printed no case (`compared 314`), so the corpus is deterministic. `BASE_RUN` stays `20261212_002027`.
- The new test selects the route by `routes_to == "WORN_PISTON_RINGS"` and unpacks exactly one match. It fails if the route is missing or duplicated.
- The Context says W0593 (CO 0.5–1.0 %) "lies inside the new box". It overlaps 0.8–1.5 but it is not inside it. R1 binds, so I made no change. I recorded this in the note under Assumptions worked past.

## Pre-existing changes preserved
The tree was clean at BASE. Cowork made two docs-only commits on the branch during the row (`e72c7f7b` T-AUD-561 accept, `0c69426e` author T-AUD-569). They are left as they are, and none of them touches this row's files. There are no parallel-row lines in step 8.

## Rollback
`git -C repo revert <commit 3> c7f13649 a9e3b0d6` on `audit-T-AUD-fixes-20261211` (never on `main`).

## Remaining risks or uncertainties
- No v7 case exercises this route box with CO between 1.5 and 15 %, so the corpus gives no evidence on what the narrower box does in practice.
- W1620 stays CONTRADICTED in the facts. The status comes from RULINGS.csv (Cowork's file), and I did not change it.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline b08cca35..HEAD   (before commit 3; commit 3 adds this note and RESULT)
c7f13649 chore(T-AUD-557): re-key wiki register C1459 and set W1620 value 0.8 - 1.5
a9e3b0d6 fix(T-AUD-557): WORN_PISTON_RINGS high-idle CO box max 1.5 (mild_rich.max, W1620) and pin test
0c69426e audit: author T-AUD-569 (bank-2 trims to LC-001)
e72c7f7b audit: T-AUD-561 accept; register T-AUD-568..574 from the survey
```
