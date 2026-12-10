# Result

## Status
completed

## Summary
The OV-004 `ect_c` DEFINITIVE edge in `labs/comlab/registry/rules/overheating.json` moved from `gt 105.0` to `gt 110.0`
(R1, CK0606, S037 band edge). The existing pin was renamed `test_ov004_ect_definitive_110` and repinned. The NEW test
`test_t_aud_353_fix_values` fails on the base and passes after the edit. The v7 corpus did not change (no moved case).
The register was re-keyed (K3499 CHANGED), CK0606 is CONFIRMED, and the facts were rebuilt: CONFIRMED 116 -> 117 and PARTLY 269 -> 268.

## Files changed
- `labs/comlab/registry/rules/overheating.json`: line 127, `105.0` -> `110.0` (commit 1).
- `labs/comlab/registry/tests/test_overheating_rules.py`: pin renamed and repinned; NEW test (commit 1).
- `apps/wired/audit_tasks/codeaudit/candidates_comlab.csv` (K3499 hash and text), `claims_comlab.csv`, `crosscheck_comlab.csv` (CK0606) (commit 2).
- `labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv` (CK0606), `FACTS.csv` (F0325) (commit 2).
- `apps/wired/audit_tasks/progress_notes/T-AUD-353.md`, this RESULT (docs commit).
- Not changed: `retired.csv` and `FACT_MEMBERS.csv` (no retirement; the build left them byte-identical).

## Commands executed
First action, Preconditions, Verification steps 1-7 (base and after), the base corpus run, the red check of the NEW test
(rule file stashed by git), `resync_register.py --register comlab-code --base 80e7fd72` (dry run, then `--apply --drop-gone`),
the CSV edits with the `csv` module (LF kept), `facts/facts.py build`, ruff, ruff `--select S`, pyright, and the apps/ui tests.
Details are in the progress note.

## Validation evidence
- step 1: base `996 passed, 5 skipped`; after `997 passed, 5 skipped`; no failed.
- step 2: base and after `200 passed`.
- step 3, per dimension, before (`20261210_010011`) / after (`20261210_010345`): fault_family 96/96, fault_code 175/175,
  state 10/10, confidence 132/132, perception_gap 75/75, demotion_note_contains 5/5.
- step 4: no case printed; `compared 314`.
- step 5: `CLAIMS OK` for comlab (754/808), gaslab (188/191), rest (406/447) and vinlab (122/122).
- step 6: `OK facts: 2088 facts, 3804 claims; domain code claims 925 each in one fact; status CONFIRMED 117, CONTRADICTED 2, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 268`.
- step 7: empty after the docs commit.
- The previous decisive failure is gone. The NEW test on the base failed with `AssertionError: OV-004 ect_c: {... 'value': 105.0 ...}` (2 failed, 31 passed in the file). It now passes.
- Report-only: apps/ui `138 passed` (= baseline).

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | NEW test red on the base (AssertionError on 105.0), green after; step 1 `997 passed, 5 skipped`; step 2 `200 passed` |
| 2 | MET | `git diff 80e7fd72 -- overheating.json`: only `-"value": 105.0,` / `+"value": 110.0,` |
| 3 | MET | step 4 printed no case (`compared 314`); the counts before and after are listed above |
| 4 | MET | step 5: four CLAIMS OK; step 6: OK facts; CK0606 updated per R6 (claims, crosscheck, RULINGS CONFIRMED) |
| 5 | MET | `git status --porcelain` is empty after the docs commit; all commits are on `audit-T-AUD-353` |

## Decisions the task did not specify
- R3 is a no-op: OV-004's description does not state 105.
- The crosscheck note was appended with a single space as the separator, and the literal is in the register form (`> 110.0`). This matches the T-AUD-351/352 entries.
- The note and RESULT are committed as a third `docs(T-AUD-353)` commit, as the T-AUD-351/352 slices did, so that step 7 prints nothing.
- The red check stashed the rule-file edit with `git stash push -- <file>` and restored it with `git stash pop`. No copy was made by hand.

## Pre-existing changes preserved
None existed: the tree was clean at the First action.

## Rollback
`git revert` the three T-AUD-353 commits on `audit-T-AUD-353` (or Cowork drops the branch). `main` is not touched.

## Remaining risks or uncertainties
- The F0325 member field still reads `CK0606=CONTRADICTED` (the same as on the base; this row did not write that field). The fact status is CONFIRMED. `facts.py` is owned by Cowork.
- The v7 corpus has no case that discriminates OV-004 between 105 and 110 °C, so the corpus does not exercise the edge.

## Branch and log
```
$ git -C C:/4DApp/repo branch --show-current
audit-T-AUD-353
$ git -C C:/4DApp/repo log --oneline 80e7fd72..HEAD   (before the docs commit)
31ea8408 chore(T-AUD-353): re-key register for OV-004 edge (K3499 changed; CK0606 CONFIRMED); rebuild facts
5f3d3961 fix(T-AUD-353): OV-004 ect_c edge 105.0 -> 110.0 (S037 band edge, CK0606); NEW test_t_aud_353_fix_values
```
The docs commit with this file follows them on the same branch.
