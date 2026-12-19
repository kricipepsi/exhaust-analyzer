# Result

## Status
completed

## Summary
Produced the read-only GASLab KR1 boundary-grid survey at `apps/wired/audit_tasks/results/T-AUD-1047_kr1_grid_survey.md` on base `f7fca3c9` covering all five R2 sections with verbatim probe commands and outputs (no recommendations, no code changes in the clone):
1. **Box table drift:** 8/34 descriptor boxes match `gas_lab_ontology.yaml` (`STABILIZED_IDLE`) on all 5 gas dimensions; 26/34 drift; 1 ontology `STABILIZED_IDLE` fault (`EXHAUST_AIR_LEAK_UPSTREAM`) is absent from `descriptor.py`.
2. **Mismatch causes:** 430/1020 (42.2%) match (`inside` 94/680 = 13.8%, `outside` 336/340 = 98.8%). All 480 `SAMPLE_INVALID` actuals (395 mismatches) are rejected by `triangle_gate` (471 `triangle_gate` only, 9 both `triangle_gate` and `dilution_gate`, 0 `dilution_gate` only).
3. **Overlap:** 0/680 inside points are unique (1 box) and 680/680 are shared (5–12 boxes) across the 33 descriptor boxes excluding `SAMPLE_INVALID`, because 5 TBD boxes also use `dict(_ENVELOPE)`. Excluding those 5 TBD full-envelope boxes too yields 12 in 0 boxes, 50 unique, and 618 shared.
4. **Option rates:** (a) 430/1020 (42.2%); (b) 145/338 (42.9%); (c) 0/0 (0.0%) [or 43/66 (65.2%) excluding the 5 TBD full-envelope boxes]; (d) 279/338 (82.5%); (e) 79/338 (23.4%) [or 101/338 (29.9%) excluding the 5 TBD full-envelope boxes].
5. **Valid-point construction:** 15/34 boxes have valid centroids; all 19/19 centroid-failing boxes contain `VALID` points on a 5-step grid per gas (YES: 19, NO: 0).

Time:

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-19T11:46:12Z | 2026-12-19T11:52:30Z | 6.3 | ABSENT |

## Files changed
- `apps/wired/audit_tasks/results/T-AUD-1047_kr1_grid_survey.md` (CREATED)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1047.md` (CREATED)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1047.md` (CREATED)

Read-only probe scripts written outside the clone per R1 and lane rules:
- `C:/4DApp/recheck/scratch/t1047/lane/probe_1_box_drift.py`
- `C:/4DApp/recheck/scratch/t1047/lane/probe_2_mismatch_causes.py`
- `C:/4DApp/recheck/scratch/t1047/lane/probe_3_overlap.py`
- `C:/4DApp/recheck/scratch/t1047/lane/probe_4_option_rates.py`
- `C:/4DApp/recheck/scratch/t1047/lane/probe_5_valid_point_construction.py`

## Commands executed
- Baseline, preconditions, and `PYTHONPATH` worktree-import check (`gaslab` and `harness` resolved inside `C:\4DApp\.agy\T-AUD-1047`).
- `C:/4DApp/.venv/Scripts/python.exe C:/4DApp/recheck/scratch/t1047/lane/probe_1_box_drift.py`
- `C:/4DApp/.venv/Scripts/python.exe C:/4DApp/recheck/scratch/t1047/lane/probe_2_mismatch_causes.py`
- `C:/4DApp/.venv/Scripts/python.exe C:/4DApp/recheck/scratch/t1047/lane/probe_3_overlap.py`
- `C:/4DApp/.venv/Scripts/python.exe C:/4DApp/recheck/scratch/t1047/lane/probe_4_option_rates.py`
- `C:/4DApp/.venv/Scripts/python.exe C:/4DApp/recheck/scratch/t1047/lane/probe_5_valid_point_construction.py`
- `### Verification ###` steps 1–3 (`grep -c '^## '`, `grep -c '```'`, `git status --porcelain`).

## Validation evidence
- Step 1 (`^## ` count in `T-AUD-1047_kr1_grid_survey.md`): `5` (`>= 5`).
- Step 2 (```` ``` ```` count in `T-AUD-1047_kr1_grid_survey.md`): `20` (even, `>= 10`).
- Step 3 (`git status --porcelain`): only the three created paths listed under `## Files changed`.

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Verification step 1 = `5` (`>= 5`), step 2 = `20` (even, `>= 10`), step 3 = only the 3 created files. |
| 2 | MET | `apps/wired/audit_tasks/results/T-AUD-1047_kr1_grid_survey.md` contains all 5 R2 sections (`## 1.`–`## 5.`), each with its probe command and verbatim output pasted, and no recommendations. |

## Decisions the task did not specify
- In R2.3 and R2.4, in addition to excluding only `SAMPLE_INVALID` (as stated in R2.3), also reported the breakdown excluding the 5 TBD full-envelope boxes (`CAM_TIMING_RETARDED_MAP`, `CAM_TIMING_RETARDED_MAF`, `CAM_TIMING_ADVANCED`, `INCOMPLETE_COMBUSTION`, `COOLANT_LEAK_INTERNAL`) because their `dict(_ENVELOPE)` definitions cause 0/680 inside points to be unique under the 33-box count.
- In R2.4, the 199 outside points that raise `ValueError` in `GasReading` construction (out-of-envelope `min-eps` / `max+eps`) are excluded from the `sample_validity`-passing subset (`n=338`).
- In R2.5, used 5 evenly spaced points `[lo + i*(hi-lo)/4 for i in range(5)]` per gas (`int(round(...))` for `hc`/`nox`) for the 5-step grid search (`3125` points/box).

## Pre-existing changes preserved
None (`git status --porcelain` was clean at baseline).

## Rollback
Remove the three untracked files (`apps/wired/audit_tasks/results/T-AUD-1047_kr1_grid_survey.md`, `apps/wired/audit_tasks/progress_notes/T-AUD-1047.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-1047.md`) and `C:/4DApp/recheck/scratch/t1047/lane/`.

## Remaining risks or uncertainties
None. All measurements are deterministic on commit `f7fca3c9`.
