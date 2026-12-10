# Result

## Status
completed

## Summary
Read-only survey `apps/wired/audit_tasks/surveys/T-AUD-360_lean_vs_exhaust.md` answers Q1-Q4.
- The rule engine itself picks EL-001 on CASE-012, CASE-036 and EXT-205. LC-002 is pruned because its GATING
  `LEAN_MIXTURE` chemistry row fails: the gas lab state is `TIMING_RETARDED`. EL-001 0.951 then beats LC-001 0.95 on
  base_weight alone (0.851 against 0.85, with the same two SUGGESTIVE rows). The evidence tie-break does not promote
  LC-001: the gap of 0.001 is not an exact score, and the corroboration count is 1, which is less than 2.
- The routing-tag discriminator (`LEAN_HISTORY` → lean_condition, +0.10, clamp at 1.0) lifts LC-001 to 1.0 as a
  sibling. `_reported_fault_score` keeps EL-001 at 0.951.
- CSV-068 and YAML-CSV68: NF-002 passes all 7 GATING rows (CO 0.08 ≤ 0.1). The cases expect LC-002, but their library
  conclusion is `Ghost_Lean_DTC_False_Trigger`.
- One point is OPEN, with a settling command: why GASLab emits TIMING_RETARDED for near-stoichiometric gas.

## Files changed
- `repo/apps/wired/audit_tasks/surveys/T-AUD-360_lean_vs_exhaust.md` (created)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-360.md` (created)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-360.md` (created)

## Commands executed
- First action (verbatim) and Preconditions loop (printed `checked`, no MISSING).
- Probe A and Probe B: `cd apps/wired && PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe - CASE-012 CASE-036 EXT-205 CSV-068 YAML-CSV68` with the script on stdin (exit 0; scripts summarised in the progress note). They call `wired.composition.diagnose(row_to_raw_inputs(row), ...)`, as run_suite.py does, and wrap `registry.integration_shim.route_case_with_diagnostics`.
- `sed -n` and `grep -n` reads of integration_shim.py, fault_atlas_router.py, the rules JSON, tag_discriminator.yaml, cases_petrol_v7.csv (via a csv one-liner), crosscheck_comlab.csv and labs/gaslab/wiki/03_five_gases_reference.md.
- Verification steps 1-2 (below).

## Validation evidence
```
$ grep -n '^## Q' apps/wired/audit_tasks/surveys/T-AUD-360_lean_vs_exhaust.md
22:## Q1
84:## Q2
118:## Q3
162:## Q4
$ git status --porcelain     (re-run after this RESULT was written; output below)
?? apps/wired/audit_tasks/progress_notes/T-AUD-360.md
?? apps/wired/audit_tasks/results/RESULT_T-AUD-360.md
?? apps/wired/audit_tasks/surveys/T-AUD-360_lean_vs_exhaust.md
```
Expected success: four headings, and only the three created files as `??`. The previous decisive failure, an edited
code, rule, case or register file (any ` M` line), is absent.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1 prints `## Q1`, `## Q2`, `## Q3` and `## Q4` (lines 22, 84, 118, 162) |
| 2 | MET | Each answer quotes path:line or prints probe output. One unsettled point is marked `OPEN:` with a settling command (the TIMING_RETARDED classification in Q1). The LC-003 lifted score and the CK0544 band effect are marked as derived, not printed |
| 3 | MET | Step 2 shows only the three created files (`??`) |

## Decisions the task did not specify
- I did not run run_suite again. The newest run (20261210_015135) postdates the T-AUD-362 acceptance commit 63d83250 and reproduces P0/P1 exactly. The run folder has no branch stamp.
- I added YAML-CSV68 to the probe set, because Q4 names it. It is not in the First action filter.
- I chose rules for the "DTC with no matching chemistry" search by description keywords (false, ghost, lone). The result is NF-002, MF-004 and CS-002. A rule that encodes this pattern without saying so in its description would be missed.
- W0185 cites `wiki/03_five_gases_reference.md:60`. I resolved it to `labs/gaslab/wiki/`, the only file with that name (`find labs -name 03_five_gases_reference.md`).

## Pre-existing changes preserved
None existed: `git status --porcelain` was empty at the start.

## Rollback
Delete the three untracked files. No tracked file changed, and no commit was made.

## Remaining risks or uncertainties
- OPEN: the root cause of the `TIMING_RETARDED` gas lab state on these cases is not traced (outside the named files). It decides whether LC-002 can ever fire here.
- I did not print the lifted LC-003 score (0.9 is derived from the discriminator formula).
- Possible link to T-AUD-364: the router clamps LC-001 to 1.0. I note it and do not answer it.

## Git
Loop rule for a read-only audit row: no commit (R2).
```
$ git -C repo branch --show-current
audit-T-AUD-360
$ git -C repo rev-parse --short HEAD
0058f6db   (unchanged from start)
$ git -C repo log --oneline 0058f6db..HEAD
(empty: no commit)
```
