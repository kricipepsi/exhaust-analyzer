# Result

## Status
completed

## Summary
`apps/wired/audit_tasks/surveys/T-AUD-398_router_lift_order.md` answers Q1-Q4.
- **Q1:** after the shim, the router runs three steps that change scores: the symptom prior (`:372-437`), the
  routing-tag lift (`:439-465`) and delta-v2 (`:467-493`). Only delta-v2 re-chooses `fault_code`, and it is off in
  production. The lift's own config says it should "lift a family from runner-up to winner"
  (`tag_discriminator.yaml:12-14`). T-COMA-11 (`e623d163`) chose to correct only the confidence.
- **Q2:** 12 rows. Counterfactual: family FAIL→PASS 8 / PASS→FAIL 1; code FAIL→PASS 6 / PASS→FAIL 0. 11 of 12 have a
  lift: 9 by a routing tag and 2 by the symptom prior. EXP-N004's sibling comes from a report cap, not a lift.
- **Q3:** both options were settled by in-memory probes over 314 cases.
  - A (lift in the shim): 28 verdicts change. Family 9 FAIL→PASS / 3 PASS→FAIL; code 6 / 11. This includes 12
    within-family LC-001→LC-002 re-choices caused by the 1.0 tie and the base_weight tiebreak. The shim's tag map
    differs from the router's: THERMAL/COOLANT point to different families, and the router has 6 extra tags.
  - B (re-choose in the router): 14 verdicts change. Family 9 / 2; code 6 / 2. This matches Q2 on P2.
  - C: moves nothing.
  - Tests that pin the lift are listed.
- **Q4:** 6 rules carry `perception_flag`. SF-001/SF-002 duplicate their chemistry state. No production code reads the
  field: only the schema declaration and 3 presence tests.

## Files changed
- `repo/apps/wired/audit_tasks/surveys/T-AUD-398_router_lift_order.md` (created)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-398.md` (created)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-398.md` (created)
- Run-time, git-ignored: `repo/apps/wired/v7/runs/20261210_151939/`. No probe file: probes ran from stdin (see
  Decisions).

## Commands executed
- Preconditions loop → `checked`.
- First action → branch `audit-T-AUD-398`, run `20261210_151939`, `MF-001 misfire 0.901 True margin RM-006 1.0`,
  `12 ['era3_013', 'era3_018', 'CASE-012', 'CASE-018', 'CASE-036', 'CSV-100', 'EXP-N004', 'EXT-205', 'EXT-210', 'EXT-216', 'PDF-4G-02', 'case_008']`.
- `git log -S` on each step literal → `8463d217` (published build) and `e623d163` (T-COMA-11).
- Q2 probe, A probe (twice; the first run had a probe defect, see note), B probe, and the map-diff/tie probe. All
  were stdin Python under `C:/4DApp/.venv/Scripts/python.exe -B`. The text is in the progress note § Probes.
- `grep` for perception_flag, the discriminator tests and the wiki/docs, as quoted in the survey.

## Validation evidence
```
$ grep -n '^## Q' apps/wired/audit_tasks/surveys/T-AUD-398_router_lift_order.md
8:## Q1
57:## Q2
98:## Q3
214:## Q4
$ git status --porcelain
?? apps/wired/audit_tasks/progress_notes/T-AUD-398.md
?? apps/wired/audit_tasks/results/RESULT_T-AUD-398.md
?? apps/wired/audit_tasks/surveys/T-AUD-398_router_lift_order.md
```
Expected success: four `## Q` lines, and only the three created files as `??`. Absence of failure: no ` M` line and no
fourth file.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | step 1 prints `## Q1` … `## Q4` (above) |
| 2 | MET | each answer cites `path:line` with a quote, or a probe command with its printed output. Unsettled points are `OPEN:` (uncapped A variant, B prior/discriminator split, corpus-case test pins, T-AUD-364 tests on an A branch) |
| 3 | MET | Q2 table has 12 rows (one per P2 id), plus the four counts `8 / 1 / 6 / 0` |
| 4 | MET | step 2 shows only the three created files |

## Decisions the task did not specify
- **Probes ran from stdin, not from `C:/4DApp/recheck/T-AUD-398/`.** `impl_guard` refused the file write. The task
  allows that path under "Run-time writes", but the guard reads only the CREATE list. I did not bypass the guard.
  The probe text is in the note.
- **Q3 A and B settled with in-memory monkeypatches.** No repo edit, so R2 holds. This is in place of `OPEN:`.
- **A used the router's tag table and `min(s + 0.10, 1.0)` at `_score_rule`.** A different table or no clamp would
  give a different result (`OPEN:`).
- **Top sibling** = the sibling with the highest `confidence_score`. The counterfactual uses `run_suite.py:152-158`
  scoring.
- **Lift attribution** counts the symptom prior as a lift (Q2 asks "how many have a lift at all"). The routing-tag
  count (9) is given separately.

## Pre-existing changes preserved
The tree was clean at the start (`git status --porcelain` empty). HEAD `68a6585c` ("T-AUD-398: author router lift
order survey (tier 3)", 2026-12-10 15:18:57 +0100) is Cowork's authoring commit and was there before my First
action (14:19:27Z). I did not touch it.

## Rollback
Delete the three untracked files. No commit was made and no tracked file changed.

## Remaining risks or uncertainties
- **A's result depends on the clamp and the table chosen.** The 12 LC-001→LC-002 re-choices come from the 1.0 tie.
- **B's 14 changes include the symptom-prior re-choice.** A discriminator-only B was not split out (`OPEN:`).
- **The probes replicate the suite's `diagnose` call and `score_case`.** They do not rerun `run_suite.py` with the
  patch, so the overall `outcome` classification and accuracy % per option are not computed: ABSENT for both, 0 of
  2 options, cause: the probes score dimensions only.
- **One probe defect was found and fixed during the work.** The note records it.

Branch and log:
```
$ git -C repo branch --show-current
audit-T-AUD-398
$ git -C repo log --oneline audit-T-AUD-402..HEAD
68a6585c T-AUD-398: author router lift order survey (tier 3)
```
(That commit is Cowork's; this task made no commit, per R2.)

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| First action → survey + verify step 1 | 2026-12-10T14:19:27Z | 2026-12-10T14:28:35Z | 9 | ABSENT |
| note + RESULT + final verify | 2026-12-10T14:28:35Z | 2026-12-10T14:29:39Z | 1 (64 s, from `date -u`) | ABSENT |
| total | 2026-12-10T14:19:27Z | 2026-12-10T14:29:39Z | 10 | ABSENT |
Stop rule 50 min, expected 35 min. Tripwire not reached.
