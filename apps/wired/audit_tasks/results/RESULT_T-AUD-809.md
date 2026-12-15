# Result

## Status
completed

## Summary
In `labs/gaslab/gaslab/resolution.py` Rule 7.6 (in-window branch), after the survivor loop, a reading that is dead at
both speeds (`has_dead_both`) now gets `CATALYST_OVERWHELMED` when neither `CATALYST_NOT_LIGHTING_OFF` nor
`CATALYST_OVERWHELMED` survived (R1). The dead bands are unchanged; no new number. A NEW test file covers R2(a) and
R2(b). The D7 probe changes from `REPRO D7` to `NOREPRO D7`.

## Files changed
- `labs/gaslab/gaslab/resolution.py` (MODIFY, Rule 7.6 block only, +5 lines) — commit `809b2260`
- `labs/gaslab/tests/unit/test_t_aud_673_d7_dead_cat_dual_idle.py` (CREATE) — commit `809b2260`
- `apps/wired/audit_tasks/progress_notes/T-AUD-809.md` (CREATE) — commit 2
- `apps/wired/audit_tasks/progress_notes/T-AUD-809.blocker.json` (CREATE, authorised by the dispatch header; 3 soft
  findings) — commit 2
- `apps/wired/audit_tasks/results/RESULT_T-AUD-809.md` (CREATE) — commit 2

## Commands executed
- First action, Preconditions and the four Verification steps, on BASE `f0e691c2` and after commit `809b2260`
  (exact commands as in the task, from `C:/4DApp/repo`).
- Red gate: `cd labs/gaslab && PYTHONDONTWRITEBYTECODE=1 $PY -m pytest -p no:cacheprovider -q tests/unit/test_t_aud_673_d7_dead_cat_dual_idle.py`
- Dry run and mutants (in memory, no tree edit): `C:/4DApp/recheck/T-AUD-809/dry_run.py`, `C:/4DApp/recheck/T-AUD-809/mutants.py`
- `$PY -m py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on both `.py` files
- Import sanity: `$PY -c "import sys; sys.path[:0]=['.','apps/ui']; from wired import diagnose"`
- `$PY audit/tools/isolation.py`

## Validation evidence
| step | base | after |
|---|---|---|
| 1 probe D7 | `REPRO D7 dead_cat_chem=UNCLASSIFIED cat_not_lit_co2_min=13.5 diagnose=CF-001(0.901) vs CATALYST_OVERWHELMED (CF-001 1.000)` | `NOREPRO D7` |
| 2 gaslab | `351 passed, 1 skipped, 4 deselected` | `353 passed, 1 skipped, 4 deselected` (no failed, no error) |
| 3 apps/wired | `284 passed` | `284 passed` |
| 4 status | parallel-row files only | no line for this row's files after commit 2; parallel-row lines listed below |

Red gate on BASE: R2(a) `AssertionError: ... - CATALYST_OVERWHELMED + UNCLASSIFIED`; `1 failed, 1 passed`.
Mutants: M1 (drop R1 append) fails R2(a); M2 (append on `idle_is_dead` alone) fails R2(b).
Gates: ruff clean; ruff S: 2 × S101 (pytest `assert`) in the test file only, the same pattern as the sibling D8 test
(7 × S101); pyright `0 errors`; import `ok`; isolation `violations: 0`.
The previous decisive failure is gone: `dead_cat_chem=UNCLASSIFIED` no longer prints; the probe prints `NOREPRO D7`.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | Steps 1-4 print the after-states above (step 2 base is 351, not 345; step 3 base is 284, not 282: soft findings 1-2) |
| 2 | MET (R2(a)); R2(b) is a guard | R2(a) fails on BASE with `UNCLASSIFIED`; R2(b) passes on BASE by construction, killed by mutant M2 (soft finding 3) |
| 3 | MET for this row | `git diff f0e691c2 --stat -- labs/gaslab apps/wired/audit_tasks` lists only the Files to touch (+ authorised blocker JSON). The unscoped diff also lists `303969a4` (T-AUD-815, parallel row, comlab) committed after BASE |

## Decisions the task did not specify
- Base counts: used the measured 351 / 284 instead of 345 / 282 (tests added by earlier rows; blocker findings 1-2).
- R2 tests call `classify()` as the probe does, not `apply_differentiators()` directly, so they check the end-to-end
  chemical signature that the probe and R2(a) name.
- R2(b) reading: dead at idle (probe reading), working at 2500 RPM (HC 20, CO 0.1, CO2 15.2, O2 0.2), λ in window.
- Criterion 3 checked against the row's own paths, because a parallel row committed on the branch after BASE.
- Commit 2 uses a pathspec commit (`git commit -- <paths>`), because `apps/wired/audit_tasks/PROGRESS.md` was staged
  in the index by another party during this row. It is left staged and untouched.

## Pre-existing changes preserved
Left alone: `M  apps/wired/audit_tasks/PROGRESS.md` (staged, not by this row);
`?? apps/wired/audit_tasks/progress_notes/T-AUD-815.blocker.json`, `?? apps/wired/audit_tasks/progress_notes/T-AUD-815.md`.

## Rollback
`git -C C:/4DApp/repo revert <commit-2> 809b2260` on `audit-T-AUD-fixes-20261211` (never on `main`).

## Remaining risks or uncertainties
- The pre-existing loop can still append `CATALYST_OVERWHELMED` twice when both catalyst states enter with
  `has_dead_both` true (NOT_LIGHTING_OFF routes, then OVERWHELMED appends `c`). Out of scope; not changed.
- Ledger row stays `pending` until Cowork flips it.

## Branch and log
```
$ git -C C:/4DApp/repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C C:/4DApp/repo log --oneline f0e691c2..HEAD
34e6dba4 docs(T-AUD-815): result branch log and finish time
df35c7df docs(T-AUD-815): progress note, soft blocker record and result
59c15bbe ledger: T-AUD-823 accepted (score 5; Codex criterion-2 point = guard test, ruled B71)
809b2260 fix(T-AUD-809): Rule 7.6 routes a catalyst dead at both speeds to CATALYST_OVERWHELMED when no catalyst box matched (T-AUD-673 D7)
303969a4 fix(T-AUD-815): only_codes DTC strategy gates NF-001 and NF-002 on unlisted confirmed DTCs (T-AUD-776 D1/D2)
f6c1a23a audit: T-AUD-819 correction 01 (B72)
0f366dc7 docs(T-AUD-823): progress note, soft blocker record and result
```
This row's commit is `809b2260`; the other lines are commits of parallel rows (T-AUD-815, T-AUD-819, T-AUD-823) and Cowork's ledger on the same branch. Commit 2 (`docs(T-AUD-809)`: note, blocker record, RESULT) is made after this RESULT is written; it is the next line of the log.
