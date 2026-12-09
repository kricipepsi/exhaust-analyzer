# Result

## Status
completed

## Summary
Built `labs/gaslab/audit_tasks/wikiaudit/source_tiers/TIERS_T-AUD-295.csv` for slice `T-AUD-295` (20 documents) and ruled source tiers (`A=0 B=17 C=3 D=0 X=0`), reasons (with `NON-PETROL: ` prefix where applicable), and verbatim evidence lines per R1–R5.

## Files changed
- `labs/gaslab/audit_tasks/wikiaudit/source_tiers/TIERS_T-AUD-295.csv` (created and populated)
- `apps/wired/audit_tasks/progress_notes/T-AUD-295.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-295.md` (created)

## Commands executed
- `Push-Location labs/gaslab/audit_tasks/wikiaudit/source_tiers; git status --porcelain; C:/4DApp/.venv/Scripts/python.exe -I tiers.py build T-AUD-295; Pop-Location`
- `Push-Location labs/gaslab/audit_tasks/wikiaudit/source_tiers; C:/4DApp/.venv/Scripts/python.exe -I tiers.py check T-AUD-295; Pop-Location` (baseline failure check, then post-edit verification)
- Python `csv` module script to populate `TIERS_T-AUD-295.csv`

## Validation evidence
- Step 1 (`tiers.py check T-AUD-295`): `OK T-AUD-295: 20 documents, A=0 B=17 C=3 D=0 X=0` (exit 0).
- Baseline failure (`FAIL L0735`..`FAIL L0814` for empty `tier`, `reason`, `evidence`) eliminated.

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | `tiers.py check T-AUD-295` printed `OK T-AUD-295: 20 documents, A=0 B=17 C=3 D=0 X=0` and exited 0. |
| 2 | MET | All 20 tiers follow R2, reasons name the sign and use `NON-PETROL: ` per R3, and verbatim evidence lines pass `tiers.py check`. |
| 3 | MET | `git status --porcelain` lists only the three files of `### Files to touch ###`. |

## Decisions the task did not specify
- `L0735` (Cummins Inc. and Oak Ridge National Laboratory manuscript without a named journal/conference/publisher) was ruled `C` under R2 ("When two tiers fit, take the lower one").
- `L0697` (`arXiv:2612.01717v1` preprint) was ruled `C` under R2 (not peer-reviewed).
- `L0527` (syngas vs. gasoline), `L0760` (diesel, CNG, and petrol), `L0670` (gasoline-hydrogen dual fuel), and `L0794` (ammonia-gasoline co-combustion) were prefixed with `NON-PETROL: ` per R3.

## Pre-existing changes preserved
- None (working tree was clean at start).

## Rollback
- Delete the three untracked files: `labs/gaslab/audit_tasks/wikiaudit/source_tiers/TIERS_T-AUD-295.csv`, `apps/wired/audit_tasks/progress_notes/T-AUD-295.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-295.md`.

## Remaining risks or uncertainties
- None.
