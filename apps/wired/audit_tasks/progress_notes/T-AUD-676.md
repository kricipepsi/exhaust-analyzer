# T-AUD-676 progress note: logic audit, wired composition

## Readiness

- (a) Starting state matches. `git status --porcelain` shows only the parallel row T-AUD-674 (`apps/wired/audit_tasks/progress_notes/T-AUD-674.md`, `audit/logic_20261213/areas/T-AUD-674.md`, `audit/logic_20261213/probes/T-AUD-674/`). Branch `audit-T-AUD-fixes-20261211`. BASE = `5b2f3e45`. `check_area.py T-AUD-676 --list | wc -l` = 4; `wc -l` on the list = 998 lines (P1). P2 grep = 7. Preconditions print `checked` with no `MISSING`.
- (b) The gate fails for the intended reason: `check_area.py T-AUD-676` prints `ERROR no area file ...areas\T-AUD-676.md`, `exit=1`.
- (c) Independent expected value: the OK line must read `4 modules read`; the four files are `apps/wired/wired/{__init__,composition,run_case,tracing}.py` (998 lines, equal to P1).
- (d) No contradiction prevents the work. HEAD `5b2f3e45` is not the pinned `b2f3636c`, but `b2f3636c` is an ancestor and the in-scope files still total 998 lines (P1 holds).
- (e) Teach-back: I write `audit/logic_20261213/areas/T-AUD-676.md`, which records a full read of the 4 wired modules, rules leads L1..L3 and lists each defect with a probe in `probes/T-AUD-676/`. The decisive check is Verification step 1 printing `OK area T-AUD-676: 4 modules read, ...` with exit 0, and step 2 printing `ERROR missing module` with exit 1 on the red copy.

## Assumptions worked past

- HEAD differs from the pinned sha `b2f3636c`; P1 still holds on `5b2f3e45`, so I audit HEAD.
- L1 reachability: the live Streamlit widgets bound the gas fields to the same limits as `GasLabPayload` (`apps/ui/ui_payload.py:15-26`), so the raw exception needs a payload that `build_diagnose_payload` builds from out-of-widget values, or a direct call. I rate it MEDIUM (R4: reachable only past the widget bounds), not HIGH.
- Defect class for L1: class 5 (the S3 gate contract in charter B3 drifts from the lab and schema bounds that the labs enforce). Class 6 does not fit: the path raises, it does not invent success.
- Scratch scripts live in `C:/4DApp/recheck/scratch/T-AUD-676/` (outside the clone).

## Work

- Read CHARTER `## Data-flow map` S2..S7, `## Boundary invariants`, `## Defect classes`, then all 4 in-scope files in full. As reference only: `labs/gaslab/gaslab/{dna_view,contracts,rule_engine}.py`, `labs/dtclab/dtclab/core/routing_tag_mapper.py`, `labs/dtclab/dtclab/schemas/dna_view.py`, `labs/vinlab/vinlab/{models,decoder}.py`, `labs/comlab/comlab/schemas/ingestion.py` (`GasLabPayload`), `apps/ui/ui_payload.py::build_diagnose_payload`, and `apps/ui/app.py` widget bounds.
- Leads: L1 CONFIRMED (D1, D2). L2 REJECTED (no GASLab reader of the defaults). L3 REJECTED (DTCLab treats None/NONE/PARTIAL alike).
- Defects: D1 (5, MEDIUM), D2 (5, MEDIUM), D3 (4, LOW), D4 (4, LOW). Each has a probe that exits 0 with `REPRO`.
- Controls: D1 with `gas_hc=180` and D2 with `True` print `NOREPRO ... FULL_FUSION`, exit 1 (copies in `C:/4DApp/recheck/scratch/T-AUD-676/`). So the REPRO comes from the defect input.

## VERIFICATION GATE

| step | command | expected | observed |
|---|---|---|---|
| 1 | `check_area.py T-AUD-676` | `OK area T-AUD-676: 4 modules read, ...`, `exit=0` | `OK area T-AUD-676: 4 modules read, 4 defects (4 reproduced, 0 unreproduced)`, `exit=0` |
| 1 (red before) | same, before the area file existed | `exit=1` | `ERROR no area file ...`, `exit=1` |
| 2 | red copy with first `## Modules read` row removed, `--no-probes` | `ERROR missing module`, `exit=1` | `ERROR missing module apps/wired/wired/__init__.py`, `exit=1` |
| 3 | `git status --porcelain` | this row's files, plus files of a parallel row | `?? apps/wired/audit_tasks/progress_notes/T-AUD-675.md`, `?? audit/logic_20261213/probes/T-AUD-675/` (parallel row T-AUD-675, left alone), and this row's 3 paths |
| lint | `py -m ruff check` and `--select S` on the 4 probes | clean | `All checks passed!` (both) |
| types | `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on the 4 probes | 0 errors | `0 errors, 0 warnings, 0 informations` |

Verdict: CLEAN.

## CODE REVIEW

- Scope: only the probes, the area file, this note and the RESULT are new. No engine, lab, UI, corpus, charter, checker or ledger edit (R7). The `__pycache__` that `py_compile` wrote into the probe folder was my own artefact and I deleted it.
- Probes (R5): stdlib plus the app's own packages, with `apps/wired` and `apps/ui` put on `sys.path`. No file write, no network. Each runs in a few seconds from `C:/4DApp/repo`. Each prints `REPRO D<n> <observed> vs <expected>` with exit 0, or `NOREPRO D<n>` with exit 1. D3 patches `composition._derive_horizon` and restores it in a `finally` block.
- Locations: every `path:line` points to an in-scope file, and the checker confirms each line exists.
- HEAD moved during the session, from `5b2f3e45` to `28191cd8`, because the parallel T-AUD-674 and register-resync commits landed. `git diff 5b2f3e45 HEAD --stat -- apps/wired/wired` is empty, so the audited code is unchanged.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → finish line | 2026-12-14T11:00:03Z | 2026-12-14T11:05:25Z | 5.4 | ABSENT (no context meter available) |
