# Result

## Status
completed

## Summary
Rechecked the 22 F-C1 findings (COMLab decision spine) against today's tree, branch `audit-T-AUD-fixes-20261211`.
`audit/recheck_20261213/check_slice.py C1` prints `OK slice C1: 22 findings; FIXED 16, OBSOLETE 1, PARTLY 5`.

The October scratch probes (`audit/scratch/C1/`, unchanged since `8bbbdb98`) were re-run in full: 5 failed, 37 passed,
2 skipped. In October the result was 43 failed, 1 passed. Six new probes measure the residuals that the old probes do
not cover.

Verdict counts: **FIXED 16, PARTLY 5, OBSOLETE 1, STILL_PRESENT 0**.
- PARTLY: F-C1-2 (HIGH), F-C1-6 (HIGH), F-C1-8 (HIGH), F-C1-11 (MEDIUM), F-C1-13 (MEDIUM).
- OBSOLETE: F-C1-16, the v1 path (`USE_V2_REGISTRY=0`). **Replaced by: nothing.** The v1 path was retired by
  7753c074 (T-AUD-148). The only path left (v2) accepts `dtc_lab_output=None` (`fault_atlas_router.py:288`). Probe:
  `no DTC output -> OPTIMAL_HEALTH no_fault no_rule`.

## Still present (HIGH)
No HIGH finding is `STILL_PRESENT`. Three HIGH findings are `PARTLY`. Their live parts:
- **F-C1-2**: `probes_C1/F-C1-2.py` gives `states: 35 unrouted: 3 [FLAT_CAMSHAFT, INCOMPLETE_OXIDATION, UNCLASSIFIED]`.
  FLAT_CAMSHAFT goes to `OPTIMAL_HEALTH no_fault` (abstain no_rule), and INCOMPLETE_OXIDATION goes to `EF-003 0.75`
  (abstain floor). Neither state falls into the LC-002/MF-005 sink any more. `vocabulary.py:285` still names a v1
  consumer that no longer exists. UNCLASSIFIED is by design (T-AUD-370).
- **F-C1-6**: `probes_C1/F-C1-6.py` gives `CT-001 'vvt_equipped: false OR vvt_equipped: unknown' pruned:
  {LEGACY: False, MODERN: False}` and `shim reads vvt_equipped: False`. Only the GDI precondition (RM-004) is enforced.
- **F-C1-8**: `probes_C1/F-C1-8.py` gives `OL_FAULT -> OPTIMAL_HEALTH no_fault 0.0`, so the open-loop trim part is
  fixed. It also gives `production aggregator router flags: {enable_delta_v2: False, enable_ctxmod: False}`:
  the Phase-5 `enable_ctxmod` modifier has 0 non-test setters.

## Files changed
- `repo/audit/recheck_20261213/findings_C1.csv` (new, 22 rows plus header P1)
- `repo/audit/recheck_20261213/probes_C1/F-C1-2.py`, `F-C1-6.py`, `F-C1-8.py`, `F-C1-11.py`, `F-C1-13.py`,
  `F-C1-16.py` (new)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-661.md` (new)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-661.md` (this file)

## Commands executed
- First action / Preconditions (task text), from `C:/4DApp/repo`.
- `PYTHONDONTWRITEBYTECODE=1 $PY -m pytest audit/scratch/C1 -q -p no:cacheprovider -rA --tb=line` gives
  `5 failed, 37 passed, 2 skipped`.
- The same with `-s --tb=short -k "fuel_pressure or every_chemical or single_point or invalid_sample or v1_path"`
  gives the failure details.
- `(cd labs/comlab && $PY -m pytest tests/unit/test_lab_pipeline_aggregator.py -q -rs -p no:cacheprovider)` gives
  `3 passed`.
- The report's F-C1-8 population grep for the 11 `enable_*` flags, re-run: 10 have 0 hits, `enable_ctxmod` has
  0 non-test setters, and `enable_fuelsys_gate` appears only in a comment.
- `git log --oneline --grep="F-C1"`, `--grep="T-COMA-6)"`, `--grep="T-AUD-4a"`, `--grep="T-AUD-148"`,
  `--grep="T-AUD-1a"`, and `git log --oneline -- audit/scratch/C1`.
- `$PY -I -B audit/recheck_20261213/probes_C1/F-C1-{2,6,8,11,13,16}.py`.
- `py -m ruff check` and `py -m ruff check --select S` on `probes_C1/`: `All checks passed!`
- Verification steps 1 and 2.

## Validation evidence
- Step 1: `OK slice C1: 22 findings; FIXED 16, OBSOLETE 1, PARTLY 5` (exit 0). The previous decisive failure,
  `ERROR findings_C1.csv missing`, is gone.
- The csv ids equal `F-C1-1..F-C1-22` in FINDINGS.md order (`True`). The csv has 0 CR bytes.
- Step 2 (`git status --porcelain`):
  - This row: `?? apps/wired/audit_tasks/progress_notes/T-AUD-661.md`, `?? audit/recheck_20261213/findings_C1.csv`,
    `?? audit/recheck_20261213/probes_C1/`, and this RESULT.
  - Parallel slices, left alone: `progress_notes/T-AUD-662.md`, `progress_notes/T-AUD-664.md`,
    `audit/recheck_20261213/probes_C2_C4/`, `audit/recheck_20261213/probes_C5_C6/`.
  - Also present, not in the listed parallel set, not mine, left alone: ` M apps/wired/audit_tasks/DISPATCH.md`,
    ` M apps/wired/audit_tasks/PROGRESS.md`, `?? apps/wired/audit_tasks/T-AUD-680_accuracy_baseline_680(2).md`,
    `?? apps/wired/audit_tasks/authoring/T-AUD-680.author.md`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1 prints `OK slice C1: 22 findings; FIXED 16, OBSOLETE 1, PARTLY 5` |
| 2 | MET | Verdict counts, `## Still present (HIGH)` and the OBSOLETE replacement (`nothing`) in `## Summary` |

## Decisions the task did not specify
- **F-C1-13 is PARTLY, not FIXED or STILL_PRESENT.** The stated symptom still reproduces: an INVALID sample gives
  `EF-003 is_fault: True`. However, the ADR-0007 amendment of 2026-11-13 (T-COMA-17) adopted this on purpose, with
  `LOW_CERTAINTY` and `GAS_SAMPLE_INVALID`. T-AUD-669 rules on it.
- **F-C1-16 is OBSOLETE.** A fix (9f27f639) existed, but the whole v1 path was later deleted. Both commits are in
  `fix_commit`.
- **F-C1-21 is FIXED although its scratch probe fails.** The probe fails with `KeyError: 'fuel_pressure'`, which
  happens because the PID was removed. The finding itself allows "or the row is removed".
- **F-C1-11 is PARTLY.** The OBD part is fixed. SINGLE_POINT on `execution_meta` is now a documented BDD deviation
  (COMLab_BDD.md:40), but the scenario at COMLab_BDD.md:272 still asserts it.
- **New probes cover residuals only** (6 of 22). The other findings are evidenced by the October probe re-run (R4
  "re-run the report's probe").
- **The csv was written in two Python `csv` runs (write, then append).** A single ~100-line stdin command failed in
  the shell layer, and `impl_guard` refused a script file outside Files to touch. See note A5.

## Seen, not in scope
- With `fuel_system_status=CL` and zero trims, EF-003 ("Closed-loop fuel control disabled / trims ...") scores 0.75
  and wins (it abstains on the floor) for INCOMPLETE_OXIDATION, UNCLASSIFIED and INVALID-sample gas. Source:
  `probes_C1/F-C1-2.py` and `F-C1-13.py`. A closed-loop car with neutral trims supports that rule at 0.75.
- `integration_shim.py:165`: the comment "REG-V2 has no horizon gate" is stale, because `_hardware_gate` (:1358) now
  prunes RM-004 by era.
- `audit/scratch/C1/test_c1_era_pids_deploy.py::test_fuel_pressure_pid_resolvable` and
  `test_c1_stage_a.py::test_v1_path_accepts_missing_dtc_lab_output` now fail only because their target was removed.
  Read as live defects, they would mislead a later rerun.

## Pre-existing changes preserved
The tree was clean at start. All later changes by others (listed under Step 2) are untouched.

## Rollback
Delete the untracked files listed under Files changed (no commit was made; Cowork commits each slice at review).

## Remaining risks or uncertainties
- F-C1-10: the report's 39-case mismatch sweep was not re-run. Only the cited case was, plus a read of
  `_reported_fault_score`.
- F-C1-5: the live Render URL was not checked (no network).
- F-C1-6: I did not check whether any input carries VVT equipment data for CT-001 to gate on.

Branch: `git -C repo branch --show-current` → `audit-T-AUD-fixes-20261211`. No commit (the task says "Do not commit").
