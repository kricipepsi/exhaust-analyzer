# Result

## Status
completed

## Summary
`FaultAtlasRouter.route()` now calls Stage D `PowerLossAnalytics.compute(...)` (`self._analytics`) for every request
that has a gas sample. It copies the computed `kinetic_power_loss_pct` into `performance_analytics` in place of the
shim's fixed `0.0`, before the catalyst-damage override. Probe D11 changes from `REPRO` to
`NOREPRO D11 observed=19.4 expected=19.4`. Per plan correction 01: severity stays the shim's (C2), the catalyst
index stays the shim's `None` (C1), and absent gas (R2/R3(b)) moved to T-AUD-922. The will_not_start path still
reports 0.0 until then.

## Files changed
- `labs/comlab/comlab/core/fault_atlas_router.py` (+27: Stage D call in `route()`)
- `labs/comlab/tests/unit/test_t_aud_671_d11_stage_d.py` (NEW, 2 tests)
- `apps/wired/audit_tasks/progress_notes/T-AUD-824.md`, `apps/wired/audit_tasks/progress_notes/T-AUD-824.blocker.json`
  (plan-phase hand-back record, authorised by the header), this RESULT

## Commands executed
- First action, Preconditions, Verification 1-4 on BASE `287747ed` (redispatch) and on `59c15bbe` (plan phase).
- `pytest -p no:cacheprovider -q tests/unit/test_t_aud_671_d11_stage_d.py` (from `labs/comlab`): red on BASE, on the
  mutant and on the plan's wrong `vehicle_dna.emissions` path; green after the fix.
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath ...` on both files;
  deployed-layout `from wired import diagnose`; `audit/tools/isolation.py`.
- Verification 1-4 after commit 1.

## Validation evidence
- Step 1: `NOREPRO D11 observed=19.4 expected=19.4` (base `REPRO D11 kinetic_power_loss_pct=0.0 vs PowerLossAnalytics.estimate_kinetic_loss=19.4`).
- Step 2: `1185 passed, 5 skipped` = base 1179 + 4 (T-AUD-826's test, committed during this run) + 2 NEW; with the 2 NEW
  deselected: `1183 passed, 5 skipped, 2 deselected`. No failed, no error.
- Step 3: `284 passed` (base 284).
- Step 4: no line for this row after commit 2.
- Red lines on BASE: both NEW tests `AssertionError: assert 0.0 == 19.4`. Mutant (call and copy skipped):
  `2 failed`, both `assert 0.0 == 19.4`.
- Gates: ruff clean; pyright router 0 errors; isolation `violations: 0`; `import ok`.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | Verification steps 1-4 above (step 2/3 counts against the measured base; the task's 1150/282 are stale, soft STATE-MISMATCH in the blocker record) |
| 2 | MET | both NEW tests fail on BASE with `assert 0.0 == 19.4` (R3(a)); R3(b) removed by correction 01 |
| 3 | MET | `git show --stat 0cb2b321` lists only `fault_atlas_router.py` and the NEW test; commit 2 lists only the note, blocker record and RESULT. `git diff 287747ed --stat` also lists parallel-row commits (T-AUD-808, T-AUD-826, ledger) that landed on the shared branch during this run |

## Decisions the task did not specify
- `downstream_o2_present` path: the approved plan named `vehicle_dna.emissions`; that attribute does not exist
  (pyright error). I used `vehicle_dna.vin_dna.emissions.downstream_o2_present`, the only emissions block on the
  request. Not output by this row (C1), but a wrong path would raise on every vehicle_dna-shaped request.
- Added a second test (`test_vehicle_dna_request_reaches_stage_d`), because no suite sends `vehicle_dna` (wired does
  not). It kills the wrong path (`AttributeError`) and the mutant.
- Comlab tests run through `LabPipelineAggregator.process()` with comlab fixtures only, not the probe's trace or
  `apps/wired`, to add no R0-2 isolation line.
- The `.blocker.json` from the plan stop stays in place as the hand-back record; it is committed with the note.

## Pre-existing changes preserved
Parallel rows' files were left alone: `labs/gaslab/gaslab/resolution.py`, `labs/gaslab/tests/unit/test_t_aud_673_d6_persistent_lean.py`,
`progress_notes/T-AUD-808.md` (all committed by T-AUD-808 during this run), and the T-AUD-819/809/815 files of the plan phase.

## Rollback
`git revert 0cb2b321` on `audit-T-AUD-fixes-20261211` (code and test); the docs commit is independent.

## Remaining risks or uncertainties
- will_not_start (no gas) still reports `kinetic_power_loss_pct = 0.0` as if measured → T-AUD-922.
- `severity_level` stays verdict-based (C2): a measured 19.4 % loss shows `WARNING_DEGRADED_PERFORMANCE`, a 25 % loss
  on a fault verdict does not become CRITICAL.
- `cylinder_count` can carry wired's `or 4` when the VIN does not decode; the loss then uses 4 cylinders.
- pyright reports 3 `unknown import symbol` errors on the `tests.fixtures` import in the NEW test; the existing
  `tests/e2e/test_pipeline_round_trip.py:19` gives the same 3.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 287747ed..HEAD   (this row's commits: 0cb2b321 and the docs commit; others are parallel rows)
809568e2 docs(T-AUD-824): progress note, plan-stop blocker record and result
47f090a8 docs(T-AUD-808): paste branch log into RESULT
f401d56d docs(T-AUD-808): progress note, soft blocker record and result
9f949f36 ledger: T-AUD-826 accepted (score 5, tier 1 Cowork review; NOREPRO, registry 743, wired 284)
0cb2b321 fix(T-AUD-824): route() runs Stage D PowerLossAnalytics.compute for kinetic_power_loss_pct (T-AUD-671 D11)
d03428b5 docs(T-AUD-826): paste branch log into RESULT
b5283dae docs(T-AUD-826): progress note and RESULT
c6e9c0be fix(T-AUD-826): _maf_per_litre abstains below 650 rpm (SI floor)
b7784b2b test(T-AUD-808): persistent-lean step of test_lean_mixture_vacuum_leak_normalises expects LEAN_MIXTURE (soft SCOPE finding; revert this commit to drop)
4e0ac1b6 fix(T-AUD-808): Rule 8.9 keeps a persistent LEAN_MIXTURE; only a confirmed CAM_TIMING_RETARDED_MAF removes it via _resolve_lean_timing_cosurvival (T-AUD-673 D6, D16)
9c631113 ledger: register T-AUD-923 (successor of 816, B76)
```
