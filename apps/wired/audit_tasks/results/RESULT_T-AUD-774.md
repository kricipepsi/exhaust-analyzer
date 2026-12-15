# Result

## Status
completed

## Summary
Logic audit of COMLab analytics and observability (5 files, 1072 lines). The area file rules L1 `REJECTED` and L2
`CONFIRMED (D1)` and records 10 defects: 9 reproduced by probes and 1 `UNREPRODUCED`. Severity: 4 MEDIUM
(D2, D3, D7, D8), 6 LOW. There is no HIGH: `DeltaEngine` and `PowerLossAnalytics.compute` have no caller reachable
through `diagnose()` (D1; `T-AUD-671` D2/D11), so every defect in them is direct-call only.

## Files changed
- `repo/audit/logic_20261213/areas/T-AUD-774.md` (new)
- `repo/audit/logic_20261213/probes/T-AUD-774/D1.py` .. `D9.py` (new, 9 files)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-774.md` (new)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-774.md` (new, this file)

## Commands executed
- First action: `git status --porcelain && git branch --show-current && git rev-parse --short HEAD && check_area.py T-AUD-774 --list | wc -l`
  -> parallel-row lines only, `audit-T-AUD-fixes-20261211`, `ece6a08a`, `5`.
- Preconditions loop -> `checked`, no `MISSING`.
- P1/P2: `wc -l` on the list -> 1072; `grep -c '^[1-7]\. \*\*' CHARTER.md` -> 7.
- Each probe: `PYTHONDONTWRITEBYTECODE=1 $PY -X utf8 audit/logic_20261213/probes/T-AUD-774/D<n>.py` -> `REPRO D<n> ...`, exit 0 (n = 1..9).
- `py -m ruff check` and `py -m ruff check --select S` on the probes -> `All checks passed!`.
- Verification steps 1-3 (below).

## Validation evidence
- Step 1: `OK area T-AUD-774: 5 modules read, 10 defects (9 reproduced, 1 unreproduced)`, `exit=0`.
- Step 2: `ERROR missing module labs/comlab/comlab/analytics/__init__.py`, `exit=1`.
- Step 3 (before the commit): `?? apps/wired/audit_tasks/progress_notes/T-AUD-774.md`, `?? audit/logic_20261213/areas/T-AUD-774.md`,
  `?? audit/logic_20261213/probes/T-AUD-774/`.
- The previous decisive failure is gone: without an area file the checker prints `ERROR no area file ...` and exits 1
  (checked with `--md` on an absent path).

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1 output above, exit 0. |
| 2 | MET | Step 2 output above, exit 1. |
| 3 | MET | `## Leads` rules L1 (`REJECTED`, `delta_engine.py:248`, `fault_atlas_router.py:481`) and L2 (`CONFIRMED (D1)`, `delta_engine.py:193`). The reviewer checks this by reading. |
| 4 | MET (scoped) | This row's commit holds only the Files-to-touch paths (see `git show --stat` of the commit below). A plain `git diff ece6a08a --stat` also lists the files of the T-AUD-678 and T-AUD-723 commits that landed on the shared branch during the run; those are not mine. |

## Decisions the task did not specify
- The tip moved from `ece6a08a` to `dee9f4f3` during the run (parallel commits). The in-scope files and `comlab/core`
  have no diff between the two (`git diff --quiet`), so the header records `dee9f4f3`.
- Two code paths that look wrong are intentional and tested, so they are not defects: no-load EGR (`T-AUD-513`) and
  `RICH_ATTENUATING` with no family (`T-AUD-614`). Only the leftover dead `EGR_STUCK_CLOSED` mapping is D6.
- D3: expected behaviour for an absent HC taken from the module's own "absent channel is not gas-gated" rule and
  CHARTER class 3.
- D7: the probe checks only the direction (lean voltage -> λ > 1.0); the lean λ value needs a source.
- D8 duplicates the `T-AUD-671` out-of-scope lead at `power_loss_analytics.py:211`; I located it at the dereference
  line `:215` and gave it a probe.
- D10 left `UNREPRODUCED`: showing the missing fallback needs an OTLP export attempt, and R5 forbids network.
- I committed this row's files on the task branch, because AGENTS.md § git says to commit locally on the task branch.
  No push.

## Pre-existing changes preserved
At the first action: ` M labs/gaslab/docs/BDD_GASLab.md` and untracked T-AUD-678/T-AUD-723 notes and a test (parallel
rows). Later ` M apps/wired/audit_tasks/labaudit/gaslab_docs_{candidates,claims}.csv` appeared and went again. I did
not touch, stage or restore any of them.

## Rollback
`git revert <this row's commit>` on `audit-T-AUD-fixes-20261211`, or before the commit, delete the 4 new paths. No app
file changed.

## Remaining risks or uncertainties
- No defect is reachable through `diagnose()` today. If `enable_delta_v2` is turned on, D2 (crash on a
  `will_not_start` request with a second frame) and D3 (trust decided on a fabricated HC) become reachable and could
  change a verdict.
- D1 depends on the 3 charter traces. It does not prove that no payload `build_diagnose_payload` can build reaches the
  delta engine. The static facts behind it (`composition.py:255`, no `second_operating_point` builder) cover the rest.
- Context use: ABSENT (not exposed).

## Branch and log
`git -C repo branch --show-current` -> `audit-T-AUD-fixes-20261211`

`git -C repo log --oneline ece6a08a..HEAD` (this row's commit is `fce98e3b`; the rest are parallel rows on the shared branch):
```
fce98e3b audit(T-AUD-774): COMLab analytics/observability logic area file, 10 defects (9 probes), note and result
d9109f68 gaslab-docs register resynced after T-AUD-723 (BDD :32-33; dilution gate claims GD0517/518 same_as GD0035); T-AUD-781 scope adds PRD:85/HLD:75; sweep 49 passed
dee9f4f3 T-AUD-723: accept (ledger); T-AUD-781 registered (BDD_GASLab drift F1-F3)
2837fc68 docs(T-AUD-723): note and result
fa56f697 T-AUD-678: accept (ledger)
3e465b2b audit(T-AUD-678): VIN/DNA/symptom logic area file, 5 defects (4 probes), result (committed by Cowork)
cd2ec4de test(T-AUD-723): back 8 GASLab BDD orphan scenarios with tests; align diluted-sample scenario to the dilution screen
```
`git show --stat fce98e3b`: 12 files changed, 623 insertions, all under the 4 Files-to-touch paths. This branch-and-log
section was added in a second commit, which touches only this file.
