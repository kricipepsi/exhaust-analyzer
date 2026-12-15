# Result

## Status
completed

(One soft finding is recorded in `progress_notes/T-AUD-745.blocker.json`. 5 of the 29 rows are DTCLab and VinLab citations, outside the write scope, so step 1 prints 5 rows, not 0.)

## Summary
Probe F-D1-11 listed 29 citations to `.md` files that do not exist. 24 of them are in COMLab, and all 24 are fixed:
- 17 now cite a file and section that state the value: `COMLab_HLD.md §4.1` (Lambda Truth filter 0.90–1.10, and the OBD λ / measured-λ fallback), `COMLab_LLD.md §6.6` (SECONDARY_FUEL_TRIM masking qualifier), `03_vehicle_dna_pruning.md §Polymorphic O₂ normalisation` (era tolerance), `vinlab/docs/VIN_VOCABULARY.md §DownstreamTrimRole` and `gaslab/docs/DLD_GASLab.md §GasLabPayload`.
- 7 now read `# no wiki source (cited <old> does not exist; T-AUD-745)`, with their rationale kept. No file in the search set states these values: the de-cat incoherence, the precision of 6 digits, the ERR-SF-002 suppression, and the [0.95, 1.05] stoich window.
- The 5 DTCLab/VinLab rows are unchanged.

The progress note has the per-row decision table (29 rows).

## Files changed
- Commit 1 `a79d0dae` (comments only): `labs/comlab/comlab/analytics/power_loss_analytics.py`, `labs/comlab/comlab/core/lab_pipeline_aggregator.py`, `labs/comlab/comlab/core/perception_contradiction.py`, `labs/comlab/comlab/schemas/vocabulary.py`, `labs/comlab/registry/integration_shim.py`
- Commit 2: `apps/wired/audit_tasks/progress_notes/T-AUD-745.md`, `apps/wired/audit_tasks/progress_notes/T-AUD-745.blocker.json`, `apps/wired/audit_tasks/results/RESULT_T-AUD-745.md`

## Commands executed
- First action and preconditions (in the task). Probe F-D1-11 run before and after the edits.
- The row list came from `C:/4DApp/recheck/t745_list.py` and the new-citation classes from `C:/4DApp/recheck/t745_cls.py`. Both scripts `runpy` the unchanged probe.
- Edits made with `C:/4DApp/recheck/t745_apply.py`. It asserts that each old citation is on its exact line.
- `cd labs/comlab && pytest -p no:cacheprovider -q registry tests`, then the `case_library.html` restore.
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath …`, and the `from wired import diagnose` import sanity check.
- The blocker validator `validate_blocker_record.py` printed `OK`.

## Validation evidence
- Step 1 before: `29 UNRESOLVED_FILE rows over 7 files` / `REPRODUCES: 29 rows`.
- Step 1 after: `5 UNRESOLVED_FILE rows over 2 files: {'DTC_WIKI.md': 2, 'O2_MODEL_STRATEGY.md': 3}` / `REPRODUCES: 5 rows`. These are `labs/dtclab/dtclab/core/freeze_frame_extractor.py:98,105` and `labs/vinlab/vinlab/models.py:121,169,171`. No `labs/comlab` row remains. The 17 new citations are all `FILE_OK`.
- Step 2: `1100 passed, 5 skipped`, with no failed and no error. The task's base figure of 1093 is stale: no comlab `.py` file changed between BASE and HEAD except these comment edits.
- Step 3: after commit 2, only ` M apps/wired/audit_tasks/PROGRESS.md` should remain. That edit is not mine.
- Ruff and ruff S: `All checks passed!`. Pyright: 8 errors, all `reportOptionalMemberAccess` on code lines this diff does not touch, so they are pre-existing.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1 prints the after-state above. It is not `NOT REPRODUCED`: the 5 remaining rows are outside the write scope (blocker JSON, soft). |
| 2 | MET | The note's `## Decisions (R1 table)` has 29 rows. |
| 3 | MET | `1100 passed, 5 skipped`, with no failed and no error. |
| 4 | NOT MET (literal) | `git diff a69107c6 --stat` also lists 11 paths from parallel commits `7ea9a514`..`fdf2b676` (T-AUD-727/728/753) that landed on the branch during this session. This row's commits touch only in-scope paths (`git show --stat a79d0dae` and commit 2). |

## Decisions the task did not specify
- I left the 5 out-of-scope rows unchanged and listed them in the table (A1).
- I cited `labs/*/docs` files (HLD, LLD, DLD, VIN_VOCABULARY) where no wiki states the value. R1 allows this.
- I did not cite `planning/OilburnCases.md`. It is outside `labs/`, so the probe cannot resolve it, and it has no `§PCV/turbo` heading. `DLD_GASLab.md §GasLabPayload` states the four shim fields (A2).
- For the row-15 citation, the cited band (0.05–0.08) is in GASLab §4.11, but the code compares against the era tolerance (COMLab wiki 03). I cite both, so the comment became 2 lines.
- No new tests (A4). The change is comments only, and the probe is the acceptance test.
- Citations to missing files outside the probe population (for example `ERR-RM-003… .md` with no `§`, at `perception_contradiction.py:52-54,267,269,288`) are left alone (A5).

## Pre-existing changes preserved
- ` M apps/wired/audit_tasks/PROGRESS.md` appeared during the session. It is not mine. I did not stage or touch it.
- Parallel commits on the branch were left untouched.

## Rollback
`git -C C:/4DApp/repo revert <commit 2> a79d0dae` on the task branch.

## Remaining risks or uncertainties
- The 5 DTCLab/VinLab rows still cite missing files and need a row with that write scope.
- HLD, LLD and DLD are design docs, not wikis. Some of them describe the code as built, so a citation to one of them is weaker evidence than a wiki rule.
- The `(ppm)`/`(%)` units in the shim comments are kept as rationale. `DLD_GASLab.md` does not state units.

## Branch and log
```
$ git -C C:/4DApp/repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C C:/4DApp/repo log --oneline a69107c6..HEAD   (before commit 2)
a79d0dae fix(T-AUD-745): repoint 24 COMLab citations to missing wiki files, or mark no wiki source (F-D1-11)
fdf2b676 docs(T-AUD-753): progress note, blocker record and result
5306eb1f docs(T-AUD-728): lab ledger status fixes (...)
ec444cac docs(T-AUD-753): START_HERE bootstrap files use repo-relative paths, no machine paths (F-D3-12)
72a076d8 docs(T-AUD-727): progress note and result
7ea9a514 fix(T-AUD-727): launchers find WS from own dir; identity files use repo-relative paths (F-D3-12)
```
Commit 2 (note, blocker record, this RESULT) follows on the same branch. Only `a79d0dae` and commit 2 are this row's.
