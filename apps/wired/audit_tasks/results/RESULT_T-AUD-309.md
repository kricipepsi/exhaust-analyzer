# Result

## Status
completed

## Summary
Filled `title`, `publisher`, and `kind` for rows 19-36 (`L0548`-`L0808`, `S072`-`S089`) of `labs/gaslab/audit_tasks/wikiaudit/local_ruling/source_map.csv` from each document's first page / text extract per R1-R4. All 18 documents are `ACADEMIC`.

## Files changed
- `labs/gaslab/audit_tasks/wikiaudit/local_ruling/source_map.csv` (MODIFIED: rows 19-36, columns `title`, `publisher`, `kind`)
- `apps/wired/audit_tasks/progress_notes/T-AUD-309.md` (CREATED)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-309.md` (CREATED)

## Commands executed
- Baseline check: `git branch --show-current`, `git status --porcelain`, `C:/4DApp/.venv/Scripts/python.exe -I ruling.py mapcheck 19 36` -> `agy/T-AUD-309`, clean status, 18 `FAIL row` lines (P0).
- Preconditions check: verified `ruling.py`, `source_map.csv`, `../sources.csv`, `../check_verdicts.py`, `C:/4DApp/external_research/local_lit/LOCAL_SOURCES.csv`, `C:/4DApp/recheck/scratch/locallit/text`, `D:/4DLab/library` -> `checked`.
- SHA8 lookup on `LOCAL_SOURCES.csv` for the 8 PDF rows (`L0548`, `L0564`, `L0565`, `L0579`, `L0582`, `L0646`, `L0665`, `L0668`).
- CSV update script using Python `csv.DictReader` / `csv.DictWriter` (`lineterminator='\n'`, UTF-8) -> `Updated 18 rows`.
- Verification step 1: `C:/4DApp/.venv/Scripts/python.exe -I ruling.py mapcheck 19 36` -> `OK source_map rows 19-36: ACADEMIC=18` (exit 0).
- Verification step 2: `git status --porcelain`.

## Validation evidence
- `ruling.py mapcheck 19 36`: exited 0, output `OK source_map rows 19-36: ACADEMIC=18` (P1).
- Previous decisive failure (18 `FAIL row` lines, P0) is absent.
- `git status --porcelain`: lists only the three files in `### Files to touch ###`.

## Criteria
| Criterion | Status | Evidence |
|---|---|---|
| 1. Step 1 prints P1 and exits 0 | MET | `ruling.py mapcheck 19 36` printed `OK source_map rows 19-36: ACADEMIC=18` and exited 0 |
| 2. Each title, publisher and kind follows R2-R4 and matches the document's first page | MET | Read first 60+ lines of all 18 documents (`recheck/scratch/locallit/text/<sha8>.txt` for PDFs, `.md` files directly) and populated `title`, `publisher`, `kind` per R2-R4 |
| 3. Step 2 lists only the paths of `### Files to touch ###` | MET | `git status --porcelain` lists only `source_map.csv`, `T-AUD-309.md`, and `RESULT_T-AUD-309.md` |

## Decisions the task did not specify
- `L0646` (`IG9XF99V.pdf`): no publication year is stated in the document text, so the year was omitted per R2 ("Leave out what the document does not state").
- `L0688` (`1522dd07c582e978.md`, NASA TM X-73500): classified as `ACADEMIC` (technical research report/memorandum); NASA is a research agency rather than an emissions/vehicle regulator, and even if `PRIMARY_REGULATOR` were considered, R4 selects the later kind in the list (`ACADEMIC`).

## Pre-existing changes preserved
- None (`git status --porcelain` was empty at baseline).

## Rollback
`git restore labs/gaslab/audit_tasks/wikiaudit/local_ruling/source_map.csv` and remove `apps/wired/audit_tasks/progress_notes/T-AUD-309.md` and `apps/wired/audit_tasks/results/RESULT_T-AUD-309.md`.

## Remaining risks or uncertainties
- None.
