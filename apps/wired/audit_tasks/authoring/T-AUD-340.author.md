# T-AUD-340 — authoring sidecar (Windows Cowork, 2026-12-09, overnight pre-author)

Input: the `labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv` dispute FIX rows for `mechanical_wear.json` (T-AUD-321 phase 7), split
strictly by rule file (operator 2026-12-05). Tier 2 on Opus 5.5 medium headless (agy out, operator 2026-12-09).
Pattern: REVIEW_T-AUD-339.

### Verified context ###
1. P0 rows, re-derived 2026-12-09 on `audit-T-AUD-336` with the First action's last command:
   `MW-003 ect_c gt 95.0`
   `MW-007 nox lt 80.0`
   `MW-009 co lt 0.15`
2. Baselines on `audit-T-AUD-336` (2026-12-09): comlab `registry tests` 986 passed, 5 skipped; `apps/wired` 200
   passed; `apps/ui` 138 passed; v7 corpus fault_family 91, fault_code 172 failures (`recheck/scratch/t336_after.txt`).
3. `mechanical_wear.json` round-trips byte for byte through `json.dumps(indent=2, ensure_ascii=True)`: yes.
4. The RULINGS rows (fix value and note per claim): `recheck/scratch/fix_rows_20261209.txt`.

### Rulings and the tradeoff that lost ###
- Values per R1, each from the RULINGS fix_value. Lost: MW-009 CO: deleting the row (the rule would lose its DEFINITIVE CO evidence), and 0.06 % (the S014 analyser MPE, too close to noise); MW-003 ECT: 105 °C (still inside the S037 band).
- One row per rule file. Lost: the ledger's earlier grouping of several files per slice.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1, step 2 | SIMULATED | `recheck/scratch/overnight/simulate.py 340` applied the R1 values, ran both suites and restored the file; the failing pins are the MODIFY tests of Files to touch (`recheck/scratch/overnight/simulate_out.txt`) |
| step 3, step 4 | DEFERRED | the counts block; one line per moved case, then `compared 314` (step 4 ran on runs 20261209_223743 vs 20261209_230430 in the T-AUD-336 review: `compared 314`) |
| step 5, step 6 | DEFERRED | four `CLAIMS OK`; `OK facts` |
| step 7 | DEFERRED | empty |

### Exclusivity ###
Every phase 7 row edits `claims_comlab.csv`, `RULINGS.csv` and `FACTS.csv`: one at a time, each branch from the
previous accepted one.

### Progress hook ###
T-AUD-340: mechanical_wear.json FIX (CK0464, CK0502; del CK0487); pin test, corpus delta, register re-keyed.

### Cold read ###
cold read 2026-12-09: skipped, plan-gated (Plan: NONE; no contradiction grep hit).
