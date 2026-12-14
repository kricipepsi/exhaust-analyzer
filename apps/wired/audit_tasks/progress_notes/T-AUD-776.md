# T-AUD-776 progress note

## Readiness
- (a) Starting state: branch `audit-T-AUD-fixes-20261211`, BASE `2837fc68`, `--list | wc -l` = 8. `git status --porcelain` shows only a parallel row's files (`apps/wired/audit_tasks/PROGRESS.md` M, `progress_notes/T-AUD-774.md` ??, `audit/logic_20261213/probes/T-AUD-774/` ??). Matches First action. Preconditions: `checked`, no MISSING.
- (b) Red state: no area file exists, so `check_area.py T-AUD-776` exits 1 (`ERROR no area file`). That is the intended red.
- (c) Decisive value: P1 = 8 files (the checker lists 8). P2 = 7 classes (CHARTER `## Defect classes` 1..7). Line total is 2381 by `wc -l` on `b2f3636c`..`2837fc68`, not 2388 (see Assumptions).
- (d) No contradiction prevents the work.
- (e) Teach-back: I write `audit/logic_20261213/areas/T-AUD-776.md` with every in-scope rule file read, L1 ruled, and each defect with class, `file:line`, severity and a probe `D<n>.py` that prints `REPRO D<n>`. The decisive check is Verification step 1 printing `OK area T-AUD-776: 8 modules read, ...` with exit 0, and step 2 going red on a copy with one module row removed.

## Assumptions worked past
- P1 line count: `wc -l` gives 2381 lines at `2837fc68`; the task pins 2388 at `b2f3636c`. The file count (8) matches. I take the 7-line gap as drift between the two shas or a count method difference; the gate is the file count. SOFT, no blocker file.
- Order deviation: I wrote probes D1-D5, D7 (11:2x UTC) before these readiness lines. All five lines held at that time (the facts above were measured before any write). No guard refused the write. Recorded here so the reviewer can see it.
- Severity for a same-family shadowed rule (D6, D7): the family and `is_fault` do not change, so I rate it MEDIUM, not HIGH.
- A rule file is "read in full" through a dump of every key of every rule (`C:/4DApp/recheck/scratch/T-AUD-776/dump.py`) plus raw reads of `no_fault.json` and line greps for the anchors.
- HEAD moved during the session from BASE `2837fc68` to `0c8c6092` (5 commits by other rows: T-AUD-723 ledger, gaslab-docs register, T-AUD-774). `git diff --stat 2837fc68 HEAD -- labs/comlab/registry apps/ui apps/wired/wired labs/obdlab labs/comlab/docs` is empty, so the findings hold at the tip. The area header records `0c8c6092`.
- Parallel row T-AUD-777 files (`progress_notes/T-AUD-777.md`, `areas/T-AUD-777.md`, `probes/T-AUD-777/`) appeared untracked. I left them alone.

## Method
- Read CHARTER `## Data-flow map`, `## Boundary invariants` (B4-B6), `## Defect classes`. Read the shim (`integration_shim.py`, T-AUD-672) as reference only: evidence evaluators, `_score_rule`, `_score_rule_raw`, `_strict_support`, `_PID_DISPATCH`.
- Read all 8 rule files (dump of every key + raw `no_fault.json`). Tested each hypothesis on the UI path (`build_diagnose_payload` -> `diagnose`, scratch `C:/4DApp/recheck/scratch/T-AUD-776/exp.py`, `grid.py` 324 inputs in 37 s) or by direct `_score_rule` calls (`rule_exp.py`).
- Rejected hypotheses: none recorded as defects without a probe. Checked but not raised: OV-001 `rpm gt 1000` vs §23.3 `>= 1000` (no score effect: the DEFINITIVE ECT row already reaches the 0.85 ceiling); MW-005 `rpm gt 400` / NS-003 `rpm lt 400` leave rpm == 400 uncovered (no domain impact found).

## VERIFICATION GATE
| step | command | result |
|---|---|---|
| 1 | `check_area.py T-AUD-776` | `OK area T-AUD-776: 8 modules read, 13 defects (13 reproduced, 0 unreproduced)`, `exit=0` |
| 2 | red demo on copy without first module row | `ERROR missing module labs/comlab/registry/rules/mechanical_wear.json`, `exit=1` |
| 3 | `git status --porcelain` | this row's 3 paths + parallel row T-AUD-777's 3 paths |
| probes | `py -m ruff check` and `--select S` on `probes/T-AUD-776/` | `All checks passed!` (both) |
Previous decisive failure absent: before the area file existed, step 1 had no file to read (`ERROR no area file`); now it prints OK.

## CODE REVIEW
- Scope: writes are the area file, 13 probes, this note and the RESULT. No engine, lab, UI, corpus, charter, checker or ledger edit (R7).
- Probes: stdlib + app packages, `sys.dont_write_bytecode = True`, no file write, no network; each prints `REPRO D<n>` / exit 0, or `NOREPRO D<n>` / exit 1.
- Each defect names a source for the expected behaviour (rule description, OBD_VOCABULARY §23.1/§23.3, test file). D6 and D8 leave the right ceiling to a domain decision.
- Verdict: CLEAN.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action -> finish | 2026-12-14T11:16:13Z | 2026-12-14T11:25:44Z | 10 | ABSENT (no context meter available to the session) |
