# Result

## Status
completed

## Summary
NF-002's CO gate in `labs/comlab/registry/rules/no_fault.json` changed from `le 0.05` to `le 0.1`. This is R1: 0.10 is
the S023 healthy lower edge and is above the S014 analyser MPE of 0.06 %. CK0535 (NF-001 `co le 0.3`) and CK0537
(NF-001 `o2 le 0.5`) stay as they are. The NEW `test_t_aud_352_fix_values` pins all three edges. It failed on the base
for the intended reason and passes now. The register is re-keyed: CK0544 has the value `≤ 0.1`, and the RULINGS rows
CK0535 and CK0537 are `CONFIRMED`. The facts are rebuilt: CONFIRMED 114 → 116, PARTLY 271 → 269. The v7 corpus moved
two synthetic cases, both of which were already failing.

Branch and log:
```
$ git -C repo branch --show-current
audit-T-AUD-352
$ git -C repo log --oneline 9a20641e..HEAD
<commit 3: note and result, see progress note step 7>
842fd49a audit(T-AUD-352): re-key CK0544 to <= 0.1; CK0535/CK0537 CONFIRMED; facts rebuilt
459c03c3 fix(T-AUD-352): NF-002 CO edge 0.05 -> 0.10 (S023 healthy lower edge); pin test
```

## Files changed
- `labs/comlab/registry/rules/no_fault.json`: line 129, `0.05` → `0.1` (commit 1).
- `labs/comlab/registry/tests/test_no_fault_rules.py`: NEW `test_t_aud_352_fix_values` (commit 1).
- `apps/wired/audit_tasks/codeaudit/candidates_comlab.csv` (resync K3345), `claims_comlab.csv` (CK0544 value),
  `crosscheck_comlab.csv` (CK0544 code_value and note) (commit 2).
- `labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv` (CK0535, CK0537), `FACTS.csv` (F0274, F0276 → CONFIRMED) (commit 2).
  `FACT_MEMBERS.csv` and `retired.csv` did not change (no claim was gone).
- `apps/wired/audit_tasks/progress_notes/T-AUD-352.md`, `T-AUD-352.blocker.json` (soft-only), and this file (commit 3).

## Commands executed
First action, Preconditions, base steps 1, 2, 5, 6 and the base corpus run (`BASE_RUN: 20261210_005156`). Then the
NEW test on the base (red), the R1 edit through `json.dumps`, the test (green), ruff and pyright, and commit 1. Then
`resync_register.py --register comlab-code --base 9a20641e` (dry run, then `--apply --drop-gone`), the CSV edits through
the `csv` module (`C:/4DApp/recheck/t352/edit_csv.py`; line endings kept, one-line diffs), `facts.py build`, and commit 2.
Then Verification steps 1-7 verbatim and the report-only `apps/ui` suite.

## Validation evidence
- Step 1: `996 passed, 5 skipped` (base `995 passed, 5 skipped`, + the NEW test). Step 2: `200 passed` (base 200).
- Step 3, per-dimension failure counts, before → after: fault_family 96 → 96, fault_code 175 → 175, **state 8 → 10**,
  confidence 132 → 132, perception_gap 75 → 75, demotion_note_contains 5 → 5.
- Step 4: `CSV-068 exhaust_leak -> no_fault FAIL -> FAIL`, `YAML-CSV68 exhaust_leak -> no_fault FAIL -> FAIL`,
  `compared 314`. Both cases are synthetic (CO 0.08 %, P0171, expected LC-002 `lean_condition`, library conclusion
  `Ghost_Lean_DTC_False_Trigger`). Before, EL-001 won them. Now NF-002 wins them because 0.08 ≤ 0.10. Their state
  dimension moves PASS → FAIL. This is an honest delta, and nothing was refit.
- Step 5: `CLAIMS OK` ×4 (comlab 754/808, gaslab 188/191, rest 406/447, vinlab 122/122).
- Step 6: `OK facts: 2088 facts, 3804 claims; ... CONFIRMED 116, CONTRADICTED 2, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 269`.
  Changed counts from the base: CONFIRMED 114 → 116 and PARTLY 271 → 269 (F0274 by the CK0535 row, F0276 by the CK0537
  row).
- Step 7: before commit 3, only the note and the blocker record were untracked. Empty after commit 3 (see the note).
- Absence of the previous failure: the NEW test failed on the base with `assert ('le', 0.05) == ('le', 0.1)` and now
  passes. The old `≤ 0.05` CK0544 value no longer appears in claims or crosscheck.
- Report-only: `apps/ui` `138 passed` (baseline 138).

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | red on the base (`1 failed, 9 passed`, the intended assertion), green after; step 1 `996 passed, 5 skipped`, step 2 `200 passed` |
| 2 | MET | `git diff 9a20641e --stat -- labs/comlab/registry/rules/no_fault.json` → 1 line (`0.05` → `0.1`); R3 needed no description edit |
| 3 | MET | both moved cases and the before/after counts are listed above |
| 4 | MET | four `CLAIMS OK`, `OK facts`; CK0544 is updated per R6 (claims, crosscheck, and its fact's ruling on the CK0535 row) |
| 5 | MET | `git status --porcelain` is empty after commit 3; all commits are on `audit-T-AUD-352` |

## Decisions the task did not specify
- RULINGS.csv has no CK0544 row. Its fact F0274 is ruled on the CK0535 row, and facts.py allows one ruling per fact.
  The single CK0535 row carries both the `kept:` reason and the R6 stale-verdict sentence for CK0544. This is recorded
  as SOFT in `progress_notes/T-AUD-352.blocker.json`, which validates `OK`.
- The claims and crosscheck value form is `≤ 0.1`, which matches the code literal that `json.dumps` writes for 0.10.
- The NEW test also pins the kept edges CK0535 and CK0537.
- The progress note, the blocker record and this RESULT are committed as a third commit, so that step 7 prints nothing.

## Pre-existing changes preserved
None existed: the tree was clean at the First action.

## Rollback
On `audit-T-AUD-352`: `git revert` the three commits (or reset the task branch to `9a20641e`; `main` is not involved).

## Remaining risks or uncertainties
- CSV-068 and YAML-CSV68 now route to NF-002, against an oracle of LC-002. The gas readings in those cases are perfect
  and the lean DTC is false, so the oracle may need a later review. That decision belongs to Cowork, not to this row.
- CK0544's crosscheck verdict stays `MISMATCH` against W0185 (0.1-0.3). R6 did not say to change it.
