# Result

## Status
completed

## Summary
Appended 153 claim rows (`CD1185`–`CD1337`) to `apps/wired/audit_tasks/labaudit/comlab_docs_claims.csv` covering all 140 non-auto candidates (`C1722`–`C1951`) in `docs/Vocabulary/SEMANTIC_CONTRACT.md` per R1–R5.

## Files changed
- `apps/wired/audit_tasks/labaudit/comlab_docs_claims.csv` (appended `CD1185`–`CD1337`)
- `apps/wired/audit_tasks/progress_notes/T-AUD-102.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-102.md` (created)

## Commands executed
- `register.py check --lab comlab --set docs --first C1722 --last C1951` (baseline: `CLAIMS FAIL 140 error(s)`)
- `register.py check --lab comlab --set docs --first C1722 --last C1951` (after edit: `CLAIMS OK comlab/docs range C1722-C1951 candidates 140 covered claims 1337`)
- Range/diff check on `comlab_docs_claims.csv`, `comlab_docs_candidates.csv`, and `labs/comlab/docs` (`0 0`)

## Validation evidence
Step 1 output:
```
classes ANALYSER_SPEC=23 DIAGNOSTIC_THRESHOLD=112 INTERNAL_PARAMETER=390 LEGAL_LIMIT=13 NON_DOMAIN=741 PHYSICAL_CONSTANT=11 RULE_OF_THUMB=1 TYPICAL_RANGE=46
suspect 34
CLAIMS OK comlab/docs range C1722-C1951 candidates 140 covered claims 1337
```
Step 2 output: `0 0`.

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Step 1 prints `classes ...`, `suspect 34`, and `CLAIMS OK comlab/docs range C1722-C1951 candidates 140 covered claims 1337` (P2). |
| 2 | MET | Step 2 prints `0 0` (0 out-of-range claims after `CD1184`; 0 diffs in `comlab_docs_candidates.csv` and `labs/comlab/docs`). |
| 3 | MET | `apps/wired/audit_tasks/progress_notes/T-AUD-102.md` discloses step 1 lines, slice counts (CW=11, other wiki=9, CK=14, earlier CD=6, suspect=4, unlinked domain=18, NON_DOMAIN=91), and the 4-row `suspect` table (`CD1224`, `CD1227`, `CD1277`, `CD1298`). |

## Decisions the task did not specify
- Illustrative JSON payload example values in §4.1 and §4.4 were classified as `INTERNAL_PARAMETER` (consistent with `OW0053`, `OW0054`, and `CD0937`–`CD0941`).
- `lambda_chem ∈ [0.99, 1.01]` in `C1916` (`MW-009`) was split into two `DIAGNOSTIC_THRESHOLD` rows (`0.99` -> `CK0504`, `1.01` -> `CK0506`) per R4.

## Pre-existing changes preserved
None (working tree was clean at start).

## Rollback
`git checkout -- apps/wired/audit_tasks/labaudit/comlab_docs_claims.csv` and remove the untracked note and result files.

## Remaining risks or uncertainties
None.
