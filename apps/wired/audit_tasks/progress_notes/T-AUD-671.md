# Progress Note — T-AUD-671 (Logic Audit: COMLab core)

## Readiness challenge

- **(a) Starting state matches task:** Verified clean worktree (`git status --porcelain` empty), branch `agy/T-AUD-671` (expected on agy lane), base SHA `8882c086`, `check_area.py T-AUD-671 --list` prints 7 files totaling 1,681 lines (matches P1), CHARTER defines 7 defect classes (matches P2), and all 4 precondition files exist.
- **(b) Test fails for intended reason:** Running `audit/logic_20261213/check_area.py T-AUD-671` before any write exits `1` with `ERROR no area file C:\4DApp\.agy\T-AUD-671\audit\logic_20261213\areas\T-AUD-671.md`.
- **(c) Independently derived decisive expected value compared with test:** `check_area.py` checks that all 7 in-scope modules (`labs/comlab/comlab/__init__.py` and the 6 files under `labs/comlab/comlab/core/`) appear in `## Modules read`, every `## Defects` row has valid `class` (`1..7`), `file:line`, `severity`, and a probe exiting `0` with `REPRO D<n>` (or `UNREPRODUCED`), printing `OK area T-AUD-671: 7 modules read, <d> defects (<r> reproduced, <u> unreproduced)` and exiting `0`; removing the first `## Modules read` row from a scratch copy must produce `ERROR missing module` and exit `1`.
- **(d) No contradiction or missing decision prevents implementation:** None. Read-only audit; all 7 in-scope files, CHARTER sections (`## Data-flow map`, `## Boundary invariants` B4–B7, `## Defect classes`, `## Trace deviations`), COMLab wiki docs, and reference modules (`schemas/`, `registry/integration_shim.py`) were read in full or scoped as specified.
- **(e) Teach-back:** This task produces `audit/logic_20261213/areas/T-AUD-671.md` and one deterministic reproduction probe per confirmed defect under `audit/logic_20261213/probes/T-AUD-671/`, ruling charter leads L1–L3 and all reachable logic defects across the 7 COMLab core files without editing production code. Its decisive check is `check_area.py T-AUD-671` exiting `0` with `OK area T-AUD-671: 7 modules read, ...` alongside a red demo on a scratch copy exiting `1` with `ERROR missing module`.

## Assumptions worked past

- Per `.agy/T-AUD-671.go.txt`, worktree paths replace `C:/4DApp/repo/...`, branch is `agy/T-AUD-671`, no git commits are created by this session (Cowork promotes), and the red-demo scratch file is written to `C:/4DApp/recheck/scratch/T-AUD-671_red.md` (the one write authorised outside the worktree).
- Probes prepend the worktree's `labs/comlab`, `apps/wired`, and `apps/ui` to `sys.path` via `Path(__file__).resolve().parents[4]` so probes always exercise the worktree packages even when invoked without `PYTHONPATH`.

## VERIFICATION GATE

- **Verdict:** `CLEAN`
- **Step 1 (area checker + all 15 probes):**
  - Command: `PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe -X utf8 audit/logic_20261213/check_area.py T-AUD-671`
  - Output: `OK area T-AUD-671: 7 modules read, 15 defects (15 reproduced, 0 unreproduced)` (`exit=0`)
  - Previous decisive failure (missing area file `ERROR no area file ...`, `exit=1`) is absent.
- **Step 2 (red demo on scratch copy with first `## Modules read` row removed):**
  - Output: `ERROR missing module labs/comlab/comlab/__init__.py` (`exit=1`)
- **Step 3 (write-scope check):**
  - `git diff HEAD --stat`: empty (no tracked file edited; read-only audit preserved).
  - `git status --porcelain`: lists only `audit/logic_20261213/areas/T-AUD-671.md`, `audit/logic_20261213/probes/T-AUD-671/D1.py`..`D15.py`, `apps/wired/audit_tasks/progress_notes/T-AUD-671.md`, and `apps/wired/audit_tasks/results/RESULT_T-AUD-671.md`.
- **Probe lint & compile checks (15/15 probes):**
  - `py_compile`: `exit=0`
  - `py -m ruff check`: `All checks passed!` (`exit=0`)
  - `py -m ruff check --select S`: `All checks passed!` (`exit=0`)
- **Cross-links:** [[T-AUD-671]] · [[CHARTER]] · [[07_pipeline_stages]] · [[09_calibration_confidence]] · [[10_differential_and_symptom_prior]] · [[02_lab_input_contract]]

## CODE REVIEW

- **Scope (BLOCKING):** PASS — Read-only on the app; zero edits to `labs/`, `apps/wired/wired/`, `apps/ui/`, `CHARTER.md`, `check_area.py`, or any ledger. Every created file is inside `### Files to touch ###` (plus the authorised scratch copy `C:/4DApp/recheck/scratch/T-AUD-671_red.md`).
- **Contracts (BLOCKING):** PASS — Area file `audit/logic_20261213/areas/T-AUD-671.md` follows R6 section order verbatim (Header, `## Modules read`, `## Leads`, `## Defects`, `## Out-of-scope leads`); all 7 in-scope modules and all 3 leads (L1–L3) are ruled with exact `file:line` citations.
- **Provenance (BLOCKING):** PASS — Every defect cites its expected behaviour source (CHARTER invariant / defect class, COMLab wiki section, YAML config rationale, schema bound, or code docstring); no invented domain values.
- **Boundaries (BLOCKING):** PASS — No cross-lab edits; defects outside `labs/comlab/comlab/core/` are placed in `## Out-of-scope leads` with owning rows (`T-AUD-672`, `T-AUD-674`, `T-AUD-676`, `T-AUD-778`).
- **Tests / Probes:** PASS — All 15 probes use only stdlib and repo packages, write no files, open no network, run in < 1 s each, print `REPRO D<n> <observed> vs <expected>` with exit 0 on current code, and invert cleanly to `NOREPRO D<n>` (exit 1) when fixed.
- **Structural craft (WARNING):** Clean; all probes pass `ruff check` and `ruff check --select S`.

## Time

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-14T08:57:38Z | 2026-12-14T09:09:56Z | 12.3 | ABSENT |
