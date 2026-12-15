# Result

## Status
completed

## Summary
Logic audit of the eight COMLab rule files `mechanical_wear` .. `vacuum_leak`. The area file
`audit/logic_20261213/areas/T-AUD-776.md` lists all 8 modules, rules lead L1 `CONFIRMED (D1)`, and records 13 defects,
all reproduced by probes: 4 HIGH, 5 MEDIUM, 4 LOW.
- HIGH, all through `diagnose` with UI widgets:
  - D1: NF-001 no_fault 0.93 with a confirmed P0507 or P0305 (its `none_present` list has 19 codes).
  - D2: NF-002 no_fault 0.96 with P0171 + P0301 + P0420 (the rule says "lone").
  - D3: NF-001 no_fault 0.93 at a freeze-frame coolant temperature of 120 °C.
  - D4: OV-001 overheating 0.85 at a coolant temperature of 90 °C, on freeze-frame rpm > 1000 alone.
- MEDIUM:
  - D5: OV-004 fires at 90 °C.
  - D6: OV-003 can never lead its group.
  - D7: SF-009 outranks the heater rule SF-007.
  - D8: the VL-003 ceiling (0.80) is below its base weight (0.85).
  - D9: NS-001/NS-002 fire on a running engine.
- LOW:
  - D10–D12: dead chemistry rows under a single-state chemistry gate (MW-004, MF-006, RM-003).
  - D13: the SF-004 description does not match its rows.

There are two out-of-scope leads: `integration_shim.py:1125` (T-AUD-672) and `ui_payload.py:1358` (T-AUD-677).

## Files changed
- `audit/logic_20261213/areas/T-AUD-776.md` (new)
- `audit/logic_20261213/probes/T-AUD-776/D1.py` .. `D13.py` (new, 13 files)
- `apps/wired/audit_tasks/progress_notes/T-AUD-776.md` (new)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-776.md` (new, this file)

## Commands executed
- First action and Preconditions (see note `## Readiness`).
- `check_area.py T-AUD-776 --list`, `wc -l` on the list (2381 lines).
- Scratch experiments under `C:/4DApp/recheck/scratch/T-AUD-776/`: `dump.py` (rule dump), `exp.py` (`diagnose` with widget overrides), `grid.py` (324 inputs), `rule_exp.py` (direct `_score_rule`).
- Each probe run alone, then Verification steps 1-3; `py -m ruff check` and `py -m ruff check --select S` on the probes.

## Validation evidence
- Step 1: `OK area T-AUD-776: 8 modules read, 13 defects (13 reproduced, 0 unreproduced)`, `exit=0`.
- Step 2: `ERROR missing module labs/comlab/registry/rules/mechanical_wear.json`, `exit=1`.
- Step 3 (before commit): `?? apps/wired/audit_tasks/progress_notes/T-AUD-776.md`, `?? audit/logic_20261213/areas/T-AUD-776.md`, `?? audit/logic_20261213/probes/T-AUD-776/`, plus the parallel row T-AUD-777's `progress_notes/T-AUD-777.md`, `areas/T-AUD-777.md`, `probes/T-AUD-777/` (left alone).
- The previous decisive failure is absent: with no area file the checker printed `ERROR no area file`. It now prints OK.
- ruff: `All checks passed!` on both runs.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1 output above, exit 0 |
| 2 | MET | Step 2 output above, exit 1 |
| 3 | MET | `## Leads` rules L1 `CONFIRMED (D1)` with `no_fault.json:84` |
| 4 | MET (with a note) | This row's own changes are only the 4 paths in Files to touch. The literal `git diff 2837fc68 --stat` also lists 15 files from 5 commits by other rows on the same branch (T-AUD-723, gaslab-docs register, T-AUD-774), made during this session. None touches an audited path. |

## Decisions the task did not specify
- Severity for a rule that can never lead its own group (D6, D7): MEDIUM, because the family and `is_fault` do not change. The rule id and its remediation do change.
- D9 covers NS-001 and NS-002 in one row (same cause, same file). The location is the NS-001 line, and the summary names the NS-002 line.
- D10–D12 are three rows, not one, because each lies in a different file.
- D3 is separate from D1: it reproduces with MIL only and no confirmed code, so the cause is the missing ECT exclusion and the ceiling order, not the DTC list.
- Severity of the direct-call findings (D6, D8, D9) is MEDIUM per R4 ("reachable only by a direct call"). For D7 I used the UI path.
- The tip sha in the area header is `0c8c6092` (HEAD at writing), not BASE `2837fc68`.

## Pre-existing changes preserved
At First action, the files of a parallel row: `apps/wired/audit_tasks/PROGRESS.md` (M), `progress_notes/T-AUD-774.md`, `probes/T-AUD-774/`. These were later committed by that row. During the session T-AUD-777 files appeared. I touched none of them.

## Rollback
`git revert` the T-AUD-776 commits on `audit-T-AUD-fixes-20261211` (or `git rm` the 4 paths). No other file changed.

## Remaining risks or uncertainties
- P1 line count is 2381 here, against 2388 pinned at `b2f3636c`. The file count (8) matches.
- I wrote the probes D1–D5 and D7 before the readiness lines in the note. The order deviation is recorded in the note; the facts in the lines were measured before any write.
- D6/D8: the right ceilings are domain values that the repo does not state. The probes show the ranking, not the correct number.
- The `## Time` context column is ABSENT: no context meter was available to the session.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 2837fc68..HEAD
52d0cb93 audit(T-AUD-776): COMLab rule files M-V logic area file, 13 defects (13 probes), note and result
0c8c6092 T-AUD-774: accept (ledger)
eeeb5bc8 docs(T-AUD-774): result branch and log
fce98e3b audit(T-AUD-774): COMLab analytics/observability logic area file, 10 defects (9 probes), note and result
d9109f68 gaslab-docs register resynced after T-AUD-723 (BDD :32-33; dilution gate claims GD0517/518 same_as GD0035); T-AUD-781 scope adds PRD:85/HLD:75; sweep 49 passed
dee9f4f3 T-AUD-723: accept (ledger); T-AUD-781 registered (BDD_GASLab drift F1-F3)
```
The T-AUD-776 commit is `52d0cb93` (plus the commit that adds this section). The other lines are commits by other rows on the same branch.
