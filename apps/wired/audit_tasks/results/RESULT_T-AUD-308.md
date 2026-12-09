# Result

## Status
completed

## Summary
Populated `title`, `publisher`, and `kind` for rows 1-18 (`L0023`..`L0536`, `S054`..`S071`) of `labs/gaslab/audit_tasks/wikiaudit/local_ruling/source_map.csv` by reading each source document (or its extracted `<sha8>.txt` for PDFs) and applying rulings R1-R4.

## Files changed
- `labs/gaslab/audit_tasks/wikiaudit/local_ruling/source_map.csv` (MODIFY: rows 1-18, columns `title`, `publisher`, `kind`)
- `apps/wired/audit_tasks/progress_notes/T-AUD-308.md` (CREATE)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-308.md` (CREATE)

## Commands executed
- `C:/4DApp/.venv/Scripts/python.exe -I ruling.py mapcheck 1 18` (First action baseline -> 18 `FAIL row` lines, exit 1)
- Preconditions check (`ruling.py`, `source_map.csv`, `../sources.csv`, `../check_verdicts.py`, `LOCAL_SOURCES.csv`, `locallit/text`, `D:/4DLab/library` -> `checked`, exit 0)
- `C:/4DApp/.venv/Scripts/python.exe` CSV update script for rows 1-18 (`lineterminator='\n'`, UTF-8)
- `C:/4DApp/.venv/Scripts/python.exe -I ruling.py mapcheck 1 18` (Verification step 1 -> `OK source_map rows 1-18: ACADEMIC=3 SECONDARY=6 TRADE=9`, exit 0)
- `git status --porcelain` (Verification step 2)

## Validation evidence
- `ruling.py mapcheck 1 18` exited 0 and printed:
  `OK source_map rows 1-18: ACADEMIC=3 SECONDARY=6 TRADE=9`
- Previous decisive failure (18 `FAIL row` lines from empty `title`/`publisher`/`kind`) is resolved.

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | `ruling.py mapcheck 1 18` printed `OK source_map rows 1-18: ACADEMIC=3 SECONDARY=6 TRADE=9` and exited 0. |
| 2 | MET | Each `title`, `publisher`, and `kind` in rows 1-18 follows R2-R4 and was taken from the document's first page/header (or `<sha8>.txt` for PDFs). |
| 3 | MET | `git status --porcelain` lists only the three paths in `### Files to touch ###`. |

## Decisions the task did not specify
- `L0053` (`What the Home Mechanic Needs to Know about O2 Sensors.md`, AutoTap Technical Library): classified as `SECONDARY` rather than `TRADE` per R4's later-in-list tie-breaker for a consumer-facing web article.
- `L0158` (`understanding5gas_frpm-smog-tech-institute.txt`): document text states no publisher/author/date, so `publisher` is `not stated in the document` (R3) and `kind` is `SECONDARY` (R4).

## Pre-existing changes preserved
None (working tree started clean).

## Rollback
`git restore labs/gaslab/audit_tasks/wikiaudit/local_ruling/source_map.csv` and remove the created note/result files.

## Remaining risks or uncertainties
None.
