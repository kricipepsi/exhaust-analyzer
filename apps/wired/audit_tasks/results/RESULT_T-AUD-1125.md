# Result

## Status
completed

## Summary
Surveyed `EF-003`'s 10 DTC codes in `labs/comlab/registry/rules/ecu_fault.json:168-179`, matched every code to its local SAE J2012 REV. DEC2007 title in `labs/semantic/SAE.md`, probed `diagnose()` in `CL` and `OL_FAULT`, inventoried the corpus cases across `cases_petrol_v7.csv`, `EF-003.passes_cases`, and `corpus_curated.csv`, and proposed removing all 10 codes from `EF-003` with 3 follow-up `Proposed row:` blocks.

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| survey | `2026-12-25T23:58:16Z` | `2026-12-26T00:00:14Z` | `2.0` | `ABSENT` |

## Files changed
- `apps/wired/audit_tasks/surveys/T-AUD-1125_ef003_code_list.md` (CREATE)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1125.md` (CREATE)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1125.md` (CREATE)

## Commands executed
- Baseline: `git status --porcelain; git branch --show-current; git rev-parse --short HEAD` (`agy/T-AUD-1125`, `826d2f40`).
- Preconditions: `Test-Path` on `apps/wired/audit_tasks/surveys`, `apps/wired/v7/data/cases_petrol_v7.csv`, and `C:/4DApp/recheck/scratch/preauth/probe.py` (all `True`).
- P1 check: `Select-String -Path apps/wired/audit_tasks/PROGRESS.md -Pattern "T-AUD-1125"` and read `C:/4DApp/recheck/scratch/audit_20261224/REPORT.md`.
- Inline Python scans across `labs/`, `apps/`, `labs/comlab/registry/rules/*.json`, `apps/wired/v7/data/cases_petrol_v7.csv`, and `labs/comlab/registry/corpus_curated.csv`.
- Library query: `C:/4DApp/.venv-loop/Scripts/python.exe C:/4DApp/ops/lib_search.py query "SAE J2012 P0201 P0202 P0203 P0204 P0205 P0206"`.
- Inline `diagnose()` probe using `ui_payload` and `wired.composition` from `C:/4DApp/.agy/T-AUD-1125` (`registry.integration_shim.__file__` verified inside worktree).
- Prose check: `C:/4DApp/.venv/Scripts/python.exe C:/4DApp/.claude/skills/writing-simplified-technical-prose/checkers/ste_check.py apps/wired/audit_tasks/surveys/T-AUD-1125_ef003_code_list.md`.
- Final `### Verification ###` steps run in Git Bash from `C:/4DApp/.agy/T-AUD-1125` after writing all three files.

## Validation evidence
- All 10 codes in `EF-003` (`P0113`, `P0118`, `P0201`–`P0206`, `P0606`, `P0128`) resolve to local SAE J2012 titles in `labs/semantic/SAE.md`.
- Live `diagnose()` on the healthy `CL` base emits `EF-003` (`0.80`, `"Closed-loop fuel control off: fuel trims frozen"`) for all 9 non-`P0606` codes and `EF-004` (`0.95`) for `P0606`.
- Live `diagnose()` with both live and freeze-frame status set to `OL_FAULT` abstains (`OPTIMAL_HEALTH`, `0.00`) for `P0113`, `P0118`, `P0128`, and `P0201`; mixed `OL_FAULT`/`CL` still emits `EF-003` (`0.80`) via freeze-frame fallback at `integration_shim.py:517`.
- `### Verification ###` outputs: Step 1 `present`, Step 2 `4`, Step 3 `3`, Step 4 only the three files in `### Files to touch ###`.

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | `apps/wired/audit_tasks/surveys/T-AUD-1125_ef003_code_list.md` answers R2 questions 1–4 in `## Q1` through `## Q4`, with no `OPEN` items. |
| 2 | MET | Every count in the survey has its inline command beside it, reproduced directly from `ecu_fault.json`, `labs/comlab/registry/rules/*.json`, `cases_petrol_v7.csv`, and `corpus_curated.csv`. |
| 3 | MET | `git status --porcelain` shows only the three files named in `### Files to touch ###`; no commits run per `T-AUD-1125.go.txt`. |

## Decisions the task did not specify
- Ran all probe scripts inline via `python.exe -` instead of creating files in `C:/4DApp/recheck/scratch/1125/`, to obey `T-AUD-1125.go.txt` ("write nothing outside it").
- Proposed removing `P0606` from `EF-003` as well (`dtc_evidence: []`), because `EF-004` already gates directly on `P0606` (`ecu_fault.json:229-233`).
- Split the fix proposal by change type (1 row to clean `EF-003`, 1 row to add code-backed rules for the 9 removed codes, 1 row to realign corpus labels) because 10 codes are below the ~20-code slice threshold.
- Reported `cases_petrol_v7.csv`, `EF-003.passes_cases`, and `corpus_curated.csv` separately in Q3 because their sets differ and `corpus_curated.csv` has no `expected_fault_code` column.

## Pre-existing changes preserved
None (`git status --porcelain` was empty at baseline).

## Rollback
Delete the three untracked files created in `### Files to touch ###`. No tracked file was modified.

## Remaining risks or uncertainties
- `cases/cases_petrol_master_v5.csv` is absent from the clone, so the 23 synthetic `v7` rows citing it cannot be verified beyond their embedded fields.
- Whether `P0201`–`P0206` should live in `ignition_fault.json` or a new `injector_circuit` rule file is left for Cowork to decide when registering the second proposed row.
- `P0118`, `P0202`–`P0206` have zero corpus rows in `cases_petrol_v7.csv`.
