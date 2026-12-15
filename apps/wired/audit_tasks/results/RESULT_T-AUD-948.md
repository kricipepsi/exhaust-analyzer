# Result

Task: `repo/apps/wired/audit_tasks/T-AUD-948_viability_s11_948(2).md`. Note:
`repo/apps/wired/audit_tasks/progress_notes/T-AUD-948.md`.

## Status
completed

## Summary
Audited the 27 S11 candidate cards of `library/cases/cases_petrol.html` for viability. **Verdict counts: 0 VIABLE,
0 FIX, 27 DROP.** `S11.csv` holds only the 75-column v7 header.

Common reasons:
- U: no card states an expected state or a confidence band.
- R: the 12 cards with value tables give trims but no rpm or ECT, so T-AUD-845 rejects the frame
  (`O_REQUIRED=FAIL (missing: rpm, ect)` on 12/12 drafted rows).
- V: the other 15 cards give ranges or signs only.

Own reasons per case:
- Contradictions with the GASLab wiki: catalyst_failure, high_nox_timing_advance, late_ignition_timing.
- An impossible sample: misfire, `G_VALIDITY=FAIL`, sum 10.57.
- A Brettschneider check in the opposite direction to the card's own rule: P_003.
- Cold-start scope: cold_start_enrichment, REAL_006, SMOKE_001.
- E85 rows skipped as non-petrol: P_100.

The engine was not run.

## Files changed
- `repo/apps/wired/audit_tasks/testcsv_v7/slices/S11.md` (created, commit 1)
- `repo/apps/wired/audit_tasks/testcsv_v7/slices/S11.csv` (created, header only, commit 1)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-948.md` (created, commit 2)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-948.md` (created, commit 2)

Scratch, outside the clone and not committed: `C:/4DApp/recheck/T-AUD-948/draft.py`, `draft.csv`.

## Commands executed
- First action: `git status --porcelain` (empty), `git branch --show-current` (`audit-T-AUD-fixes-20261211`),
  `git rev-parse --short HEAD` (`2a8b5b6a` = BASE).
- Preconditions loop: `checked` only.
- Card location: `grep -n "\b<id>\b" D:/4DLab/library/cases/cases_petrol.html` for each id; plain-text reads of
  lines 530-2350 (awk tag strip).
- Draft and checks: `python -I C:/4DApp/recheck/T-AUD-948/draft.py draft.csv`;
  `python -I testcsv_v7/check_case.py draft.csv` (exit 0); `python -I testcsv_v7/gen_case_table.py draft.csv`.
- Wiki: `labs/gaslab/wiki/04_inter_gas_grammar_validity_gates.md:48-50`,
  `labs/gaslab/wiki/05_fault_atlas_part_a.md:67-70,82-100`.
- Verification steps 1-4 (below).

## Validation evidence
- Step 1: `candidate slice: check_case runs on S11.csv in step 3` (base and after).
- Step 2: base `S11.md missing` (exit 1); after `verdicts 27/27 missing 0 dup 0 extra 0` and `csv bad 0` (exit 0).
- Step 3: `0` then `exit 0`. The header-only file still makes the command print (note A4).
- Step 4 after commit 2: see `## Criteria` row 2 and the git lines below.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Steps 1-3 print the after-states above; step 4 prints nothing for this row's files after commit 2. |
| 2 | MET | `git show --stat 563bdf89 d1587095` (and the addendum commit) name only the four `### Files to touch ###` paths. `git diff 2a8b5b6a..HEAD` also shows Cowork's commit `91c52be6`, which is not this row's (see Git). |

## Decisions the task did not specify
- The candidates have no v6 row, so R3 step 2 ran on a scratch draft built from the first petrol "Representative
  Test Cases" row of each card (note A1). The draft family and top fault serve only for the ruling triggers.
- The `rulings` column: the `gen_case_table.py` triggers on the draft for the 12 drafted cards, and `none` for the 15
  cards with no values (note A2).
- A gas-only row without trims was rejected as a FIX (note A3).
- `S11.csv` line ending is LF, to match `S01.csv` (`cmp` identical).

## Pre-existing changes preserved
None existed: `git status --porcelain` was empty at the first action.

## Rollback
`git -C C:/4DApp/repo revert <commit 2> 563bdf89` on the task branch. Both commits only create files.

## Remaining risks or uncertainties
- All 27 are DROP. LIB-P_005 is the nearest to viable (only U and R). If a source gives rpm, ECT and a confidence
  band, it can be reopened.
- The wiki contradictions are judged on the card's own bands, not on the published sources the card cites. Those
  citations were not checked (no live web).

## Findings
- F1. The cards in `cases_petrol.html` never state rpm, ECT, an expected state or a confidence band. Under T-AUD-845
  and T-AUD-841, no card of this file can be a v7 row without an extra source or a ruling on authored idle rpm/ECT.
  This matches T-AUD-938 F1.
- F2. The misfire card's CO₂ band 5–9 % (line 821) is below the triangle floor 14.0
  (`04_inter_gas_grammar_validity_gates.md:50`). It also breaks the card file's own CHEM_001 block rule (line 2258).
  The card describes a sample that GASLab halts as SAMPLE_INVALID.
- F3. The P_003 rule "measured λ > calculated λ + 0.05" (line 770) is not met by its own example TC002. Brettschneider
  on TC002 gives 1.250 against a measured 1.124.
- F4. The idle NOx band of `high_nox_timing_advance` (> 500 ppm) and the HC/CO bands of `late_ignition_timing`
  disagree with `05_fault_atlas_part_a.md:93-94,99`. The catalyst_failure CO₂ > 13 % disagrees with
  CATALYST_OVERWHELMED CO₂ < 12 % (`05_fault_atlas_part_a.md:84`). These are not fixed (out of scope). Which side is
  right is a wiki or source question.

## Git
BASE `2a8b5b6a`. `git -C repo branch --show-current`:
```
audit-T-AUD-fixes-20261211
```
`git -C repo log --oneline 2a8b5b6a..HEAD` (before the addendum commit, which adds one more `audit(T-AUD-948)` line):
```
d1587095 audit(T-AUD-948): progress note and RESULT for S11 viability
563bdf89 audit(T-AUD-948): S11 viability verdicts (27 DROP) and header-only S11.csv
91c52be6 T-AUD-938..940 accepted; SPEC (g) R-IDLE; slice tasks 941-955 (not 948) regenerated; T-AUD-957 registered
```
`91c52be6` is Cowork's commit. It landed on the branch while this row ran, and it is not this row's. It adds SPEC (g)
R-IDLE. That ruling does not change an S11 verdict: candidates have no `vin_idle_rpm_low` (no v6 row, and 0 hits in
`cases_petrol.html`), and the missing ECT and reason U stay (note A6). `check_slice.py 11` re-run after it:
`verdicts 27/27 missing 0 dup 0 extra 0`, `csv bad 0`. `git status --porcelain` after commit 2: empty.
