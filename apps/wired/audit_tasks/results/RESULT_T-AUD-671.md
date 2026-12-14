# Result

## Status
completed

## Summary
Completed the read-only whole-program logic audit of COMLab core (`T-AUD-671`: 7 in-scope Python files, 1,681 lines, base SHA `8882c086`) against `audit/logic_20261213/CHARTER.md` (boundaries B4–B7, 7 defect classes) and COMLab wiki/config contracts.

- **Charter leads ruled:**
  - **L1 (`REJECTED`):** On `era1_005` UI path, `FaultAtlasRouter.route()` (`fault_atlas_router.py:536-538`) **does** trigger margin abstention (`abstained=True`, `abstain_reason="margin"`) while keeping `LC-001` via stable sort (`:418-420`) and strict `>` in `_rechoice_rule_id` (`:143`). Investigating L1 surfaced **D3** (`fault_atlas_router.py:425`), where symptom prior fails to re-choose even when a boosted runner-up strictly beats the winner.
  - **L2 (`CONFIRMED (D1)`):** `LabPipelineAggregator.abort_incomplete()` emits `severity_level="OPTIMAL_HEALTH"` on `FATAL_INCOMPLETE` runs (`lab_pipeline_aggregator.py:307`).
  - **L3 (`CONFIRMED (D2)`):** `enable_delta_v2`, `enable_vpwr_gate`, and `enable_fatal_gates` all default `False` (`lab_pipeline_aggregator.py:97-99`), leaving fatal gates, VPWR rail gating, and delta-v2 re-ranking dead on default production `diagnose()` calls.
- **Defects recorded:** 15 total (all 15 reproduced by deterministic probes `D1.py`–`D15.py`; 4 `HIGH`, 7 `MEDIUM`, 4 `LOW`), plus 4 out-of-scope leads attributed to `T-AUD-672`, `T-AUD-674`, `T-AUD-676`, and `T-AUD-778`.
- **Time:**

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-14T08:57:38Z | 2026-12-14T09:09:56Z | 12.3 | ABSENT |

## Files changed
- `audit/logic_20261213/areas/T-AUD-671.md` (CREATED)
- `audit/logic_20261213/probes/T-AUD-671/D1.py` through `D15.py` (CREATED, 15 files)
- `apps/wired/audit_tasks/progress_notes/T-AUD-671.md` (CREATED)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-671.md` (CREATED)
- Outside-worktree scratch file (authorised by Verification step 2): `C:/4DApp/recheck/scratch/T-AUD-671_red.md`

## Commands executed
- Baseline & preconditions: `git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD`, `C:/4DApp/.venv/Scripts/python.exe -X utf8 audit/logic_20261213/check_area.py T-AUD-671 --list` (7 files, 1,681 lines)
- Baseline red check: `C:/4DApp/.venv/Scripts/python.exe -X utf8 audit/logic_20261213/check_area.py T-AUD-671` (`ERROR no area file ...`, `exit=1`)
- Probe lint/compile: `py_compile`, `py -m ruff check`, `py -m ruff check --select S` on all 15 probes (`exit=0`)
- Verification step 1: `PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe -X utf8 audit/logic_20261213/check_area.py T-AUD-671`
- Verification step 2: red-demo scratch copy removing first `## Modules read` row, checked with `check_area.py T-AUD-671 --md C:/4DApp/recheck/scratch/T-AUD-671_red.md --no-probes`
- Verification step 3: `git diff HEAD --stat` and `git status --porcelain`

## Validation evidence
- **Step 1:** `OK area T-AUD-671: 7 modules read, 15 defects (15 reproduced, 0 unreproduced)` (`exit=0`).
- **Step 2:** `ERROR missing module labs/comlab/comlab/__init__.py` (`exit=1`).
- **Step 3:** `git diff HEAD --stat` empty; `git status --porcelain` contains only the task's `### Files to touch ###` paths.
- **Probe checks:** all 15 probes compile cleanly (`py_compile=0`), pass `ruff check` (`exit=0`) and `ruff check --select S` (`exit=0`), and each emits `REPRO D<n>` (`exit=0`).

## Criteria

| # | Status | Evidence |
|---|---|---|
| 1 | MET | Verification step 1 printed `OK area T-AUD-671: 7 modules read, 15 defects (15 reproduced, 0 unreproduced)` with `exit=0`. |
| 2 | MET | Verification step 2 printed `ERROR missing module labs/comlab/comlab/__init__.py` with `exit=1` on `C:/4DApp/recheck/scratch/T-AUD-671_red.md`. |
| 3 | MET | `## Leads` in `audit/logic_20261213/areas/T-AUD-671.md` rules L1 (`REJECTED` with `fault_atlas_router.py:536-538`, `:418-420`, `:143`), L2 (`CONFIRMED (D1)` at `lab_pipeline_aggregator.py:307`), and L3 (`CONFIRMED (D2)` at `lab_pipeline_aggregator.py:97-99`). |
| 4 | MET | `git diff HEAD --stat` is empty and `git status --porcelain` lists only the paths in `### Files to touch ###`. |

## Decisions the task did not specify
- Prepended worktree package roots (`labs/comlab`, `apps/wired`, `apps/ui`) to `sys.path` inside each probe via `Path(__file__).resolve().parents[4]` so every probe tests the worktree's code directly without requiring `PYTHONPATH`.
- Split unconsumed/dead-path findings into atomic single-location rows (`D11` dead Stage D `PowerLossAnalytics`, `D12` dead/aliased `HorizonContextInjector`, `D13` unconsumed `compensated_rich_result`, `D14` unread `cold_start_mode`, `D15` unread `_max_symptom_prior_weight`/`modifiers`/`_taxonomy_backbone`) so each can map cleanly to an independent fix or cleanup row after `T-AUD-679`.

## Pre-existing changes preserved
None (worktree started clean at `8882c086`).

## Rollback
No tracked files were modified and no commits were made (per agy lane rules). Rollback is removing the newly created untracked files under `audit/logic_20261213/areas/T-AUD-671.md`, `audit/logic_20261213/probes/T-AUD-671/`, `apps/wired/audit_tasks/progress_notes/T-AUD-671.md`, and `apps/wired/audit_tasks/results/RESULT_T-AUD-671.md`.

## Remaining risks or uncertainties
- `D7` and `D15` exercise `FaultAtlasRouter.route()` with controlled in-memory `RegistryV2Router` rule sets (per R3's direct-call allowance) to isolate router tie-break and modifier invariance independently of registry rule JSON tuning; both probes restore `registry.integration_shim` globals in `finally` blocks.
- `D1` (`severity_level="OPTIMAL_HEALTH"` on `FATAL_INCOMPLETE`) may require adding a dedicated aborted/unknown literal to `SeverityLit` in `labs/comlab/comlab/schemas/response.py` (owned by `T-AUD-778`) and a corresponding `apps/ui/ui_payload.py::severity_banner` entry when fixed.
