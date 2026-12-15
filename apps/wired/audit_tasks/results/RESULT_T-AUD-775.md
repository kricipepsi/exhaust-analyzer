# Result

## Status
completed

## Summary
I read all 9 in-scope files: `schema_v2.py` and the 8 rule JSON files `cam_timing` to `lean_condition`. Charter lead L1 is
CONFIRMED. I found 8 defects, and each has a probe that reproduces it:
- **D1 (HIGH):** EF-005 can never fire. It is GATING on SAMPLE_INVALID chemistry, and the shim blanks that state. This is
  the rule-side twin of T-AUD-672 D6.
- **D2 (HIGH):** EF-004 returns an `ecu_fault` verdict at 0.9 on a gas-only UI session with no DTC. Its own description says
  P0606 gates it, but the P0606 row's tier is DEFINITIVE.
- **D3–D5:** DTC sets disagree with their rule descriptions (EF-003, CT-006, CT-005).
- **D6:** the solo-survivor check counts rules per file, not per competition group.
- **D7:** the schema accepts `base_weight > confidence_ceiling` (VL-003 ships that way).
- **D8:** the `DTCRoutingTag` mirror has 19 members; DTCLab has 17.

## Files changed
- `repo/audit/logic_20261213/areas/T-AUD-775.md` (new)
- `repo/audit/logic_20261213/probes/T-AUD-775/D1.py` .. `D8.py` (new)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-775.md` (new)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-775.md` (new)

## Commands executed
- First action: `git status --porcelain && git branch --show-current && git rev-parse --short HEAD && check_area.py T-AUD-775 --list | wc -l`
  gave a parallel row's untracked note, `audit-T-AUD-fixes-20261211`, `2837fc68`, and `9`. Preconditions gave `checked`.
- Reading: `cat -n` / `sed -n` of the 9 files, the CHARTER sections, `check_area.py`, the shim's PID map, loader and
  evaluators (reference only), and the GASLab `rule_engine.py` SAMPLE_INVALID sites.
- Experiments (scratch, outside the clone): `C:/4DApp/recheck/scratch/T-AUD-775_{centres,exp,ef4}.py`. A first full-grid
  sweep (`T-AUD-775_sweep.py`) hit the 280 s cap (exit 124). I replaced it with a 243-point in-box sample per state (250 s).
- Verification steps 1-3 exactly as the task states. Also `py -m ruff check`, `ruff --select S` and `py -m pyright` on the probes.

## Validation evidence
- Step 1: `OK area T-AUD-775: 9 modules read, 8 defects (8 reproduced, 0 unreproduced)`, `exit=0`. The previous decisive
  failure (no area file, so no OK line) is gone.
- Step 2: `ERROR missing module labs/comlab/registry/schema_v2.py`, `exit=1`.
- Step 3: `?? apps/wired/audit_tasks/progress_notes/T-AUD-775.md`, `?? audit/logic_20261213/areas/T-AUD-775.md`,
  `?? audit/logic_20261213/probes/T-AUD-775/`, plus the parallel row's `?? apps/wired/audit_tasks/progress_notes/T-AUD-778.md`
  and `?? audit/logic_20261213/probes/T-AUD-778/` (not touched). This RESULT file is added after that run.
- Probes: D1-D8 each print `REPRO D<n> ...` and exit 0. ruff: `All checks passed!` (twice). pyright: `0 errors, 0 warnings`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1 output above, `exit=0` |
| 2 | MET | Step 2 output above, `exit=1` |
| 3 | MET | `## Leads` in the area file rules L1 (`CONFIRMED (D1, D2)`) with `file:line` reasons; reviewer to read |
| 4 | MET | No commit, so `git diff $BASE --stat` lists no tracked change. Untracked files are only this row's 4 paths (`git status --porcelain`) apart from the parallel T-AUD-778 files. `git diff --stat 2837fc68 HEAD` shows Cowork's own commits for other rows, made during this row. |

## Decisions the task did not specify
- **P1 line count.** `wc -l` gives 2018. 7 JSON files lack a final newline, and `splitlines()` gives 2025 = P1. The
  `## Modules read` line column uses the `splitlines()` counts.
- **Moved HEAD.** HEAD moved from `2837fc68` to `00648c3c` during the row (Cowork commits for other rows). No in-scope
  file changed, and the area header records `00648c3c`.
- **D1 duplicates T-AUD-672 D6.** D1 has the same root cause as T-AUD-672 D6. I kept it as a rule-side row, cross-referenced,
  so the T-AUD-679 merge can dedupe.
- **D7 severity.** D7 is MEDIUM, not HIGH. The confidence it changes (VL-003 reports above its ceiling) belongs to
  T-AUD-776 D8's rule. My probe shows the schema gap by a direct call.
- **D3/D4 severity.** D3 and D4 are MEDIUM. I reproduced them through `route_case_with_diagnostics` (a direct call), not
  through `diagnose`. A UI DTC session needs all 12 freeze-frame PIDs, and I did not build one.
- **Class for description-vs-code mismatches.** D3-D5 are class 1: the set operand differs from the documented set.
- **Rejected as defects.** These are recorded under `## Leads`, not as defects: the `longft1 ge 10.0` boundary (domain value
  needs a source); GASLab states not seen in sampling (T-AUD-673's area; listed as out-of-scope leads); the dangling
  `OBD_VOCABULARY §10.3` citations (docs; out-of-scope lead).
- **No commit.** Earlier audit rows on this branch were committed by Cowork, and the Deliverables name no commit.

## Pre-existing changes preserved
`apps/wired/audit_tasks/progress_notes/T-AUD-774.md` was untracked at baseline, and Cowork later committed it.
`apps/wired/audit_tasks/progress_notes/T-AUD-778.md` and `audit/logic_20261213/probes/T-AUD-778/` (a parallel row) are
untouched.

## Rollback
All changes are new untracked files. Delete `audit/logic_20261213/areas/T-AUD-775.md`,
`audit/logic_20261213/probes/T-AUD-775/`, the note and this result. No tracked file changed.

## Remaining risks or uncertainties
- D4: whether P0016-P0019 (crank/cam correlation) belong in CT-006's gate is a domain choice. The defect is the mismatch
  with the rule's own description.
- The GASLab reachability of TIMING_OVER_ADVANCED, EGR_STUCK_CLOSED, POA_SIGNATURE, CATALYST_OVERWHELMED and running
  INCOMPLETE_COMBUSTION is not proven either way: 243 samples per state, not a proof. If any is unreachable, the rules
  gated on it (LC-004, IF-004, IF-002/003, CF-001/003/006, CT-008) are dead. Handed to T-AUD-673.
- Context usage: ABSENT (not measured).

Branch and log:
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 2837fc68..HEAD   # no commit by this row; these are Cowork's commits for other rows
00648c3c T-AUD-777: accept (ledger)
e2695178 audit(T-AUD-777): COMLab registry tools logic area file, 8 defects with probes, result (committed by Cowork)
0a0ca93b T-AUD-776: accept (ledger)
2949e5ef docs(T-AUD-776): result branch and log
52d0cb93 audit(T-AUD-776): COMLab rule files M-V logic area file, 13 defects (13 probes), note and result
0c8c6092 T-AUD-774: accept (ledger)
eeeb5bc8 docs(T-AUD-774): result branch and log
fce98e3b audit(T-AUD-774): COMLab analytics/observability logic area file, 10 defects (9 probes), note and result
d9109f68 gaslab-docs register resynced after T-AUD-723 (BDD :32-33; dilution gate claims GD0517/518 same_as GD0035); T-AUD-781 scope adds PRD:85/HLD:75; sweep 49 passed
dee9f4f3 T-AUD-723: accept (ledger); T-AUD-781 registered (BDD_GASLab drift F1-F3)
```
