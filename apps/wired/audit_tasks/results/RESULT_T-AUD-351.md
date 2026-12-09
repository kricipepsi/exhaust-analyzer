# Result

## Status
completed

## Summary
IF-001 `shrtft1` moved from `ge 5.0` to `ge 10.0` (CK0410; S030 normal band ±8-10 %; the edge MF-002 and CT-003 use).
Wiki claim CW0103 (`labs/comlab/wiki/02_lab_input_contract.md:153`) moved from `> +5 %` to `> +10 %`. The NEW test
`test_t_aud_351_fix_values` pins the value. It failed on the base and passes now. The register is re-keyed, RULINGS
CK0410 is now CONFIRMED (T-AUD-351), and the facts are rebuilt. No v7 case moved.

## Files changed
- `labs/comlab/registry/rules/ignition_fault.json` (line 20, hand edit per R3)
- `labs/comlab/registry/tests/test_ignition_fault_rules.py` (NEW test)
- `labs/comlab/wiki/02_lab_input_contract.md` (line 153)
- `apps/wired/audit_tasks/codeaudit/candidates_comlab.csv`, `claims_comlab.csv`, `crosscheck_comlab.csv`
- `apps/wired/audit_tasks/labaudit/comlab_wiki_candidates.csv`, `comlab_wiki_claims.csv`
- `labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv`, `FACTS.csv`
- `apps/wired/audit_tasks/progress_notes/T-AUD-351.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-351.md`
- Not changed (in scope, nothing to do): `retired.csv` (no GONE line), `FACT_MEMBERS.csv` (the build left it unchanged).

## Commands executed
First action, Preconditions, base steps 1/2/3/5/6. The NEW test alone on the base (red). The Edit-tool edits.
Steps 1-4. `resync_register.py --register comlab-code|comlab-wiki --base 2968665f` (dry run, then `--apply --drop-gone`).
`git show 2968665f:<file> | sed -n '<n>p'` for each CHANGED line. A `csv`-module edit script
(`C:/4DApp/recheck/t351_csv.py`). `facts.py build`. The full Verification steps 1-7. `apps/ui` pytest.
ruff, `ruff --select S`, pyright on the test file.

## Validation evidence
| step | base | after |
|---|---|---|
| 1 comlab | `994 passed, 5 skipped` | `995 passed, 5 skipped`, no failed |
| 2 wired | `200 passed` | `200 passed`, no failed |
| 3 fault_family / fault_code / state / confidence / perception_gap / demotion_note_contains | 96 / 175 / 8 / 132 / 75 / 5 | 96 / 175 / 8 / 132 / 75 / 5 |
| 4 moved cases | — | none; `compared 314` (BASE_RUN `20261210_004438`) |
| 5 | four `CLAIMS OK` | four `CLAIMS OK` (comlab 754/808, gaslab 188/191, rest 406/447, vinlab 122/122) |
| 6 | CONFIRMED 113, PARTLY 272 | CONFIRMED 114, PARTLY 271 (CONTRADICTED 2, DESIGN_PARAMETER 508, OPEN 1193 unchanged) |
| 7 | empty | empty after the note/RESULT commit |
| apps/ui (report-only) | baseline 138 | `138 passed` |

The previous decisive failure is gone. The NEW test on the base gave `assert ('ge', 5.0) == ('ge', 10.0)`; it now passes.

Facts status counts that changed: CONFIRMED +1 (113 → 114) and PARTLY −1 (272 → 271). This is CK0410.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | red on the base (failing line in note); step 1 `995 passed, 5 skipped`; step 2 `200 passed` |
| 2 | MET | `git diff 2968665f -- labs/comlab/registry/rules/ignition_fault.json`: only `"value": 5.0,` → `"value": 10.0,` |
| 3 | MET | no case printed by step 4 (`compared 314`); per-dimension counts before and after in the table above |
| 4 | MET | four `CLAIMS OK`; `OK facts`; CK0410 updated in claims, crosscheck and RULINGS |
| 5 | MET | `git status --porcelain` empty; all commits on `audit-T-AUD-351` |

## Decisions the task did not specify
- R3: IF-001's description has no `+5 %`, so I made no description edit. The `json.dumps` round trip is not
  byte-identical, so I made the value edit by hand, as R3 says.
- I also set crosscheck CK0410 `wiki_value` to `> +10`, because CW0103 changed in the same task. The verdict stays MATCH.
- The note text uses ASCII `>=` and `+/-` (the T-AUD-343 precedent). The claims `value` uses the file's `≥ 10.0` form.
- The wiki edit is in commit 1 with the rule, because it is an R3 edit.
- I committed the note and RESULT as a third commit so that step 7 prints nothing. The T-AUD-340..350 notes are tracked.

## Pre-existing changes preserved
none (the tree was clean at the base).

## Rollback
On `audit-T-AUD-351` only: `git revert` the three T-AUD-351 commits (newest first). Base is `2968665f`.

## Remaining risks or uncertainties
- The base comlab count was 994, not P1's 986. The task expects an earlier row to have added tests.

## Branch and log
```
$ git -C C:/4DApp/repo branch --show-current
audit-T-AUD-351
$ git -C C:/4DApp/repo log --oneline 2968665f..HEAD
a0a4909d chore(T-AUD-351): re-key register for CK0410/CW0103, RULINGS CONFIRMED, rebuild facts
fcdd6e46 fix(T-AUD-351): IF-001 shrtft1 edge ge 10.0 (S030 normal band), wiki CW0103 > +10 %, pin test
```
(The third commit adds only this RESULT and the progress note.)
