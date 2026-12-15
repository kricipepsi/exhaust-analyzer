# T-AUD-779 — Whole-Program Logic Audit: lab contract modules

## Readiness challenge
(a) Starting state matches the task: `git status --porcelain` prints nothing, branch `audit-T-AUD-fixes-20261211`, `BASE=00648c3c`, `check_area.py T-AUD-779 --list | wc -l` prints `15`, and `wc -l` on the list prints `1611 total` (P1). Preconditions print `checked` with no `MISSING` line. P2: `grep -c '^[1-7]\. \*\*' audit/logic_20261213/CHARTER.md` prints `7`.
(b) The test fails for the intended reason: `check_area.py T-AUD-779` prints `ERROR no area file C:\4DApp\repo\audit\logic_20261213\areas\T-AUD-779.md` and exits 1.
(c) Independent expected value: a field-by-field diff of the 5 producer/mirror model pairs and 22 enum pairs (scratch script `C:/4DApp/recheck/scratch/t779_diff.py`) shows all enum member sets equal. The diffs with a consumer effect are on `OBDLivePayload` (`control_module_voltage_v` default `14.0` against a mirror default `None`; `fuel_system_status` required against an Optional mirror). A UI payload with no voltage and no fuel status gives `control_module_voltage_v=14.0` and `fuel_system_status=CL` at the COMLab mirror (scratch `t779_exp.py`). The probes must print `REPRO` on that observation.
(d) No contradiction or missing decision prevents implementation. T-AUD-674 already filed the translator and validator defaults (its D1, D2) and handed the schema half (`labs/obdlab/obdlab/schemas/payload.py`) to this row; I file only the schema half here.
(e) Teach-back: the deliverable is `audit/logic_20261213/areas/T-AUD-779.md`, which lists the 15 contract modules read, rules lead L1, and lists each defect with a `file:line`, class, severity and a probe under `audit/logic_20261213/probes/T-AUD-779/`. The decisive check is Verification step 1 printing `OK area T-AUD-779: 15 modules read, ...` with exit 0, and step 2 printing `ERROR missing module` with exit 1.

## Assumptions worked past
- The tip sha in the area header is `BASE=00648c3c`. The task pinned P1 on `b2f3636c`; the P1 values (15 files, 1611 lines) are equal on `00648c3c`, so the scope is unchanged.
- Dead declarations (an enum or model with no reader) are class 4, LOW, per R4 ("dead code"). Each probe proves the absence of a reader by a read-only text scan of `labs/` and `apps/` `.py` files (tests excluded).
- The commit goes on the task branch `audit-T-AUD-fixes-20261211`, as the sibling rows did (Verification step 3: "or nothing after the lane commit").
- HEAD moved during the run from `00648c3c` to `f361b40d` (Cowork's T-AUD-775 commits). `git diff --stat 00648c3c HEAD` on the 15 in-scope files, the COMLab schemas, `apps/wired/wired`, `ui_payload.py`, the checker and the charter prints nothing, so every finding holds on the new HEAD. Criterion 4 is checked on the commit range of this row, because `git diff 00648c3c --stat` now also lists T-AUD-775 files that Cowork committed.
- A shared scan helper `_scan.py` was first written beside the probes and then inlined into D5-D7 and deleted: `### Files to touch ###` authorises only `D<n>.py` in the probe directory.

## Work
- Read the charter sections Data-flow map, Boundary invariants and Defect classes, then the 15 files in full, then the COMLab mirrors and the composition projections as reference (R1).
- Diffed the 5 producer/mirror model pairs and 22 enum pairs (scratch, `C:/4DApp/recheck/scratch/t779_diff.py`): all enum member sets are equal; the drift with an effect is in `OBDLivePayload` (D1, D2).
- Checked the OBD and gas bounds against the UI widget constants (`apps/ui/ui_payload.py:25-37`): equal.
- Cross-checked T-AUD-674: its D1/D2 own the translator and validator fills; its out-of-scope lead (`payload.py:44/100/106/109/112`) is answered here by D1 and D2.

## VERIFICATION GATE
- Step 1: `check_area.py T-AUD-779` printed `OK area T-AUD-779: 15 modules read, 7 defects (7 reproduced, 0 unreproduced)`, `exit=0`. The previous failure `ERROR no area file ...T-AUD-779.md` is gone.
- Step 2: the red copy printed `ERROR missing module labs/dnalab/dnalab/models.py`, `exit=1`.
- Step 3: `git status --porcelain` before the commit showed this row's 3 paths plus T-AUD-778's 3 paths (parallel row, left alone).
- Each probe run alone printed `REPRO D<n> ...` and exited 0 (D1-D7).
- Verdict: CLEAN.

## CODE REVIEW
- Scope: 7 new probe files, 1 area file, this note, the RESULT. No engine, lab, UI, corpus, charter, checker or ledger edit (R7).
- Probes: stdlib plus app packages; no file write (D1 patches `LabPipelineAggregator.process` in-process only), no network. `compile` OK on 7 files; `py -m ruff check` and `--select S`: All checks passed; `pyright` on the 7 files: 0 errors.
- Red-to-green: each probe prints `NOREPRO` and exits 1 when the defect is fixed (D1: mirror value not 14.0 and schema default not 14.0; D2: `None` accepted; D3: docstring corrected; D4-D7: a reader appears or the declaration goes).
- Every cited `file:line` was printed and checked (two citations corrected: `payload.py:44`, `composition.py:623-625`).
- Verdict: CLEAN.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to finish | 2026-12-14T11:28:22Z | 2026-12-14T11:36:18Z | 7 | ABSENT |
