# T-AUD-672 Progress Note — Logic Audit: COMLab Registry Shim

## Baseline
- **Start (UTC):** `2026-12-14T10:06:02Z`
- **Branch:** `agy/T-AUD-672` (agy worktree lane; Cowork promotes into `audit-T-AUD-fixes-20261211`)
- **BASE SHA:** `8882c086` (`git rev-parse --short=8 HEAD`)
- **Initial `git status --porcelain`:** clean (empty)
- **P1 check (`check_area.py T-AUD-672 --list`):** 4 files, 1,880 lines (`labs/comlab/registry/__init__.py` 40, `labs/comlab/registry/integration_shim.py` 1,719, `labs/comlab/registry/shim/__init__.py` 17, `labs/comlab/registry/shim/payload_mirrors.py` 104). Matches pinned value `4 files, 1880 lines`.
- **P2 check (`CHARTER.md` defect classes):** `7`. Matches pinned value `7`.
- **Preconditions:** `CHARTER.md`, `check_area.py`, `apps/ui/ui_payload.py`, `apps/wired/wired/composition.py` all present (`checked`).

## Readiness challenge
- **(a) Starting state matches task:** Verified clean worktree on `agy/T-AUD-672` at `8882c086`; `check_area.py T-AUD-672 --list` prints the exact 4 in-scope files totaling 1,880 lines (P1) and `CHARTER.md` lists 7 defect classes (P2); all four preconditions exist.
- **(b) Test fails for intended reason:** Running `audit/logic_20261213/check_area.py T-AUD-672` before creating the area file exits `1` with `ERROR no area file C:\4DApp\.agy\T-AUD-672\audit\logic_20261213\areas\T-AUD-672.md`.
- **(c) Independently derived decisive expected value compared with test:** `check_area.py` checks all 4 in-scope modules in `## Modules read`, validates every `## Defects` row (`D<n>`, class `1-7`, valid `file:line`, severity `HIGH|MEDIUM|LOW`, repro path or `UNREPRODUCED`), and runs every probe expecting exit `0` and a stdout line starting `REPRO D<n>`, then prints `OK area T-AUD-672: 4 modules read, <d> defects (<r> reproduced, <u> unreproduced)` and exits `0`.
- **(d) No contradiction or missing decision prevents implementation:** No contradictions across task spec, `C:/4DApp/AGENTS.md`, `CHARTER.md`, and `T-AUD-672.go.txt` lane overrides; read-only audit with write scope restricted to the area file, probes directory, progress note, RESULT file, and the Verification step 2 red copy under `C:/4DApp/recheck/scratch/`.
- **(e) Teach-back:** Produce `audit/logic_20261213/areas/T-AUD-672.md` recording a full read of all 4 registry-shim modules, ruling charter lead L1, and listing every logic defect with exact `file:line`, class, severity, and a self-contained reproduction probe under `audit/logic_20261213/probes/T-AUD-672/D<n>.py`. The decisive check is `check_area.py T-AUD-672` printing `OK area T-AUD-672: 4 modules read, <d> defects (<r> reproduced, <u> unreproduced)` with exit `0`, paired with the red-demo copy failing with `ERROR missing module` and exit `1`.

## Assumptions worked past
- **Agy lane overrides:** Applied `C:/4DApp/.agy/T-AUD-672.go.txt` overrides (worktree branch `agy/T-AUD-672`, no git commits/branch switches, `git diff HEAD` + `git status --porcelain` in place of `git diff $BASE`, and skipping the RESULT git branch/log paste).
- **Probes `sys.path` resolution:** Each probe prepends its own checkout's `labs/comlab`, `apps/wired`, and `apps/ui` directories to `sys.path` (derived from `Path(__file__).resolve().parents[4]`) so it exercises the checkout it lives in rather than any editable install pointing elsewhere, without writing files or opening network connections.

## Audit summary
- Full read completed for all 4 in-scope files (`labs/comlab/registry/__init__.py` 40 lines, `labs/comlab/registry/integration_shim.py` 1,719 lines, `labs/comlab/registry/shim/__init__.py` 17 lines, `labs/comlab/registry/shim/payload_mirrors.py` 104 lines; total 1,880 lines).
- Charter lead **L1** ruled `CONFIRMED (D1)` at `labs/comlab/registry/integration_shim.py:906` (with `_build_observation` at `:629` and `_score_rule` at `:1080`).
- **15 defects** documented in [[T-AUD-672]] (`audit/logic_20261213/areas/T-AUD-672.md`): 11 `HIGH` (D1–D11), 3 `MEDIUM` (D12, D14, D15), 1 `LOW` (D13); all 15 reproduced by standalone probes `audit/logic_20261213/probes/T-AUD-672/D1.py`..`D15.py`.
- **4 out-of-scope leads** logged with exact `path:line` and owning rows (`T-AUD-775`, `T-AUD-776`, `T-AUD-778`).

## VERIFICATION GATE
- **Step 1 (`check_area.py T-AUD-672`):**
  - Command: `PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe -X utf8 audit/logic_20261213/check_area.py T-AUD-672`
  - Output: `OK area T-AUD-672: 4 modules read, 15 defects (15 reproduced, 0 unreproduced)` | `exit=0`
- **Step 2 (Red demo — first `## Modules read` row removed to `C:/4DApp/recheck/scratch/T-AUD-672_red.md`):**
  - Command: `PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe -X utf8 audit/logic_20261213/check_area.py T-AUD-672 --md C:/4DApp/recheck/scratch/T-AUD-672_red.md --no-probes`
  - Output: `ERROR missing module labs/comlab/registry/__init__.py` | `exit=1`
- **Step 3 (`git status --porcelain` & `git diff HEAD --stat`):**
  - Untracked paths strictly inside `### Files to touch ###` (`apps/wired/audit_tasks/progress_notes/T-AUD-672.md`, `audit/logic_20261213/areas/T-AUD-672.md`, `audit/logic_20261213/probes/T-AUD-672/D1.py`..`D15.py`, plus `apps/wired/audit_tasks/results/RESULT_T-AUD-672.md`).
  - `git diff HEAD --stat`: empty (zero tracked files edited; read-only on engine, labs, UI, charter, checker, and ledgers).
- **Static checks on probes (`D1.py`..`D15.py`):**
  - `py_compile`: `exit=0`
  - `py -m ruff check audit/logic_20261213/probes/T-AUD-672`: `All checks passed!`, `exit=0`
  - `py -m ruff check --select S audit/logic_20261213/probes/T-AUD-672`: `All checks passed!`, `exit=0`
  - `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe audit/logic_20261213/probes/T-AUD-672`: `0 errors, 0 warnings, 0 informations`, `exit=0`
- **Verdict:** `CLEAN`

## CODE REVIEW
1. **Scope (BLOCKING):** PASS — Read-only audit; zero edits to `labs/`, `apps/wired/wired/`, `apps/ui/`, `CHARTER.md`, `check_area.py`, or any ledger. Only the 4 authorised paths (`areas/T-AUD-672.md`, `probes/T-AUD-672/D1..D15.py`, progress note, RESULT) plus the Step 2 scratch red copy (`C:/4DApp/recheck/scratch/T-AUD-672_red.md`) were written.
2. **Contracts (BLOCKING):** PASS — Area file matches R6 section order and table schema (`check_area.py` OK); every defect cites an expected behaviour and repo source (R3); every probe prints `REPRO D<n> <observed> vs <expected>` with exit `0` when reproduced and `NOREPRO D<n>` with exit `1` when fixed (R5).
3. **Provenance (BLOCKING):** PASS — No invented domain numbers; every threshold cited (`75 °C`, `0.75`, `0.80`, `-15 %`, etc.) traces to existing code, wiki, or charter invariants.
4. **Boundaries (BLOCKING):** PASS — No cross-lab imports added to any lab; probes live under `audit/logic_20261213/probes/T-AUD-672/` and perform no file writes or network I/O.
5. **Tests:** PASS — All 15 probes run offline in seconds via `check_area.py` and pass `py_compile`, `ruff`, `ruff --select S`, and `pyright`.
6. **Structural craft (WARNING):** Clean, minimal probes with deterministic inputs; no warnings.

## Time

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-14T10:06:02Z | 2026-12-14T10:18:04Z | 12.0 | ABSENT |
