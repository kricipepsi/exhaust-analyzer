# T-AUD-779 — authoring sidecar (Windows Cowork, 2026-12-14)

Input: ledger row T-AUD-779, area the lab contract modules (`gaslab/contracts.py`, `gaslab/dna_view.py`, `obdlab/schemas/`, `dtclab/schemas/`, `vinlab/models.py`, `dnalab/models.py`, `symptomlab/models.py`). Tier 3 (a judgement-heavy read with new probes); agy lane, Neon high, effort
medium. Audit row: the deliverable is a document plus probes, no production code.

### Verified context ###
1. Scope: `check_area.py T-AUD-779 --list` on `b2f3636c` prints 15 files, 1611 lines (`wc -l` on the list). The
   scope map lives in `audit/logic_20261213/check_area.py` `SCOPE`, written by Cowork (T-AUD-670 follow-up), so the
   auditor cannot narrow it.
2. Leads L1..L1: CHARTER.md `## Reading list` and `## Trace deviations` (T-AUD-670, accepted 2026-12-14).
3. App packages `comlab, registry, gaslab, obdlab, dtclab, vinlab, dnalab, symptomlab, wired` import from
   `C:/4DApp/repo` in `.venv`; `ui_payload` needs `apps/ui` on `sys.path` (measured 2026-12-14).
4. Checker rehearsed on a copy of `apps/wired/wired` under `recheck/scratch/logic_tasks/troot`: green `OK area
   T-AUD-676: 4 modules read, 2 defects (1 reproduced, 1 unreproduced)` exit 0; red: missing module, probe without
   `REPRO`, class 8 and a line past the end each gave one `ERROR`, exit 1.

### Rulings and the tradeoff that lost ###
- Strict split of the ledger areas by size (operator 2026-12-05): 8 areas became 15 rows of about 1,000-2,400 lines.
  Lost: one row per area (671 alone was 4,232 lines plus schemas).
- One shared checker with a fixed scope map, not a per-row one-liner. Lost: 15 copies of the same check.
- Probes in `repo/audit/logic_20261213/probes/`, not `recheck/` (the ledger text): they must outlive this clone for
  the fix rows. Lost: the ledger wording.
- Review: Cowork re-runs the checker, runs every `HIGH` probe and reads each lead ruling; no second-model review on
  an audit row (no production code; T-AUD-679 re-reads every defect). Lost: an Opus lane review per row (15 runs).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | DEFERRED | the area file is the deliverable; observable: `OK area T-AUD-779: 15 modules read, ...`, exit=0 |
| step 2 | DEFERRED | observable: `ERROR missing module`, exit=1 on the copy without its first module row |
| step 3 | DEFERRED | only this row's files |

### Exclusivity ###
Creates only `repo/audit/logic_20261213/areas/T-AUD-779.md` and `probes/T-AUD-779/`, plus its note and result. Parallel with
every other area row.

### Progress hook ###
T-AUD-779: logic audit of 15 files; defects with probes.

### Cold read ###
skipped, plan-gated: Plan NONE and no trigger fired (new task, no contradiction grep hit).

### Correction history ###
(none)
