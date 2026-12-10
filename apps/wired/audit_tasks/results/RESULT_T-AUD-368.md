# Result

## Status
completed

## Summary
Read-only survey `apps/wired/audit_tasks/surveys/T-AUD-368_lean_ghost.md` answers Q1-Q4.
- Q1: on CSV-066/CSV-107 (NORMAL_OPERATION, P0300), MF-001 fires on its SUGGESTIVE P0300 row at 0.901. MF-004 is
  clamped to its 0.70 ceiling, so MF-001 wins. The symptom prior then lifts MF-001 to 1.0.
- Q2: on CSV-068/YAML-CSV68 (NORMAL_OPERATION, P0171), LC-001 already fires on P0171 alone at 0.90. LC-002 is
  pruned by its GATING LEAN_MIXTURE row, and LC-003 by `weak_support_only`. NF-002 (gated on P0171, described as
  "false lean DTC") wins at 0.96, and EL-001 at 0.901 is also above LC-001.
- Q3 (base 94/294):
  - (a1) LC-002 made to fire on P0171: 75/294, 50 cases moved, both cases PASS.
  - (a2) NF-002 removed: 94/294, both cases go to EL-001 and still FAIL.
  - (b) LC-006 mirroring MF-004: 94/294, 0 moved, LC-006 at 0.70.
  - (c) both oracles set to no_fault/NF-002: 96/294, only the two cases move, both to PASS.
- Q4: wiki lines and claim ids for each option. Three points stay `OPEN:`, each with the command that settles it.

## Files changed
- `apps/wired/audit_tasks/surveys/T-AUD-368_lean_ghost.md` (created)
- `apps/wired/audit_tasks/progress_notes/T-AUD-368.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-368.md` (created)
- Temporary Q3 edits to `labs/comlab/registry/rules/lean_condition.json`, `labs/comlab/registry/rules/no_fault.json`
  and `apps/wired/v7/data/cases_petrol_v7.csv`, each restored with `git checkout --` right after its run.

## Commands executed
- First action and Preconditions as written in the task.
- `C:/4DApp/recheck/T-AUD-368/probe.py <cases> <rules>`: wraps `registry.integration_shim.route_case_with_diagnostics`
  and builds each case with `row_to_raw_inputs` + `diagnose(..., enable_fatal_gates=(tag == "invalid"))`, as
  `run_suite.py:284` does.
- `cd apps/wired && C:/4DApp/.venv/Scripts/python v7/run_suite.py` × 6: base `20261210_100938`; a1 `20261210_101110`;
  a2 `20261210_101148`; b `20261210_101227` (invalid, probe error, see the survey); b `20261210_101309`;
  c `20261210_101345`.
- `C:/4DApp/recheck/T-AUD-368/compare.py <base> <run>`; `C:/4DApp/recheck/T-AUD-368/variant.py <a1|a2|b|c>`.
- `git checkout -- <file>` after each variant.

## Validation evidence
Verification step 1, `grep -n '^## Q' apps/wired/audit_tasks/surveys/T-AUD-368_lean_ghost.md`:
```
19:## Q1
62:## Q2
93:## Q3
138:## Q4
```
Verification step 2, `git status --porcelain` (final, after this file was written):
```
?? apps/wired/audit_tasks/progress_notes/T-AUD-368.md
?? apps/wired/audit_tasks/results/RESULT_T-AUD-368.md
?? apps/wired/audit_tasks/surveys/T-AUD-368_lean_ghost.md
```
The previous failure mode is absent: no tracked file is modified (`git diff --stat` printed nothing), so every Q3
edit is restored. Base run equals Cowork's P0/P1 run: `compare.py 20261210_100148 20261210_100938` → `moved: 0 of 314`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | step 1 output above: four headings `## Q1`..`## Q4` |
| 2 | MET | every survey answer cites `path:line` with a quote, or a command with its printed output. Unsettled points are marked `OPEN:` with the command that settles them (a3 variant, the LEAN_HISTORY tie-break, where `master_gas_guide` lives) |
| 3 | MET | step 2 output above: the three created files only, as `??` |

## Decisions the task did not specify
- (a) is measured as two variants. a1 makes the oracle's LC-002 fire on P0171 (GATING→DEFINITIVE plus a P0171/P0174
  SUGGESTIVE row). a2 leaves LC-001, which already has the MF-001 shape, and removes NF-002. Reason: no row change
  makes LC-001 fire, because it already fires. The question is what stops it from winning.
- (b) LC-006 copies MF-004 row for row, with P0171/P0174 in place of P0300-P0312. `passes_cases` is set to the two
  target cases because the schema needs at least one item.
- (c) uses state `insufficient_evidence`, because `score_case` maps `is_fault_detected=False` to it
  (`run_suite.py` score_case). Confidence 0.90-1.00 is kept.
- The probe runs from scripts in `C:/4DApp/recheck/T-AUD-368/`, outside the clone.

## Pre-existing changes preserved
The tree was clean at the start (`git status --porcelain` printed nothing). Six run folders under
`apps/wired/v7/runs/` were added; that folder is ignored by git (it does not show in `git status`).

## Rollback
Delete the three created files. Nothing was committed (R2: Cowork commits).

## Remaining risks or uncertainties
- The a1 win over NF-002 is float noise: 0.9600000000000001 against 0.96.
- In Q3, "engine confidence" is the verdict `confidence_score`. The suite's final confidence can differ from the
  shim score after COMLab lifts (for example a1: shim 0.96, verdict 1.0).

Branch and log (read-only row, no commit):
```
$ git -C C:/4DApp/repo branch --show-current
audit-T-AUD-368
$ git -C C:/4DApp/repo rev-parse HEAD
190ad92ac9d4eb316f87538dac904534a5efee63   (unchanged from start)
```
