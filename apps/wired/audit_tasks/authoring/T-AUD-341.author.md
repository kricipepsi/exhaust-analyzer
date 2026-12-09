# T-AUD-341 — authoring sidecar (Windows Cowork, 2026-12-09, overnight pre-author)

Input: the `labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv` dispute FIX rows for `ecu_fault.json` (T-AUD-321 phase 7), split
strictly by rule file (operator 2026-12-05). Tier 2 on Opus 5.5 medium headless (agy out, operator 2026-12-09).
Pattern: REVIEW_T-AUD-339.

### Verified context ###
1. P0 rows, re-derived 2026-12-09 on `audit-T-AUD-336` with the First action's last command:
   `EF-003 longft1 in_range (-5.0, 5.0)`
   `EF-003 shrtft1 in_range (-5.0, 5.0)`
2. Baselines on `audit-T-AUD-336` (2026-12-09): comlab `registry tests` 986 passed, 5 skipped; `apps/wired` 200
   passed; `apps/ui` 138 passed; v7 corpus fault_family 91, fault_code 172 failures (`recheck/scratch/t336_after.txt`).
3. `ecu_fault.json` round-trips byte for byte through `json.dumps(indent=2, ensure_ascii=True)`: yes.
4. The RULINGS rows (fix value and note per claim): `recheck/scratch/fix_rows_20261209.txt`.

### Rulings and the tradeoff that lost ###
- Values per R1, each from the RULINGS fix_value. Lost: deleting both GATING trim rows (EF-003 would fire with no frozen-trim sign); ±2 % (admits healthy STFT noise around 0); a no-movement test (needs a trim time series the payload does not carry).
- One row per rule file. Lost: the ledger's earlier grouping of several files per slice.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1, step 2 | SIMULATED | `recheck/scratch/overnight/simulate.py 341` applied the R1 values, ran both suites and restored the file; the failing pins are the MODIFY tests of Files to touch (`recheck/scratch/overnight/simulate_out.txt`) |
| step 3, step 4 | DEFERRED | the counts block; one line per moved case, then `compared 314` (step 4 ran on runs 20261209_223743 vs 20261209_230430 in the T-AUD-336 review: `compared 314`) |
| step 5, step 6 | DEFERRED | four `CLAIMS OK`; `OK facts` |
| step 7 | DEFERRED | empty |

### Exclusivity ###
Every phase 7 row edits `claims_comlab.csv`, `RULINGS.csv` and `FACTS.csv`: one at a time, each branch from the
previous accepted one.

### Progress hook ###
T-AUD-341: ecu_fault.json FIX (CK0389/CK0390, CK0391/CK0392); pin test, corpus delta, register re-keyed.

### Cold read ###
cold read 2026-12-09: skipped, plan-gated (Plan: NONE; no contradiction grep hit).
