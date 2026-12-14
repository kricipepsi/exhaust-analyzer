# Result

## Status
completed

## Summary
Built the whole-program logic audit charter (`audit/logic_20261213/CHARTER.md`), the deterministic end-to-end tracer and verifier (`audit/logic_20261213/trace_e2e.py`), and the three stage-by-stage trace files (`era3_014.json`, `era1_005.json`, `era1_002.json`) capturing stages S1..S8 from the UI form (`build_diagnose_payload`) through `wired.composition.diagnose` and back through the UI read helpers in `apps/ui/ui_payload.py`.

All three pinned verdicts reproduce on both the corpus path and the UI widget path:
- P1 `era3_014` -> `NF-001` (`no_fault`, `0.93`)
- P2 `era1_005` -> `LC-001` (`lean_condition`, `1.0`) — with sibling order shifted by UI-synthesized `triage.csv_primary_symptom="running_rough"` (`MF-001`/`MF-002` boosted to `1.0`)
- P3 `era1_002` -> `MF-001` (`misfire`, `1.0`)

`CHARTER.md` documents the S1..S8 data-flow map (live consumer-verified fields only), 30 invariants across boundaries B1..B7 (including 6 `NOT ENFORCED` leads), 11 UI-vs-corpus trace deviations, the 7 defect classes, and the `T-AUD-671..678` reading list with production line counts measured on `a75d5ca2` and concrete leads observed during tracing (no app/lab/UI/corpus/ledger files were modified).

Time:

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| precheck + build + charter + verify | 2026-12-14T08:27:35Z | 2026-12-14T08:35:43Z | 8.1 | ABSENT |

## Files changed
- `audit/logic_20261213/trace_e2e.py` (created, 396 lines)
- `audit/logic_20261213/traces/era3_014.json` (created, 35,738 bytes, UTF-8, LF, sorted keys, indent 1)
- `audit/logic_20261213/traces/era1_005.json` (created, 33,345 bytes, UTF-8, LF, sorted keys, indent 1)
- `audit/logic_20261213/traces/era1_002.json` (created, 33,132 bytes, UTF-8, LF, sorted keys, indent 1)
- `audit/logic_20261213/CHARTER.md` (created, UTF-8, LF)
- `apps/wired/audit_tasks/progress_notes/T-AUD-670.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-670.md` (created)

## Commands executed
- First action + Preconditions + UTC start clock: empty `git status --porcelain`, branch `agy/T-AUD-670`, tip `a75d5ca2`, `audit/logic_20261213` `absent`, Preconditions `checked`.
- Independent derivation of P1..P3 via `v7.load_corpus.row_to_raw_inputs` -> `wired.composition.diagnose`, and UI comparison via `ui_payload.build_diagnose_payload` -> `diagnose`.
- Red gate: `PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe -X utf8 audit/logic_20261213/trace_e2e.py check` before `build` and before `CHARTER.md` existed -> exit 1 (`ERROR` on all 3 missing trace files + missing charter).
- Build: `PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe -X utf8 audit/logic_20261213/trace_e2e.py build` -> exit 0, 3 `TRACE` lines.
- Production line-count measurement across `T-AUD-671..678` (recorded verbatim in `CHARTER.md` `## Reading list`).
- Static checks: `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on `audit/logic_20261213/trace_e2e.py`.
- Verification steps 1, 2, and 3 (`git diff HEAD` + `git status --porcelain` per worktree lane rules).

## Validation evidence
- Verification step 1:
  - `TRACE era3_014 stages=8 verdict=NF-001`
  - `TRACE era1_005 stages=8 verdict=LC-001`
  - `TRACE era1_002 stages=8 verdict=MF-001`
  - `OK logic charter: 3 traces, 7 boundaries, 30 invariants` (exit 0)
- Verification step 2 (red demo with all `| B4 ...` rows stripped from a temporary worktree copy removed immediately after):
  - `ERROR boundary B4` (exit 1)
- Verification step 3:
  - `git diff HEAD` empty (no tracked file changed)
  - `git status --porcelain` shows only this task's 7 new files (`audit/logic_20261213/`, `apps/wired/audit_tasks/progress_notes/T-AUD-670.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-670.md`).
- Previous decisive failure (missing trace JSONs and missing `CHARTER.md` -> `ERROR` lines, exit 1) no longer occurs.
- `py_compile`: exit 0; `ruff check`: All checks passed; `ruff check --select S`: All checks passed; `pyright` (1.1.410): 0 errors, 0 warnings.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Verification step 1 printed the 3 `TRACE` lines matching P1..P3 (`NF-001`, `LC-001`, `MF-001`) and `OK logic charter: 3 traces, 7 boundaries, 30 invariants` (`k = 30 >= 7`, exit 0); all UI-vs-corpus field and sibling differences are recorded in `CHARTER.md` `## Trace deviations`. |
| 2 | MET | Verification step 2 printed `ERROR boundary B4` and exited 1 on a charter copy with the B4 rows removed. |
| 3 | MET | `git diff HEAD` is empty and `git status --porcelain` lists only the 7 paths in `### Files to touch ###` (no tracked files modified; Cowork commits on promotion per worktree lane rules). |

## Decisions the task did not specify
- `trace_e2e.py` resolves `REPO_ROOT` from `Path(__file__).resolve().parents[2]` and prepends `apps/wired`, `apps/ui`, and the 7 `labs/<lab>` packages to `sys.path`, ensuring it imports the active checkout both in this worktree and after promotion to `C:/4DApp/repo`.
- `check` mode prints the three `TRACE <case_id> stages=8 verdict=<fault_code>` lines alongside trace diff checks and charter checks so Verification step 1 matches its Expected output ("three `TRACE` lines and `OK logic charter: ...`").
- Lab INFO logging and stdout/stderr are suppressed inside `diagnose()` (restored in `finally`) so lab logs do not leak onto trace stdout (R3).
- Stage S8 invokes all UI read helpers `app.py` calls from `apps/ui/ui_payload.py` (`abort_banner`, `severity_banner`, `routing_notices`, `basic_mode_notice`, `horizon_meaning`, `distinct_family_siblings`, `input_echo_rows`), recording `abort_banner` output along with `abort_banner_displayed` (`degradation_mode == "FATAL_INCOMPLETE"`).
- Verification step 2 wrote its temporary B4-stripped red charter copy inside the worktree (`audit/logic_20261213/_charter670_red.tmp.md`) and deleted it immediately afterward to obey the lane rule ("write nothing outside `C:\4DApp\.agy\T-AUD-670`"); `trace_e2e.py check --charter <path>` accepts any external path such as `C:/4DApp/recheck/scratch/charter670_red.md`.
- Volatile keys stripped recursively before serialization/comparison: `session_id`, `submitted_at`, `timestamp` (verified zero UUIDs and zero ISO timestamps remain in all 3 trace files).

## Pre-existing changes preserved
No pre-existing tracked or untracked changes existed in the worktree (`git status --porcelain` was empty at First action).

## Rollback
Remove the 7 new untracked files (`audit/logic_20261213/`, `apps/wired/audit_tasks/progress_notes/T-AUD-670.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-670.md`). No tracked file was modified.

## Remaining risks or uncertainties
- `trace_e2e.py` patches private helper attributes (`_build_fallback_vin_dna`, `_derive_horizon`, `_build_metadata`, `_incomplete_input`, `_out_of_range_input`, `_run_gaslab`, `_run_obdlab`, `_run_dtclab`) on `wired.composition` per R3; if a future refactor renames any of them, `trace_e2e.py` must be updated in lockstep.
- `CHARTER.md` tip SHA (`a75d5ca2`) is provenance of the charter build and is not re-checked by `trace_e2e.py check` because promotion/subsequent commits advance `HEAD`.
