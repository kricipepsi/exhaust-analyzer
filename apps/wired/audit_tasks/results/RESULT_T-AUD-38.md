# Result

## Status
completed

## Summary
Created `apps/wired/audit_tasks/labaudit/dnalab_wiki_claims.csv` covering all 211 non-auto candidates from `dnalab_wiki_candidates.csv` across the 10 DNALab wiki files (`NW0001`–`NW0251`, 251 claims total: 140 domain, 111 `NON_DOMAIN`). Linked 12 claims to GASLab (`W0001`), 1 claim to DTCLab (`TW0008`), 73 claims to earlier `NW` claims, and flagged 2 internal `suspect` rows (`NW0219`, `NW0241` vs `NW0083` on catalyst removal tampering rate: `5–11` vs `3–11`).

## Files changed
- `apps/wired/audit_tasks/labaudit/dnalab_wiki_claims.csv` (created)
- `apps/wired/audit_tasks/progress_notes/T-AUD-38.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-38.md` (created)

## Commands executed
- `C:/4DApp/.venv/Scripts/python.exe -I apps/wired/audit_tasks/labaudit/register.py check --lab dnalab --set wiki`
- `git diff --name-only -- apps/wired/audit_tasks/labaudit/dnalab_wiki_candidates.csv labs/dnalab/wiki`
- `git status --porcelain`

## Validation evidence
- Step 1 output:
  - `classes INTERNAL_PARAMETER=39 LEGAL_LIMIT=17 NON_DOMAIN=111 TYPICAL_RANGE=84`
  - `suspect 2`
  - `CLAIMS OK dnalab/wiki candidates 211 covered claims 251`
- Step 2 output: `0` changed files in `dnalab_wiki_candidates.csv` or `labs/dnalab/wiki`; `git status --porcelain` lists only the three new files.

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | `register.py check --lab dnalab --set wiki` printed `classes INTERNAL_PARAMETER=39 LEGAL_LIMIT=17 NON_DOMAIN=111 TYPICAL_RANGE=84`, `suspect 2`, `CLAIMS OK dnalab/wiki candidates 211 covered claims 251` |
| 2 | MET | `git diff --name-only -- apps/wired/audit_tasks/labaudit/dnalab_wiki_candidates.csv labs/dnalab/wiki` count is `0`; `git status --porcelain` lists only the three deliverables |
| 3 | MET | `apps/wired/audit_tasks/progress_notes/T-AUD-38.md` discloses Step 1 lines, link counts (W: 12, CW: 0, TW: 1, OW: 0, NW: 73, suspect: 2, unlinked: 52), and the 2-row suspect table |

## Decisions the task did not specify
- Flagged the internal DNALab wiki discrepancy on EPA catalyst removal tampering rate (`NW0219` at `wiki/94_reference_data_and_aftermarket.md:74` and `NW0241` at `:114` stating `5–11` vs `NW0083` at `wiki/90_research_index.md:78` stating `3–11`) as `suspect = differs from NW0083 (3–11)`.

## Pre-existing changes preserved
None (`git status --porcelain` was clean at start).

## Rollback
Remove the three untracked files (`apps/wired/audit_tasks/labaudit/dnalab_wiki_claims.csv`, `apps/wired/audit_tasks/progress_notes/T-AUD-38.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-38.md`).

## Remaining risks or uncertainties
None.
