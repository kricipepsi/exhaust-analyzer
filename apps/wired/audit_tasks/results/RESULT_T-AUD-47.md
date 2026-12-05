# Result

## Status
completed

## Summary
Ruled all 186 `RULE` rows in slice 2 of 7 (`CK0287`–`CK0495`) of `apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv` against the wiki registers and `wiki_claims_closing.csv`, including the R5 correction 1 re-check of all 171 `CODE_ONLY`/`INTERNAL` rows (23 `CODE_ONLY` changed to `MISMATCH`, 64 `CODE_ONLY` kept, 84 `INTERNAL` kept): `CODE_ONLY`: 64, `INTERNAL`: 84, `MATCH`: 9, `MISMATCH`: 29.

## Files changed
- `apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv` (modified: 186 `RULE` rows `CK0287`–`CK0495` ruled)
- `apps/wired/audit_tasks/progress_notes/T-AUD-47.md` (updated: readiness challenge, 186-row rulings table with `rechecked` column, `VERIFICATION GATE`, `CODE REVIEW`, `## Time`)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-47.md` (updated: this result)

## Commands executed
- Baseline `crosscheck.py check`: `1117` `verdict 'RULE'` errors, `0` other `ERROR` lines.
- Verification step 1 (`crosscheck.py check` via Git Bash into `/tmp/aud47.txt`): `931` (`verdict 'RULE'`), `0` (other `ERROR` lines).
- Verification step 2 (`git diff -U0 a176637 -- crosscheck_comlab.csv`): `0` (non-RULE rows changed), `186` (rows changed), `CK0287` (first changed), `CK0495` (last changed).
- `git status --porcelain`: only the three deliverables listed above.

## Validation evidence
- Step 1: `931` remaining `RULE` rows (exact match to P4 = 1117 − 186), `0` other `ERROR` lines (baseline was `1117`, `0`).
- Step 2: `0` non-RULE rows changed, `186` slice rows changed, first changed `CK0287`, last changed `CK0495`.

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | `crosscheck.py check` printed `931` (`verdict 'RULE'`) and `0` (other `ERROR` lines). |
| 2 | MET | `git diff -U0 a176637 -- crosscheck_comlab.csv` printed `0`, `186`, `CK0287`, `CK0495`. |
| 3 | MET | `apps/wired/audit_tasks/progress_notes/T-AUD-47.md` discloses the 186-row rulings table (with `rechecked` column) and verdict counts (`CODE_ONLY`: 64, `INTERNAL`: 84, `MATCH`: 9, `MISMATCH`: 29). |

## Decisions the task did not specify
- `CK0433` (`II-001` gate `co2 > 16.0 % vol`) was ruled `MISMATCH` against `W0194` (`~15.5 % vol`) alongside `CK0432` (`CO2 ceiling ~16 % vol`), since `II-001` implements that physical ceiling.
- `CK0468` (`MW-004` `WORN_ENGINE` `CO2 < 12 % vol`) was ruled `MISMATCH` against `W0488` (`11–13 % vol`) rather than `MATCH`, because `< 12` is not an endpoint of `11–13`.
- `CK0493` (`MW-008` `POA_SIGNATURE` `high_idle_hc < 250.0 ppm`) was kept `CODE_ONLY` rather than `MISMATCH` against `CW0255` (`HC > 800 ppm`), because `CW0255` is the idle HC threshold whereas `high_idle_hc` is the high-idle HC drop gate.
- `CK0406` (`EL-003` `EXHAUST_AIR_LEAK` `hc >= 200.0 ppm`) was kept `CODE_ONLY` because `W1512` (`0 – 100 ppm`) is an `idle baseline` envelope and `W1449` (`<= 100 ppm`) is a `RULE_COLLISION` branch bound, not an `EXHAUST_AIR_LEAK` fault signature.
- `CK0453`, `CK0455`–`CK0457`, `CK0460`, `CK0461` (`MW-001`, `MW-002`) name no RPM point in the rule; each was compared against the GASLab idle claim (`W0587`–`W0589`, `W0573`, `W0575`) with the 2500 rpm claim (`W0592`, `W0594`, `W0595`, `W0579`, `W0581`) also noted in `note`.

## Pre-existing changes preserved
- None (worktree was clean at start).

## Rollback
- `git restore apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv` and remove `apps/wired/audit_tasks/progress_notes/T-AUD-47.md` and `apps/wired/audit_tasks/results/RESULT_T-AUD-47.md`.

## Remaining risks or uncertainties
- None; slices 3–7 (`931` `RULE` rows) remain for `T-AUD-48`..`T-AUD-52`.
