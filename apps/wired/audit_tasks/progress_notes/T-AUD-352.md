# T-AUD-352 progress note

Task: `repo/apps/wired/audit_tasks/T-AUD-352_no_fault_nf002_co_352(2).md` (plan: NONE).

BASE_RUN: 20261210_005156

## Baseline (First action, 2026-12-09T23:51Z)

- `git status --porcelain`: empty. Branch `audit-T-AUD-352`. `BASE` = `9a20641e` (9a20641eb7d658439fa9a75f61eea29a8b0fa785).
- P0 lines printed exactly: `NF-001 co le 0.3`, `NF-001 o2 le 0.5`, `NF-001 nox le 50.0`, `NF-002 co le 0.05`,
  `NF-002 o2 le 0.5`, `NF-002 nox le 50.0`.
- Preconditions: `checked`, no `MISSING`.
- Step 1 (comlab `registry tests`): `995 passed, 5 skipped in 9.54s` (P1 said 986 on audit-T-AUD-336; earlier rows added tests).
- Step 2 (apps/wired): `200 passed in 8.52s`.
- Step 5: `CLAIMS OK` comlab 754/808, gaslab 188/191, rest 406/447, vinlab 122/122.
- Step 6: `OK facts: 2088 facts, 3804 claims; domain code claims 925 each in one fact; status CONFIRMED 114, CONTRADICTED 2, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 271`.
- v7 base run `20261210_005156`: fault_family 96, fault_code 175, state 8, confidence 132, perception_gap 75,
  demotion_note_contains 5.

## Readiness challenge

(a) Starting state matches: clean tree, branch `audit-T-AUD-352`, BASE `9a20641e`, P0 lines exact.
(b) The NEW `test_t_aud_352_fix_values` asserts NF-002 `co` is `("le", 0.1)`; on the base the row is `("le", 0.05)`,
    so it must fail on that assertion (recorded below after the run).
(c) Independently derived: R1 new value 0.10 → json literal `0.1`; R3: NF-002's description
    (`grep -n "0.05" no_fault.json` → only line 129, the value) states no `0.05`, so no description edit. CK0535
    (`co le 0.3`) and CK0537 (`o2 le 0.5`) stay.
(d) No contradiction blocks implementation. One SOFT finding (see Assumptions): CK0544 has no `RULINGS.csv` row; its
    fact F0274 is ruled on the CK0535 row, which both "Keep CK0535" and R6 target.
(e) Teach-back: raise NF-002's CO gate from `le 0.05` to `le 0.10` in `no_fault.json`, pinned by a new test that fails on
    the base and passes after, then re-key the audit register (CK0544 value, crosscheck, ruling) and rebuild facts. The
    decisive checks are the new test's red→green, four `CLAIMS OK`, `OK facts`, and a clean `git status`.

## Assumptions worked past

- SOFT (CONTRADICTION, recorded in `T-AUD-352.blocker.json`): `RULINGS.csv` has no `CK0544` anchor
  (`grep -n CK0544 labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv` → no line); facts.py allows one ruling per fact and
  CK0535 and CK0544 are both in F0274. I set the one CK0535 row to `CONFIRMED`, empty `fix_value`/`dispute`, row
  `T-AUD-352`, with a note that carries both the `kept:` reason for CK0535 and the R6 stale-verdict text for CK0544.
- The claims `value` for CK0544 becomes `≤ 0.1`: the code literal is `0.1` (json.dumps of 0.10), and the claims file
  keeps the `≤ <literal>` form.

## Red gate (R4)

On the base rule file, `test_t_aud_352_fix_values` failed with the intended line:
`E  AssertionError: NF-002 co: {'pid': 'co', 'operator': 'le', 'value': 0.05, ...}` / `assert ('le', 0.05) == ('le', 0.1)`
(`1 failed, 9 passed`). After the R1 edit: `10 passed`.

## Work

- R1: NF-002 `co` `le 0.05` → `le 0.1`, written with `json.dumps(d, indent=2, ensure_ascii=True)` and no trailing newline
  (round trip on the base proved byte-identical: `True`). One-line diff. R2: no DTC row. R3: the description states no
  `0.05`, so it is unchanged.
- Commit 1 `459c03c3`: rule and NEW test.
- R6 dry run: `CHANGED K3345 labs/comlab/registry/rules/no_fault.json:129->129 "value": 0.1,`; `moved 0 changed 1 gone 0`.
  `git show 9a20641e:labs/comlab/registry/rules/no_fault.json | sed -n '129p'` → `"value": 0.05,`, the line I edited.
  Applied with `--apply --drop-gone`. CK0544: claims value `≤ 0.1`, crosscheck code_value `≤ 0.1` plus the
  T-AUD-352 note; RULINGS CK0535 and CK0537 rows CONFIRMED (see Assumptions). `facts.py build`.
- Commit 2 `842fd49a`: the register files and FACTS.csv (FACT_MEMBERS.csv and retired.csv did not change).

## VERIFICATION GATE

| step | output | expected | verdict |
|---|---|---|---|
| 1 | `996 passed, 5 skipped` | passed, no failed (base 995 + NEW test) | PASS |
| 2 | `200 passed` | passed, no failed (base 200) | PASS |
| 3 | fault_family 96, fault_code 175, state 10, confidence 132, perception_gap 75, demotion 5 | counts block | PASS (state 8 → 10) |
| 4 | `CSV-068 exhaust_leak -> no_fault FAIL -> FAIL`, `YAML-CSV68 exhaust_leak -> no_fault FAIL -> FAIL`, `compared 314` | moved cases, then `compared 314` | PASS |
| 5 | four `CLAIMS OK` (comlab 754/808, gaslab 188/191, rest 406/447, vinlab 122/122) | four CLAIMS OK | PASS |
| 6 | `OK facts: ... CONFIRMED 116, CONTRADICTED 2, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 269` | OK facts | PASS |
| 7 | only this note and its blocker record before the final commit; empty after it | nothing | PASS (rechecked after commit 3) |
| report-only apps/ui | `138 passed` | 138 passed | PASS |

Corpus delta: CSV-068 and YAML-CSV68 are synthetic (`provenance_flags_json` all `synthetic`; CO 0.08 %, O2 0.3 %,
P0171; expected LC-002 `lean_condition`; library conclusion `Ghost_Lean_DTC_False_Trigger`). Before, both went to EL-001
(`exhaust_leak`). Now NF-002 wins them because 0.08 ≤ 0.10. Both cases failed fault_family and fault_code before and
still fail them. The state dimension moves PASS → FAIL (expected `named_fault`). This is an honest delta (R5); no case
and no rule was refit.

## CODE REVIEW

- Scope: the diff is `no_fault.json` (1 line), `test_no_fault_rules.py` (+15 lines), the R6 register files (1 line
  each in candidates, claims and crosscheck, 2 rows in RULINGS, 2 rows in FACTS). Everything is in `### Files to touch ###`.
- Pattern: the test copies `test_t_aud_351_fix_values` (expected dict, one row per pid, operator and value).
- The test also pins the kept CK0535 and CK0537 edges, so a later slice cannot move them without a failing test.
  R1 deletes no row, so the test has no "gone" assertions.
- ruff `All checks passed!`; pyright `0 errors, 0 warnings`.
- Verdict: CLEAN.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck + baseline + implementation + verification | 2026-12-09T23:51:13Z | 2026-12-09T23:56:52Z | 5 | ABSENT |
