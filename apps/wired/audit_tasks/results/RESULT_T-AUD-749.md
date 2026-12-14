# Result

## Status
completed

All in-scope literals are cited. Step 1 cannot print "no labs/comlab key" in this row: the 25 literals left are on
ingestion.py lines 151-253, which belong to T-AUD-710 (soft finding 1 in `progress_notes/T-AUD-749.blocker.json`).

## Summary
Added `# wiki:` citations for the 18 uncited COMLab literals in scope: 16 on ingestion.py lines 342-408 (9 lines),
response.py:127 and fault_atlas_router.py:42. Lines 342, 350, 353, 356, 359 and 368 cite `02_lab_input_contract.md §2`.
§2 states −200…+198.4, the SAE J1979 per-trim-PID top of +99.2 % and `normalized_obd_lambda` 0.7–1.3. Lines 382, 398,
408 and response.py:127 cite a new `## 7. Design parameters (no primary source)` in 02_lab_input_contract.md. It has
four R2 rows. `_MARGIN_EPSILON` cites `09_calibration_confidence.md §CONCEPT_ABSTAIN`, which states 1e-9.

## Files changed
- `labs/comlab/comlab/schemas/ingestion.py`: comments on 342, 350, 353, 356, 359, 368, 382, 398, 408
- `labs/comlab/comlab/schemas/response.py`: comment on 127
- `labs/comlab/comlab/core/fault_atlas_router.py`: comment on 42
- `labs/comlab/wiki/02_lab_input_contract.md`: new §7 (11 lines)
- `apps/wired/audit_tasks/progress_notes/T-AUD-749.md`, `T-AUD-749.blocker.json` (soft-only, validator `OK`), this file

## Commands executed
- First action, preconditions, Verification 1-4 (exact commands from the task), the D1 script into `C:/4DApp/recheck/`
  for the per-line population, `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, pyright 1.1.410,
  `validate_blocker_record.py`.

## Validation evidence
- Step 1 base: `{'...fault_atlas_router.py': 1, '...ingestion.py': 41, '...response.py': 1}`; after:
  `rest by file: {'labs/comlab/comlab/schemas/ingestion.py': 25}`. All 25 are on lines 151-253. The previous decisive
  failure (in-scope lines in `uncited_literals`) is gone.
- Step 2: only `comment-check-done`, both against the real parent (`git diff 2aa77272 3ec8bbde`) and as written.
- Step 3: `1100 passed, 5 skipped in 9.45s`, no failed or error. case_library.html restored.
- Step 4: see § Pre-existing changes preserved.
- ruff: `All checks passed!` ×2; pyright `0 errors, 0 warnings, 0 informations`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET (step 2); PARTIAL by its letter (step 1) | Step 1 keeps `ingestion.py: 25`. All 25 are T-AUD-710 lines 151-253. No in-scope line is left (soft finding 1). |
| 2 | MET | step 3: `1100 passed, 5 skipped` |
| 3 | MET with one note | `git diff 2aa77272 3ec8bbde --stat` lists the 4 in-scope files plus `apps/wired/audit_tasks/results/RESULT_T-AUD-759.md`. A parallel session folded that file into my commit by amend (reflog `3ec8bbde HEAD@{0}: commit (amend)` over my `b820b11b`). I did not write it. |

## Decisions the task did not specify
- `_MARGIN_EPSILON` cites 09 §CONCEPT_ABSTAIN (states 1e-9), not a design row as Context suggested. R2 applies only when no section states the value (soft finding 3).
- The trim lines 350-359 (including bank-2 shrtft2/longft2) cite §2. §2 states the per-trim-PID SAE J1979 top of +99.2 %; its −100 lower bound is not literal in §2. The alternative was a "no primary source" row, which would contradict §2's SAE J1979 source.
- module_voltage_loaded_v 18 V goes to §7: §2a states no 18 V bound, and its `2a` id does not resolve in the D1 `HEAD_RE`.
- The new section is numbered `7.` so that `§7` resolves. It has no `{#CONCEPT_…}` anchor, matching the GASLab §4.15 precedent.
- The goal counts 18 literals on 342-408. The tree has 16 (soft finding 2).

## Pre-existing changes preserved
Parallel rows T-AUD-714 and T-AUD-759 committed on this branch during the run (`4ecc8c68`, `158a2548`, `93cafcee`,
`2aa77272`). I left them alone. I did not undo the amend of my commit 1.

## Rollback
`git revert` of this row's two commits on `audit-T-AUD-fixes-20261211`. Commit 1 also holds the T-AUD-759 RESULT
edit, so a revert of it must keep that file.

## Remaining risks or uncertainties
- F-D1-18 COMLab is closed only after T-AUD-710 (lines 151-253).
- The §2 citation for the −100 trim lower bound depends on the reviewer accepting that the per-PID statement covers it.
- Wish (out of scope): the existing `§2a` citation on ingestion.py:347 names a section that states no 18 V bound.

## Branch and log
audit-T-AUD-fixes-20261211
73d1ab24 docs(T-AUD-759): RESULT branch, log and interleaving record
b820b11b docs(T-AUD-749): cite the COMLab wiki on ingestion.py 342-408, response.py:127 and _MARGIN_EPSILON (F-D1-18 slice B)
(commit 2, the note and this RESULT, follows this line; see `git log --oneline 2aa77272..HEAD`.)
