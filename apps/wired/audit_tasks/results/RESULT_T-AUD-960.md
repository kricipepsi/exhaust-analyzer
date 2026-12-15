# Result

## Status
completed

## Summary
I re-audited S11 (27 candidate cards of `D:/4DLab/library/cases/cases_petrol.html`) under SPEC (g).
**Verdict counts: 0 VIABLE, 1 FIX, 26 DROP** (the first audit had 27 DROP). The FIX is LIB-P_100, a gas-only row from
test case TC016 (card line 590), made under R-OBD-PARTIAL. Its state and band come from R-STATE (`no_fault`, 0.0-0.35).
Of the 26 DROP lines, 6 carry `wiki-dispute` (R-WIKI). 4 are DROP because the card's deciding evidence is OBD data
(R-OBD-PARTIAL; one of them, the cold-start case, is also out of scope). 1 is a card whose own decisive λ rule fails on
every one of its rows (LIB-P_003). 15 are cards with no value table (V, as in the first audit, some also out of scope).
No line now drops for a missing state or band.

## Files changed
- `repo/apps/wired/audit_tasks/testcsv_v7/slices/S11.md` (rewritten whole; commit `9570e38c`)
- `repo/apps/wired/audit_tasks/testcsv_v7/slices/S11.csv` (header + 1 row; commit `9570e38c`)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-960.md` (new; commit 2, log pasted in commit 3)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-960.md` (new; commit 2, log pasted in commit 3)

Scratch, outside the clone: `C:/4DApp/recheck/T-AUD-960/build_draft.py`, `draft.csv` (every TC row of the 12 table cards).

## Commands executed
- First action, Preconditions (`checked`, no `MISSING`), Verification steps 1-4 on base and after.
- `check_case.py C:/4DApp/recheck/T-AUD-960/draft.csv` (all 40 TC rows of the 12 table cards).
- `gen_case_table.py slices/S11.csv` → `LIB-P_100 | 841, 789, 811`.
- Reads: SPEC (a)-(c), (e), (f), (g); the 12 table cards; `05_fault_atlas_part_a.md:36-112`, `04_...gates.md:46-51`,
  `gas_lab_ontology.yaml:99-184`; `PROGRESS_ERA8.md:58` (T-AUD-841).

## Validation evidence
- Step 1: `candidate slice: check_case runs on S11.csv in step 3`.
- Step 2: `verdicts 27/27 missing 0 dup 0 extra 0` / `csv bad 0` (exit 0).
- Step 3: `1` / `exit 0`. Row LIB-P_100: G_RANGE PASS, G_VALIDITY PASS (VALID; sum 15.56), G_LAMBDA PASS
  (1.003 vs 0.997, diff 0.006), O_RANGE and O_REQUIRED ABSENT (no OBD column), C_NOFAULT PASS.
- Step 4: after commit 1, the only lines are ` M apps/wired/audit_tasks/PROGRESS.md` (Cowork's edit, not this row's)
  and this row's note/RESULT before commit 2.
- The previous decisive failure is gone: the 27/27 DROP on reason U (no band) is gone. `grep -c 'U,' S11.md` gives `0`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Steps 1-3 print the after-state lines above; step 4 shows no line for this row's files after commit 2 (checked at finish). |
| 2 | MET | `git show --stat 9570e38c`: only `S11.md`, `S11.csv`; commit 2 only the note and RESULT. |

## Decisions the task did not specify
- Choice of test-case row: when a card has several rows, I used the one that passes every check and lies inside the
  wiki bands (P_100: TC016, the only row with HC inside the wiki 0-35 ppm). Note A1.
- E0/E5/E10 are petrol; E85 is not (note A2). TC016 is E5 → `fuel_type` `petrol`.
- Gas-only row: `engine_temp`, `fuel_status`, `bank_config`, VIN columns and the three v7 sensor columns are blank because
  the card does not state them. `active_labs` is `GAS`. `lab_decidability` is `GASLab|OBD|DTC`, from
  `build_lab_decidability` (note A3).
- T-AUD-841 does not move a gas-only row's expected value: it is an OBDLab thermal-gate fix, and the row sends no OBD
  frame (note A4).
- `rulings` = the `gen_case_table.py` triggers (note A5). DROP lines keep the first audit's trigger lists.
- "Separate band" test: a case value outside the wiki/ontology band, where the card band does not reach the wiki band
  for that value (note A6). On that test LIB-P_001 (CO) and LIB-P_005 (HC) become new `wiki-dispute` lines.
- `source_path` in the CSV is the full `D:/4DLab/...` path (SPEC (a)). In `S11.md` it keeps the first audit's form
  `library/cases/cases_petrol.html:<line>`.

## Findings
`wiki-dispute` (R-WIKI; Cowork opens the research row):
1. LIB-catalyst_failure: card CO₂ > 13 % (`cases_petrol.html:609`) vs CATALYST_OVERWHELMED CO₂ < 12 %
   (`05_fault_atlas_part_a.md:84`); card HC 200-400 (`:610`) vs CATALYST_NOT_LIGHTING_OFF HC 75-125 (`05:79`).
2. LIB-P_001: rows CO 0.17-0.33 % (`:738-741`) vs LEAN_MIXTURE CO < 0.1 % (`05:49`, `gas_lab_ontology.yaml:128`).
3. LIB-misfire: card CO₂ 5-9 % (`:821`) gives triangle sums 9.3-11.2, SAMPLE_INVALID by `04_...gates.md:50`.
   Also a wiki-internal tension: the IGNITION_MISFIRE band (`05:54`: CO₂ < 10 %, O₂ > 3 %, CO normal-low) admits
   sums below 14, which the validity gate makes SAMPLE_INVALID.
4. LIB-P_005: card HC 400-2000 (`:899`) vs RICH_MIXTURE HC "normal–moderate" (`05:44`), set to 0-300 in
   `gas_lab_ontology.yaml:115`.
5. LIB-high_nox_timing_advance: card idle NOx > 500 (`:1105`) vs over-advance idle NOx 20-60 (`05:93`).
6. LIB-late_ignition_timing: card HC 50-150, CO 0.8-2.0 (`:1167-1169`) vs retard HC 300-800, CO 0.05-0.15 (`05:99`).

Other: LIB-P_003's decisive rule, measured λ > calculated λ + 0.05 (`:770`), fails on all three of its own rows
(calculated is the higher one each time). The card contradicts itself, so this is not a wiki dispute.

## Pre-existing changes preserved
` M apps/wired/audit_tasks/PROGRESS.md` and, at the finish, ` M` on the task files T-AUD-943..955 and 957-961
(Cowork's concurrent edits) were left unstaged and untouched. The S04/S05 and T-AUD-962 files seen at
First action were committed by their own rows/Cowork during this session (`git log ce228a9d..HEAD`); not touched.

## Rollback
`git -C C:/4DApp/repo revert <commit-2> 9570e38c` on the task branch (no `main` involvement).

## Remaining risks or uncertainties
- The gas-only LIB-P_100 row expects `no_fault` with an absent ECT and an absent fuel-system status (T-AUD-811,
  T-AUD-789 triggers). R-STATE's default band 0.0-0.35 holds whatever abstention these cause, but a later logic row
  may still disagree.
- `expected_state` `no_fault` is taken from R-STATE word for word. v6 has no row with that state value (v6 no-fault
  rows use `insufficient_evidence`). A consumer that reads only v6 state values must accept it.
- The Time table shows 5 minutes, as the clock measured; the reading looks short for the work.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline ce228a9d..HEAD
10e6afcc docs(T-AUD-960): progress note and RESULT for S11 re-audit
9570e38c audit(T-AUD-960): S11 re-audit under SPEC (g): 1 FIX (LIB-P_100 gas-only row), 26 DROP, 6 wiki-dispute
6f9085a9 T-AUD-942 accepted; re-audit row T-AUD-962
6de3ee57 docs(T-AUD-942): RESULT records the shared-index commits
3f38601f T-AUD-941 accepted; re-audit row T-AUD-961
d55631ae docs(T-AUD-941): RESULT branch and log section
4d5189d6 audit(T-AUD-942): S05 viability verdicts (27 DROP) and header-only S05.csv
d2db586b docs(T-AUD-941): progress note and RESULT for S04 viability
c602b189 audit(T-AUD-941): S04 viability verdicts (28 DROP) and header-only S04.csv
```
This row's commits are `9570e38c`, `10e6afcc` and the docs commit that adds this log; the others belong to the
S04/S05 rows and Cowork on the shared branch.
