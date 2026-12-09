# Result

## Status
completed

## Summary
`mechanical_wear.json` now holds the R1-R3 values: MW-003 ect_c `gt 110.0` (S037, CK0464), MW-009 co `lt 0.1` (S023, CK0502), no MW-007 nox row (S028, CK0487), MW-007 none_present adds P0313/P0314/P0316 (S013, CK0482), and both descriptions are updated. NEW `test_t_aud_340_fix_values` pins them; it failed on the base for the intended reason and passes now. The v7 corpus did not move (0 of 314). The register is re-keyed; CK0464/CK0482/CK0502 are CONFIRMED, CK0465 and CK0487 retired; claims and facts checks print OK.

## Files changed
- `labs/comlab/registry/rules/mechanical_wear.json` (R1-R3; json.dumps, byte-for-byte round-trip checked on the base)
- `labs/comlab/registry/tests/test_mechanical_wear_rules.py` (NEW test; `test_mw003_ect_obd_evidence` 95.0 -> 110.0)
- `labs/comlab/registry/tests/test_oil_live_verdicts.py` (`test_head_gasket_routes_to_mw003`: coolant_temp_c 98.0 -> 112.0, docstring line)
- `apps/wired/audit_tasks/codeaudit/candidates_comlab.csv`, `claims_comlab.csv`, `crosscheck_comlab.csv`
- `labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv`, `retired.csv`, `FACTS.csv`, `FACT_MEMBERS.csv`
- `apps/wired/audit_tasks/progress_notes/T-AUD-340.md`, `T-AUD-340.blocker.json` (soft, validator OK), this file

## Commands executed
First action, Preconditions, Verification steps 1-7 (base and after), the base corpus run, `resync_register.py --register comlab-code --base 12add0cc` (dry run, then `--apply --drop-gone`), `facts/facts.py build`, py_compile, ruff, ruff `--select S`, pyright, the deployed-layout import, `apps/ui` tests. Exact outputs in the progress note.

## Validation evidence
- step 1: base `986 passed, 5 skipped` -> `987 passed, 5 skipped` (no failed). step 2: `200 passed` -> `200 passed`.
- step 3 per-dimension failures, base (run 20261209_233704) -> after (run 20261209_234240): fault_family 91 -> 91, fault_code 172 -> 172, state 7 -> 7, confidence 134 -> 134, perception_gap 75 -> 75, demotion_note_contains 5 -> 5.
- step 4: no case line; `compared 314`. Cases moved: none.
- step 5: `CLAIMS OK group=comlab candidates 754 covered claims 808` (base 755/810), gaslab 188/191, rest 406/447, vinlab 122/122.
- step 6: `OK facts: 2088 facts, 3804 claims; domain code claims 925 each in one fact; status CONFIRMED 94, CONTRADICTED 2, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 291`.
  Changed counts vs base: facts 2089 -> 2088, claims 3806 -> 3804, domain code claims 927 -> 925, CONFIRMED 91 -> 94, PARTLY 296 -> 291, OPEN 1192 -> 1193.
- step 7: empty after commit 3.
- Previous decisive failure absent: the NEW test's base failure `assert [('gt', 95.0)] == [('gt', 110.0)]` no longer occurs.
- Report-only: `apps/ui` `138 passed` (baseline 138).

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | NEW test red on base (`AssertionError: assert [('gt', 95.0)] == [('gt', 110.0)]`), green after; step 1 `987 passed, 5 skipped`, step 2 `200 passed` |
| 2 | MET | `git diff 12add0cc -- labs/comlab/registry/rules/mechanical_wear.json`: MW-003 description + value line, MW-007 description, nox block, 3 DTC codes, MW-009 value line only |
| 3 | MET | per-dimension counts above; step 4 printed no case (0 moved of 314) |
| 4 | MET | four CLAIMS OK, `OK facts`; CK0464/CK0502 (and CK0482) CONFIRMED, CK0487 (and CK0465) retired |
| 5 | MET | `git status --porcelain` empty after commit 3; all commits on `audit-T-AUD-340` |

## Decisions the task did not specify
- CK0465 (v1 `ect_c > 90.0` in the MW-003 description) retired: R3 deletes its literal; R6 lists no action for it. Followed the T-AUD-339 precedent (CK0304, a deleted description clause, retired). Retire line: `CK0465,T-AUD-340,"mechanical_wear.json ect_c v1 > 90.0 history clause deleted from the MW-003 description (S037); verdict kept as history"`.
- CK0466 (line 110 `ect_c > 95.0`, same_as CK0464, on CHANGED K3012): value `> 110.0` in claims and crosscheck; no RULINGS row exists.
- CK0482 (on CHANGED K3078): value `P0300-P0314 and P0316`; RULINGS CONFIRMED with `Stale verdict: it attacked P0300-P0312; the code now holds P0300-P0314 and P0316 (S013).`
- MW-003 description: `ect_c > 110.0 degC (S037 OEM normal upper edge)`; the whole parenthetical `(v1 had ect_c > 90.0 only; v2 tightens to 95.0 and adds chemistry-primary architecture)` dropped, `v1 ERR-MW-002 expanded` kept. MW-007 description: `with low NOx` dropped, `P0300-P0312` -> `P0300-P0314 and P0316`.
- The NEW test also pins the R2 DTC list (exact 16 codes).
- retired.csv: lines appended as literal text (the file quotes every reason, which `csv` QUOTE_MINIMAL does not reproduce); parsed back with `csv`.
- Register value literal `< 0.10` (R1 form); the JSON writes `0.1`.
- Commit 3 holds the note, blocker record and RESULT, so that step 7 prints nothing (precedent `f831efee`).

## Pre-existing changes preserved
- At launch `PROGRESS.md` had a ledger edit (soft STATE-MISMATCH, blocker record). I did not touch it; it had disappeared from the working tree before my first commit.
- `ab7977f7` (T-AUD-349 facts rebuild, Cowork) landed on this branch between BASE and commit 1; kept. Step-6 baseline re-taken after it: unchanged counts.

## Rollback
Revert the task commits on `audit-T-AUD-340` (`git revert b53f5ead 0038c187 75a91e0b`), or drop the branch.

## Remaining risks or uncertainties
- The crosscheck `line` column is stale for CK0502 (415; the claim now sits on 410), as for CK0310 after T-AUD-339; I did not change that column.
- F0250's six wiki claims (W0420 `< 50 ppm` and others) are now an OPEN fact without a ruling; the wiki NOx floor stays for a wiki row.
- The v7 corpus did not exercise any of the changed rows (0 moved); the values are pinned by tests only.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-340
$ git -C repo log --oneline 12add0cc..HEAD
b53f5ead docs(T-AUD-340): progress note, soft blocker record, result
0038c187 fix(T-AUD-340): register: comlab re-keyed from 12add0cc (47 moved, 4 changed, 1 gone); CK0464/CK0482/CK0502 CONFIRMED; CK0466 value > 110.0; CK0465 (v1 clause) and CK0487 (nox row) retired; facts rebuilt (CONFIRMED 91 -> 94, PARTLY 296 -> 291, OPEN 1192 -> 1193)
75a91e0b fix(T-AUD-340): mechanical_wear FIX slice: MW-003 ect_c > 95.0 -> > 110.0 (S037, CK0464/0465); MW-009 co < 0.15 -> < 0.10 (S023, CK0502); MW-007 idle NOx row dropped (S028, CK0487); MW-007 none_present + P0313/P0314/P0316 (S013, CK0482); NEW test_t_aud_340_fix_values; v7 corpus unchanged (0 moved of 314)
ab7977f7 T-AUD-349 facts rebuild: 17 paper verdicts enter FACTS.csv (F0331 CONFIRMED -> OPEN, verdicts disagree: CK0611 CONFIRMED vs W0411 PARTLY); facts check OK
(plus one later docs commit that adds this Branch and log section)
```
ab7977f7 is Cowork's T-AUD-349 commit, not this task's.
