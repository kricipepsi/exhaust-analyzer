# Result

## Status
completed

## Summary
I read all 10 in-scope DTCLab modules (1221 lines) against CHARTER sections Data-flow map S6, B2/B6 and Defect classes.
I ruled L1 REJECTED as a DTCLab defect: `dna_view=None` behaves as documented, and the DNA loss is upstream in composition (recorded as an out-of-scope lead for T-AUD-676).
I ruled L2 CONFIRMED with D1 and D4.
I found five defects, and each has a probe that reproduces it. None is HIGH: D1 is reachable through `diagnose`, but it did not change the era3_014 verdict for any of the 5 codes I tried.
- D1 MEDIUM: permanent ($0A) codes are never routed to tags.
- D2 MEDIUM: `ranking.py` bypasses the HIGH-confidence hardware gate. `classify_top3` returns `catalyst_failure` 1.0 for a car with no catalyst.
- D3 LOW: the Euro category is never forwarded, so the Mode $06 MONITOR_ABORTED branch is dead.
- D4 MEDIUM: a historical context is classified when no DTC is stored.
- D5 MEDIUM: a NaN Mode $06 margin is classified PASSED.

## Files changed
- `repo/audit/logic_20261213/areas/T-AUD-675.md` (new)
- `repo/audit/logic_20261213/probes/T-AUD-675/D1.py` .. `D5.py` (new)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-675.md` (new)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-675.md` (new)

## Commands executed
- First action and Preconditions (outputs in the note's readiness line (a)).
- `check_area.py T-AUD-675 --list | tr -d '\r' | xargs wc -l` gave 1221 total.
- Scratch experiments `C:/4DApp/recheck/scratch/T-AUD-675/exp1..exp4.py` (outside the clone).
- Each probe was run alone, and `py -m ruff check audit/logic_20261213/probes/T-AUD-675/` passed.
- Verification steps 1-3.

## Validation evidence
```
OK area T-AUD-675: 10 modules read, 5 defects (5 reproduced, 0 unreproduced)
exit=0
ERROR missing module labs/dtclab/dtclab/__init__.py
exit=1
```
Step 3 `git status --porcelain` showed this row's untracked files, plus the parallel row T-AUD-676's `progress_notes/T-AUD-676.md`, `areas/T-AUD-676.md` and `probes/T-AUD-676/`. I left the T-AUD-676 files alone.
The previous decisive failure is absent. Before this row there was no area file, and the checker printed `ERROR no area file`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1 printed the OK line above and `exit=0`. |
| 2 | MET | Step 2 printed `ERROR missing module labs/dtclab/dtclab/__init__.py` and `exit=1`. |
| 3 | MET (reviewer to confirm by reading) | `## Leads` rules L1 REJECTED and L2 CONFIRMED (D1, D4), each with a `file:line`. |
| 4 | MET, with a note | `git diff 5b2f3e45 --stat` lists 25 paths. All of them come from parallel commits `7dab60fa` (register resync) and `dbee4258` (T-AUD-674) that landed during this row. None is from this row (`git diff 5b2f3e45 --name-only \| grep -c T-AUD-675` gave 0). This row's files are untracked and all are in Files to touch. |

## Decisions the task did not specify
- **No commit.** The Deliverables name no commit, and Verification step 3 allows "this row's files". I left the lane commit to Cowork.
- **The routing YAML drift went under Out-of-scope leads.** This is P0121 routed to THERMAL instead of LEAN, and P2187/P2189/P0087/P0219 with no rule. `config/` is outside every row's `.py` scope, so there is no owning row. Cowork assigns it.
- **Severity of D2 and D5 is MEDIUM.** They are reachable only by a direct call: `ranking.py` has no production caller, and a NaN margin cannot come from the UI.
- **Severity of D1 is MEDIUM.** To test whether D1 is HIGH, I monkeypatched the mapper to route the permanent code. The era3_014 verdict stayed NF-001 0.93 for P0171, P0420, P0300, P0011 and P0507. I did not try other corpus cases.
- **D1 and D4 probes call `wired.composition._run_dtclab`.** This is the S6 function that `diagnose` calls. I gave it the era3_014 S1 `dtc` group, so the probes read the DTCLab payload directly, not the final verdict.
- **Duplicate DTC codes are not recorded as a defect.** No source requires deduplication, and the verdict was unchanged (NF-002 0.96 both ways).

## Pre-existing changes preserved
- T-AUD-674's untracked files at the start were later committed by their own lane in `dbee4258`. I did not touch them.
- I did not touch the T-AUD-676 untracked files either.

## Rollback
All of this row's files are untracked. To roll back, remove the four paths in Files changed. Nothing is committed.

## Remaining risks or uncertainties
- **D1 rests on the wiki's "Routing implication" and the §16 weights.** The sanitizer's own docstring says "Map confirmed DTCs". A reviewer may rule that this is by design.
- **D4's expected value `UNKNOWN` comes from the field description "at DTC storage moment".** No consumer reads the field today.
- **Branch and log:** `git -C repo branch --show-current` gave `audit-T-AUD-fixes-20261211`. `git -C repo log --oneline 5b2f3e45..HEAD` at the finish gave `5ac76c43 audit(T-AUD-676)`, `664c99b0 T-AUD-674: accept (ledger)`, `28191cd8 docs(T-AUD-674): result`, `dbee4258 audit(T-AUD-674)` and `7dab60fa registers resynced`. All five are parallel lanes, and none is from this row. Criterion 4 diff counts therefore grow as other lanes commit, but they still hold no T-AUD-675 path.
