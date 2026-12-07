# Result

## Status
completed

## Summary
Created `apps/wired/audit_tasks/labaudit/obdlab_wiki_claims.csv` covering all 331 non-auto candidates in `obdlab_wiki_candidates.csv` (398 claims total: 270 domain claims + 128 `NON_DOMAIN`), cross-linked to GASLab (`W`), COMLab (`CW`), DTCLab (`TW`), and earlier OBDLab (`OW`) claims, with 15 `suspect` discrepancies flagged.

## Files changed
- `apps/wired/audit_tasks/labaudit/obdlab_wiki_claims.csv` (created)
- `apps/wired/audit_tasks/progress_notes/T-AUD-35.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-35.md` (created)

## Commands executed
- `C:/4DApp/.venv/Scripts/python.exe -I apps/wired/audit_tasks/labaudit/register.py check --lab obdlab --set wiki`
- `git diff --name-only -- apps/wired/audit_tasks/labaudit/obdlab_wiki_candidates.csv labs/obdlab/wiki`
- `git status --porcelain`

## Validation evidence
- Step 1:
  ```
  classes ANALYSER_SPEC=10 DIAGNOSTIC_THRESHOLD=92 INTERNAL_PARAMETER=49 LEGAL_LIMIT=2 NON_DOMAIN=128 PHYSICAL_CONSTANT=22 RULE_OF_THUMB=2 TYPICAL_RANGE=93
  suspect 15
  CLAIMS OK obdlab/wiki candidates 331 covered claims 398
  ```
- Step 2: `0` changed files in `obdlab_wiki_candidates.csv` or `labs/obdlab/wiki`; `git status --porcelain` shows only the three deliverables.

## Criteria
| Criterion | Status | Evidence |
|---|---|---|
| 1 | MET | `register.py check --lab obdlab --set wiki` printed `classes ...`, `suspect 15`, `CLAIMS OK obdlab/wiki candidates 331 covered claims 398` |
| 2 | MET | `git diff --name-only -- apps/wired/audit_tasks/labaudit/obdlab_wiki_candidates.csv labs/obdlab/wiki` returned 0 lines |
| 3 | MET | `apps/wired/audit_tasks/progress_notes/T-AUD-35.md` discloses step 1 lines, link counts, and the 15-row suspect table |

## Decisions the task did not specify
- `W1128` (`catalyst light-off temperature`) has `~400` in `claims.csv` and `closing_value = 250–300 °C` in `wiki_claims_closing.csv`; since OBDLab's `~250 – 300 °C` (`OW0183`) matches the closing value, linked `same_as = W1128` with empty `suspect`.
- `OW0156` (`|obd_lambda - gas_lambda| ≥ 0.08`) was linked to `TW0468` (`>= 0.08`, which links to `W0326`).

## Pre-existing changes preserved
None (working tree was clean at start).

## Rollback
Delete the three untracked files: `apps/wired/audit_tasks/labaudit/obdlab_wiki_claims.csv`, `apps/wired/audit_tasks/progress_notes/T-AUD-35.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-35.md`.

## Remaining risks or uncertainties
None; the 15 `suspect` discrepancies are flagged for downstream fix rows.
