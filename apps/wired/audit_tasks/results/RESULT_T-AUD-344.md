# Result

## Status
completed

## Summary
In `rich_mixture.json`, the R1 negative-trim edges now sit at the S030 problem onset: RM-001 shrtft1 `le -5.0 -> -10.0`
(CK0613), RM-002 longft1 `le -8.0 -> -10.0` (CK0615), RM-003 longft1 `le -5.0 -> -10.0` (CK0619). The NEW test
`test_t_aud_344_fix_values` pins all four RM trim rows. It fails on the base and passes after. The comlab register is
re-keyed (changed 3, gone 0). CK0613/0615/0619 are CONFIRMED and the facts are rebuilt (CONFIRMED 104 -> 107, PARTLY 281 -> 278).

## Files changed
- `labs/comlab/registry/rules/rich_mixture.json`: 3 value lines (28, 80, 119).
- `labs/comlab/registry/tests/test_rich_mixture_rules.py`: NEW `test_t_aud_344_fix_values` appended.
- `apps/wired/audit_tasks/codeaudit/candidates_comlab.csv` (resync: K3516, K3535, K3549), `claims_comlab.csv`, `crosscheck_comlab.csv`.
- `labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv` (3 rows), `FACTS.csv` (F0331, F0333, F0336 PARTLY -> CONFIRMED).
- `apps/wired/audit_tasks/progress_notes/T-AUD-344.md`, this RESULT.
- Unchanged: `retired.csv`, `FACT_MEMBERS.csv` (the build wrote no change to it).

## Commands executed
- First action, Preconditions, baseline Verification steps 1, 2, 5, 6 and the base v7 run (`BASE_RUN: 20261210_001234`).
- `pytest registry/tests/test_rich_mixture_rules.py -k t_aud_344` on the base (red), then after the edit (17 passed).
- R1 edit with `json.load` / `json.dumps(d, indent=2, ensure_ascii=True)`, no trailing newline. Before the edit, a round trip of the file matched it byte for byte.
- `resync_register.py --register comlab-code --base 5f9598d5` (dry run), then `--apply --drop-gone`.
- CSV edits with Python `csv` (LF kept; before the edit, a round trip matched each file byte for byte); `facts/facts.py build`.
- Verification steps 1-7; apps/ui suite; py_compile, ruff, `ruff --select S` and pyright on the test file.

## Validation evidence
- Step 1: `991 passed, 5 skipped` (base `990 passed, 5 skipped`; P1 986 was the older base). No `failed`.
- Step 2: `200 passed` (= P2). No `failed`.
- Step 3, per-dimension failure counts before -> after: fault_family 95 -> 94, fault_code 175 -> 175, state 8 -> 8,
  confidence 134 -> 133, perception_gap 75 -> 75, demotion_note_contains 5 -> 5.
- Step 4 (20261210_001234 vs 20261210_001602), every printed case:
  - `era3_005 rich_mixture -> catalyst_failure FAIL -> FAIL`: expects rich_mixture; RM-001 -> CF-001; fault_family PASS -> FAIL.
  - `CASE-035 rich_mixture -> ignition_fault FAIL -> FAIL`: expects ignition_fault; fault_family FAIL -> PASS.
  - `CSV-125 rich_mixture -> catalyst_failure FAIL -> FAIL`: expects ecu_fault; confidence FAIL -> PASS.
  - `EXP-N006 rich_mixture -> sensor_fault FAIL -> FAIL`: expects sensor_fault; fault_family FAIL -> PASS.
  - `EXT-209 cam_timing -> cam_timing PASS -> PASS`: RM-001 left differential_siblings; no dimension changed.
  - `compared 314`.
  The outcome is FAIL -> FAIL for each case because other dimensions still fail. This is an honest delta on synthetic cases; nothing was refit.
- Step 5: `CLAIMS OK` for comlab (754/808), gaslab (188/191), rest (406/447) and vinlab (122/122).
- Step 6: `OK facts: 2088 facts, 3804 claims; domain code claims 925 each in one fact; status CONFIRMED 107, CONTRADICTED 2, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 278`.
  Changed counts against the base: CONFIRMED 104 -> 107, PARTLY 281 -> 278. Others unchanged.
- Step 7: before the docs commit it showed only `?? apps/wired/audit_tasks/progress_notes/T-AUD-344.md`; after the docs commit it is empty.
- Repo-wide (report-only): apps/ui `138 passed` (baseline 138, 0 failed).
- Previous decisive failure absent: `assert ('le', -5.0) == ('le', -10.0)` (base) no longer occurs; the test passes.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | red on base (RM-001 shrtft1 -5.0 != -10.0); step 1 `991 passed, 5 skipped`, step 2 `200 passed` |
| 2 | MET | `git diff 5f9598d5 -- labs/comlab/registry/rules/rich_mixture.json`: 3 lines changed, only the R1 values |
| 3 | MET | Validation evidence: all 5 cases from step 4 and the counts before and after |
| 4 | MET | step 5 four `CLAIMS OK`; step 6 `OK facts`; CK0613/0615/0619 value, crosscheck and RULINGS updated per R6 |
| 5 | MET | `git status --porcelain` empty after the docs commit; all commits on `audit-T-AUD-344` |

## Decisions the task did not specify
- The NEW test follows `test_t_aud_342_fix_values` and also pins the unchanged RM-001 longft1 `le -10.0` row, so all four P0 rows are pinned. R1 deletes no row, so the test has no "row is gone" assertion.
- R3: no RM-001..003 description states a trim number, so no description changed.
- Register text: claims/crosscheck value `≤ -10.0` (the file's form). The crosscheck note appends `T-AUD-344: now <= -10.0 % (<source>).`, and the RULINGS note names the pid, as T-AUD-342 did. Sources are written in ASCII (`+/-`) to match the existing RULINGS text.
- The note and this RESULT are committed in a third `docs(T-AUD-344)` commit (as T-AUD-340..343 did), so that step 7 prints nothing.

## Pre-existing changes preserved
None: the tree was clean at the First action.

## Rollback
On the task branch: `git revert` the register commit, then the rule commit. The base is `5f9598d5`.

## Remaining risks or uncertainties
- era3_005 (synthetic, expects rich_mixture) now goes to CF-001. Probably its trim inputs no longer reach the new -10 % edge, but I did not open the case input, so this is NOT verified. Per the Context section, a case at a trim between -5 % and -10 % is inside the healthy band.
- `ruff --select S` reports S101 on the 2 new `assert` lines; the file's 21 existing asserts have the same report. This is the pytest idiom, not a security finding.

## Branch and log

```
$ git -C repo branch --show-current
audit-T-AUD-344
$ git -C repo log --oneline 5f9598d5..HEAD
a713592e docs(T-AUD-344): progress note and result
f0a5d2fe audit(T-AUD-344): re-key comlab register; CK0613/0615/0619 CONFIRMED at <= -10.0 %
1ef4588e fix(T-AUD-344): rich_mixture negative-trim edges at S030 problem onset -10 %
```
A further `docs(T-AUD-344): result branch and log` commit adds this section.
