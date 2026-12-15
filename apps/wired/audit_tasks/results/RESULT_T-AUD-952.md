# Result

## Status
completed

## Summary
S15 (27 candidate cases, GAS-GIV-001 .. NS-C03) audited for viability. Verdicts: **0 VIABLE, 0 FIX, 27 DROP**.
`S15.csv` holds the 75-column header only.
- GAS-GIV-001 and GAS-HPF-001 (`Vol7.md`): both fail `G_LAMBDA` at idle, and the document does not explain the
  difference. GIV's lean idle (O₂ 4.00, λ 1.238) is also the opposite direction of our wiki (`wiki-dispute`), and its
  idle values cite only Vol7 ref [9], our own suite file. For HPF, the formula λ 0.855 lies outside the wiki band
  λ < 0.85, so no correction fits both.
- VOL8-1 and VOL8-4 (`Vol8.md`): prose proposals with no numbers. VOL8-1's first symptom is cold-start stalling.
- NS-A01 .. NS-C03 (`NonStartCases.md`, own-wiki-derived): no gas or OBD value (N). The cards are crank-no-start
  cases (K: T-AUD-831). There is no primary second source (W). NS-C01..C03 are `basic`. These are the same reasons
  as S13 VOL4-E15..E30.

## Files changed
- `repo/apps/wired/audit_tasks/testcsv_v7/slices/S15.md` (created, commit 1)
- `repo/apps/wired/audit_tasks/testcsv_v7/slices/S15.csv` (created, header only, commit 1)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-952.md` (created, commit 2)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-952.md` (created, commit 2)
- Scratch, outside the clone: `C:/4DApp/recheck/T-AUD-952/draft.py`, `draft.csv`.

## Commands executed
- First action: `git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD` → BASE `9d4b89cf`.
- Preconditions loop → `checked`.
- `C:/4DApp/.venv/Scripts/python.exe -I apps/wired/audit_tasks/testcsv_v7/check_case.py C:/4DApp/recheck/T-AUD-952/draft.csv` (exit 0).
- `C:/4DApp/.venv/Scripts/python.exe -I apps/wired/audit_tasks/testcsv_v7/gen_case_table.py C:/4DApp/recheck/T-AUD-952/draft.csv`.
- `grep -rli <DTC>` over the six primary article folders of `D:/4DLab/library/cases/` (second-source search).
- Verification steps 1-4.

## Validation evidence
```
# 1.
candidate slice: check_case runs on S15.csv in step 3
# 2.
verdicts 27/27 missing 0 dup 0 extra 0
csv bad 0
exit 0
# 3.
0
exit 0
# 4.
?? apps/wired/audit_tasks/progress_notes/T-AUD-952.md
?? apps/wired/audit_tasks/progress_notes/T-AUD-953.md
?? apps/wired/audit_tasks/testcsv_v7/slices/S16.csv
?? apps/wired/audit_tasks/testcsv_v7/slices/S16.md
```
(Step 4 above is after commit 1. The note and this RESULT are in commit 2. `T-AUD-953.md`, `S16.csv` and `S16.md`
belong to the parallel row S16; I did not touch them.) The base failure `S15.md missing` (exit 1) is gone.

Key check lines from the draft:
- `GAS-GIV-001 | ... G_LAMBDA=FAIL (lambda_chem=1.186; lambda_analyser=1.238; diff=0.052; tol=0.05) | G_LAMBDA_2500=PASS (... diff=0.006)`
- `GAS-HPF-001 | ... G_LAMBDA=FAIL (lambda_chem=0.855; lambda_analyser=0.794; diff=0.061; tol=0.05) | G_LAMBDA_2500=PASS (... diff=0.012)`
- VOL8-1, VOL8-4 and all 23 NS rows: all nine checks `ABSENT`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Verification steps 1-4 print the after-states above: step 1 the fixed line; step 2 `verdicts 27/27 missing 0 dup 0 extra 0`, `csv bad 0`; step 3 `0`, `exit 0` (header-only CSV); step 4 shows no S15 file. |
| 2 | MET | `git show --stat 3a1a2265`: only `slices/S15.csv`, `slices/S15.md`. Commit 2: only the note and this RESULT. |

## Decisions the task did not specify
- The draft of each NS row holds the first DTC of the card, `primary_symptom=non_starter`, `fuel_type=petrol` and
  family `non_starter`. `rulings` are the `gen_case_table.py` triggers on that draft (S13 pattern).
- A `G_LAMBDA=FAIL` in Vol7 that the document does not explain is a DROP reason, as S14 did (GAS-IMIS-001,
  GAS-POA-001). Vol7 states that its λ is the Brettschneider value (`Vol7.md:4`).
- GAS-HPF-001: I did not FIX λ to the formula value 0.855, because that value falls outside the wiki λ < 0.85
  (06a:54, ontology :374). I did not blank λ (T-AUD-932), because that only hides the inconsistency. Context rule:
  when in doubt, keep a wrong expected value out of v7.
- Line refs in `S15.md` use `CE/` and `NS` abbreviations defined in its header (S13 style).

## Pre-existing changes preserved
At base: `progress_notes/T-AUD-951.md` and `slices/S14.csv` were untracked (parallel row S14, later committed by
that row and Cowork). During the run: `progress_notes/T-AUD-953.md`, `slices/S16.csv` and `slices/S16.md` were
untracked (parallel row S16). I did not touch any of them.

## Rollback
`git -C C:/4DApp/repo revert <commit>` for commit 1 (`3a1a2265`) and commit 2, on branch
`audit-T-AUD-fixes-20261211`. No other state changed.

## Remaining risks or uncertainties
- Vol7 and Vol8 outside citations were not checked (no live web).
- GAS-HPF-001 is a near miss: λ 0.855 is 0.005 above the wiki bound. A reviewer can accept it as FIX with
  `lambda_analyser` 0.855 if the 0.85 bound is meant to be soft.

## Findings
- **wiki-dispute** GAS-GIV-001: Vol7 idle O₂ 4.00 and λ 1.238 (lean; `Vol7.md:37`, card at `:598`) against
  FAULT_GDI_INTAKE_VALVE_CARBON (`labs/gaslab/wiki/06a_fault_atlas_oil_mechanical.md:44`: O₂ below 0.5 %, λ below
  1.0; ontology `:336,338`). Weak evidence for Vol7's side: its idle values cite only [9]
  (`gaslab_suite_with_dna.csv`, our own file). Vol8 (`:65`, ref 17) and v6 CASE-033/MECH-005 (O₂ 1.0-1.5, λ 0.98-1.02)
  do not settle the direction either.
- Vol7 states λ values that disagree with the Brettschneider value of its own gases (GIV, HPF here; IMIS, POA, WVT
  in S14). The matrix λ column seems to be computed with a different formula.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 9d4b89cf..HEAD
3a1a2265 audit(T-AUD-952): S15 viability verdicts, 27 DROP
040396be T-AUD-951 accepted: S14 7/0/20
6c54dc9e docs(T-AUD-951): RESULT branch log
09b21ca1 docs(T-AUD-951): S14 progress note and RESULT
cc2ede4c audit(T-AUD-951): S14 viability verdicts and v7 rows (7 VIABLE, 0 FIX, 20 DROP)
b538bd19 T-AUD-949 accepted: S12 0/1/26
```
Only `3a1a2265` (and commit 2) are this row's. The other commits since BASE come from the parallel row T-AUD-951 and
from Cowork acceptances on the shared branch.
