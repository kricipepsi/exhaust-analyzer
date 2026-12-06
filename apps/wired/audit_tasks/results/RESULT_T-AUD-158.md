# Result

## Status
completed

## Summary
Appended the SymptomLab docs claim register slice 2: SD0127-SD0241 (115 rows: 70 domain, 45 `NON_DOMAIN`) for the 99
non-auto candidates C0157-C0333 (DLD, BDD, ADR, SYMPTOM_VOCABULARY) to `labaudit/symptomlab_docs_claims.csv`, below the
unchanged slice-1 rows. Every domain claim links to a wiki root (directly or through an earlier SD root) or is a new
unlinked root; no figure differs from its wiki counterpart under the same condition, so `suspect` is 0.

Branch and log:
```
$ git -C C:/4DApp/repo branch --show-current
fix/T-AUD-158
$ git -C C:/4DApp/repo log --oneline 91af4308..HEAD
f0da5225 audit(T-AUD-158): SymptomLab docs claim register C0157-C0333 (SD0127-SD0241)
```
(base `91af4308` = the tip of the accepted T-AUD-41 row the branch was cut from.)

## Files changed
- `repo/apps/wired/audit_tasks/labaudit/symptomlab_docs_claims.csv`: +115 rows (committed `f0da5225`).
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-158.md`: created (not committed).
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-158.md`: created (not committed).

## Commands executed
- First action and Preconditions (branch `fix/T-AUD-158`, clean status, 127 lines; `checked`, no `MISSING`).
- Baseline: `register.py check --lab symptomlab --set docs --first C0157 --last C0333` → `CLAIMS FAIL 99 error(s)`, all `uncovered`.
- Row generation from stdin with `C:/4DApp/.venv/Scripts/python.exe -I -` (append with `csv.writer`, `\n`, UTF-8).
  A first pass linked repeats to a non-root slice-2 row; restored with `git restore` and regenerated before commit.
- Verification steps 1 and 2 as written in the task; extra full-range `register.py check --lab symptomlab --set docs`.
- `git add <claims path>`, then `git commit` on `fix/T-AUD-158`.

## Validation evidence
Step 1:
```
classes INTERNAL_PARAMETER=135 NON_DOMAIN=105 TYPICAL_RANGE=1
suspect 0
CLAIMS OK symptomlab/docs range C0157-C0333 candidates 99 covered claims 241
```
No `ERROR` line; the previous failure (`CLAIMS FAIL 99 error(s)`, 99 uncovered) is gone. Full range: `CLAIMS OK
symptomlab/docs candidates 211 covered claims 241`.
Step 2: `0 0`. `git status --porcelain` lists only the note and this RESULT.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | step 1 output above: `classes …`, `suspect 0`, then P2 with `<N>` = 241 |
| 2 | MET | step 2 printed `0 0` |
| 3 | MET | note § VERIFICATION GATE (step 1 lines), § Link counts (SW 32 by root / 1 direct, other wiki 5 by root, RK 0, suspect 0, unlinked 5), § Suspect rows (none, so the table is empty) |

## Decisions the task did not specify
- Numbers written as words ("seven valid tier_1 values", "a seventh tier_1", "three tier_2", "six … to seven", "Two
  tier_1 categories") get no row: no register holds a word value and the checker matches digits. BDD:51, ADR:252 and
  ADR:253 are therefore `NON_DOMAIN`.
- ADR-0003's "exactly 18 at construction" is a new root (SD0177, validator count under the superseded ADR-0003), not a
  suspect against the live 21. Legacy catalog-size statements link to SW0095 (first at SD0190), per R4.
- "6 × 3" of ADR-0003 is two new roots (SD0188, SD0189). "3 StrEnums" (SD0131) and the "~35 %" misleading-report rate
  (SD0181, TYPICAL_RANGE) are new unlinked roots.
- Repeats of a slice-1 quantity link to its SD root (SD0006, SD0013-SD0016, SD0007, SD0053, SD0054, SD0061), as slice 1 did.
- Link counts are given both as the direct `same_as` and by root, because 64 of 70 domain rows link through an SD id.

## Pre-existing changes preserved
None existed (`git status --porcelain` was empty at start). SD0001-SD0126 are unchanged (115 insertions, 0 deletions).

## Rollback
`main` is untouched. On `fix/T-AUD-158`, drop commit `f0da5225` (`git -C C:/4DApp/repo revert f0da5225`, or re-cut
the branch from `91af4308`). Delete the note and this RESULT if rejected.

## Remaining risks or uncertainties
- The word-number decision leaves the Tier-1 count 7 / Tier-2 count 3 stated in words (BDD:51, ADR:252-254) without a row;
  the reviewer can add them if word values are wanted.
- Wording conflict, not a number: ADR_SymptomLab.md:192 says `validate()` / `resolve()` enforce the 21-pair invariant;
  DLD_SymptomLab.md:98 says `validate()` does not (the constructor does). A fix row may want to align them.
- Context use is `ABSENT` (no meter available in this session).
