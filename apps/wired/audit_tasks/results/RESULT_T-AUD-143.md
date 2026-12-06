# Result

## Status
completed

## Summary
Classified all 180 non-auto candidates in `C0186-C0426` (`docs/LLD_DTCLab.md` and `docs/DLD_DTCLab.md`) into 205 claim rows (`TD0190-TD0394`: 115 domain, 90 `NON_DOMAIN`) appended to `apps/wired/audit_tasks/labaudit/dtclab_docs_claims.csv`, linked to the DTCLab wiki (`TW`, 19), DTCLab code (`RK`, 14), and earlier doc (`TD`, 62) registers, with 8 slice-2 `suspect` mismatches flagged.

## Files changed
- `apps/wired/audit_tasks/labaudit/dtclab_docs_claims.csv` (appended `TD0190-TD0394`)
- `apps/wired/audit_tasks/progress_notes/T-AUD-143.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-143.md` (created)

## Commands executed
- `C:/4DApp/.venv/Scripts/python.exe -I register.py check --lab dtclab --set docs --first C0186 --last C0426` (baseline failed with 180 uncovered errors; post-edit passed)
- `C:/4DApp/.venv/Scripts/python.exe -I -c "import csv; print(sum(1 for r in csv.DictReader(open('dtclab_docs_claims.csv', encoding='utf-8')) if r['claim_id'] > 'TD0189' and not 'C0186' <= r['cand_id'] <= 'C0426'))"`
- `git diff --name-only -- apps/wired/audit_tasks/labaudit/dtclab_docs_candidates.csv labs/dtclab/docs`
- `git status --porcelain`

## Validation evidence
- Step 1:
  ```
  classes ANALYSER_SPEC=6 DIAGNOSTIC_THRESHOLD=41 INTERNAL_PARAMETER=153 NON_DOMAIN=193 PHYSICAL_CONSTANT=1
  suspect 15
  CLAIMS OK dtclab/docs range C0186-C0426 candidates 180 covered claims 394
  ```
- Step 2: `0 0`

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | `register.py check --lab dtclab --set docs --first C0186 --last C0426` exited 0 and printed `classes ...`, `suspect 15`, and `CLAIMS OK dtclab/docs range C0186-C0426 candidates 180 covered claims 394` |
| 2 | MET | Out-of-range claim count and diff line count printed `0 0`; `git status --porcelain` lists only the three target files |
| 3 | MET | `apps/wired/audit_tasks/progress_notes/T-AUD-143.md` discloses step 1 lines, link counts (TW=19, other wiki=0, RK=14, TD=62, suspect=8, unlinked=16), and the 8-row suspect table |

## Decisions the task did not specify
- Linked `TD0278` and `TD0288` (`DTCRoutingTag` size 17) and `TD0329`/`TD0388` (6 symptom flags) to their earlier slice-1 `TD` claims (`TD0003`, `TD0085`) while keeping their `suspect` flags, matching the slice-1 convention (`TD0070`, `TD0170`).

## Pre-existing changes preserved
None (clean worktree at start).

## Rollback
`git restore apps/wired/audit_tasks/labaudit/dtclab_docs_claims.csv` and remove the untracked note and result files.

## Remaining risks or uncertainties
None.
