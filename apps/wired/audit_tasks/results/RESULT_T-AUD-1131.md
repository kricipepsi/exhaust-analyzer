# Result

## Status
completed

## Summary
Completed survey `T-AUD-1131` on `NF-002` without changing source files.

- P1 reproduced at `5dc40b5f`: `r1131a  NF-002  0.96 ABST banner=success` (shim resolved inside worktree).
- Q1: **2** of 314 rows in `apps/wired/v7/data/cases_petrol_v7.csv` (311 diagnosed, 3 expected-invalid errors) get `NF-002`: `CSV-068` and `YAML-CSV68`. Both carry `confirmed=["P0171"]`, `dtc_active_mil=true`, oracle `no_fault/NF-002`, and score `0.96` (`abstained=True`, `margin`, `banner=success`). `case_049` (`no_fault.json:183`) is absent from `cases_petrol_v7.csv` and has blank `nox` in `corpus_curated.csv:241`.
- Q2: A4 inputs 1 (`P0171` + MIL), 2 (trims `+4/+15`), and 3 (FF `+35`) all return `NF-002 0.96 ABST banner=success`. Input 4 (`P0171+U0100`) and `P0171+P1131` return `LC-001 1.00 banner=warning`.
- Q3: Option A (retire `NF-002`) and Option B (limit `NF-002`) move the exact same **2** v7 cases (`CSV-068`, `YAML-CSV68`) to `LC-001 1.00 warning`. Option B keeps `NF-002 0.96 ABST banner=success` on stored `P0171` without MIL (`active_mil=False`).
- Q4: Recommend Option A (retire `NF-002`), with one `Proposed row:` block (tier 2) and an explicit caveat that `EL-001`/`LC-001`/`MF-002` still fire on `NORMAL_OPERATION` + `P0171` unless addressed in a separate follow-up row.

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| survey + write | 2026-12-25T22:37:21Z | 2026-12-25T22:40:49Z | 3.5 | ABSENT |

## Files changed
- `apps/wired/audit_tasks/surveys/T-AUD-1131_nf002_lean_code.md` (created)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1131.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1131.md` (created)

## Commands executed
- `git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD`
- `git merge-base --is-ancestor c5930e09 HEAD; git log --oneline c5930e09..HEAD -- labs/comlab/registry/rules/no_fault.json labs/comlab/registry/integration_shim.py labs/comlab/registry/corpus_curated.csv apps/wired/v7/data/cases_petrol_v7.csv`
- `C:/4DApp/.venv/Scripts/python.exe C:/4DApp/recheck/scratch/preauth/probe.py "C:/4DApp/.agy/T-AUD-1131" r1131`
- Inline Python scripts for: full `cases_petrol_v7.csv` sweep (314 rows), `corpus_curated.csv` direct `RegistryV2Router` proxy (252 rows), A4 inputs + variants + scored-rule hook, Option A and Option B in-memory simulations, and test-file `NF-002` reference scan
- `C:/4DApp/.venv/Scripts/python.exe C:/4DApp/.claude/skills/writing-simplified-technical-prose/checkers/ste_check.py apps/wired/audit_tasks/surveys/T-AUD-1131_nf002_lean_code.md`
- `### Verification ###` steps 1–4 (outputs reported in the final answer)

## Validation evidence
- P1: `shim: C:\4DApp/.agy/T-AUD-1131/labs\comlab\registry\integration_shim.py` and `r1131a  NF-002  0.96 ABST banner=success | No fault found: clean combustion despite a lean fault code`.
- Q1 v7 sweep re-check: `total=314 errors=3 nf002=2 [('CSV-068', 'cases/cases_petrol_master_v5.csv:CSV-068'), ('YAML-CSV68', 'cases/cases_petrol_master_v5.csv:YAML-CSV68')]`.
- Q1 `corpus_curated.csv` proxy: `corpus_curated total= 252 nf002_hits= ['CSV-068', 'YAML-CSV68']`; `case_049` proxy returned `EL-001` with `nox=None` and `NF-002` with `nox=0.0`.
- `ste_check.py` (before removing 3 prose semicolons): `sentences=77 over20=7 over25=5 modal=0 perfect=0 semicolon=5 contraction=0 latin=0 filler=0 term_variant=0`.
- `### Verification ###` steps 1–4 run immediately after this write; outputs are pasted in the final answer.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | `apps/wired/audit_tasks/surveys/T-AUD-1131_nf002_lean_code.md` answers `## Q1`, `## Q2`, `## Q3`, and `## Q4`, with a `Proposed row:` block in `## Q4`. |
| 2 | MET | Every count has its command beside it; Q1 snippet was re-run and matched verbatim. |
| 3 | MET | Only the three paths in `### Files to touch ###` were created. No commits were made (per lane override in `T-AUD-1131.go.txt`). |

## Decisions the task did not specify
- Probes ran as inline `python.exe` commands instead of throwaway scripts under `C:/4DApp/recheck/scratch/1131/` because `T-AUD-1131.go.txt` forbids writing outside `C:/4DApp/.agy/T-AUD-1131`.
- HEAD was `5dc40b5f` (with `c5930e09` as ancestor and 0 commits touching the 4 input files). Results apply equally to `c5930e09`.
- `corpus_curated.csv` lacks `chemical_state`, `active_mil`, and `source_ref`; the survey reports both `cases_petrol_v7.csv` and a `NORMAL_OPERATION` proxy over `corpus_curated.csv`.
- Git branch/log paste is skipped per `T-AUD-1131.go.txt` (Cowork commits and promotes from `agy/T-AUD-1131`).

## Pre-existing changes preserved
None; `git status --porcelain` was empty at baseline.

## Rollback
Remove the three untracked files created in this worktree (`apps/wired/audit_tasks/surveys/T-AUD-1131_nf002_lean_code.md`, `apps/wired/audit_tasks/progress_notes/T-AUD-1131.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-1131.md`).

## Remaining risks or uncertainties
- Retiring or limiting `NF-002` alone moves `CSV-068`, `YAML-CSV68`, and A4 inputs 1–3 to `LC-001 1.00 warning` rather than `OPTIMAL_HEALTH 0.00 ABST info`. Cowork must confirm the intended target verdict before executing the proposed fix row.
- `case_049` is in `corpus_curated.csv` with blank `nox` and is absent from `cases_petrol_v7.csv`; it does not fire `NF-002` with `nox=None`.
