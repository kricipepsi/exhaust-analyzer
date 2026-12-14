# T-AUD-674 — Whole-Program Logic Audit: OBDLab (`labs/obdlab/obdlab/` without `schemas/`)

## Readiness challenge
(a) starting state matches task: branch `agy/T-AUD-674` (expected on agy lane), `git status --porcelain` empty, `BASE=8882c086`, `check_area.py T-AUD-674 --list` prints 12 files totaling 1,807 lines (matching P1), and all preconditions checked (`CHARTER.md`, `check_area.py`, `ui_payload.py`, `composition.py` present).
(b) test fails for intended reason: `check_area.py T-AUD-674` exits 1 with `ERROR no area file C:\4DApp\.agy\T-AUD-674\audit\logic_20261213\areas\T-AUD-674.md`.
(c) independently derived decisive expected value compared with test: `check_area.py` scope for `T-AUD-674` lists 12 `.py` files under `labs/obdlab/obdlab/` excluding `labs/obdlab/obdlab/schemas/`, totaling 1,807 lines (P1), and `CHARTER.md` defines 7 numbered defect classes (P2) plus 1 charter lead L1.
(d) no contradiction or missing decision prevents implementation: R1–R7, `CHARTER.md`, `check_area.py`, and `.go.txt` lane overrides fully specify the area report sections, probe contract (`REPRO D<n>` exit 0 / `NOREPRO D<n>` exit 1), and read-only scope.
(e) teach-back: Audit all 12 in-scope OBDLab Python modules in full against `CHARTER.md` (boundaries B2/B5, 7 defect classes, lead L1), documenting every module read, ruling L1, listing every reachable logic defect with a deterministic reproduction probe (or `UNREPRODUCED`), and routing schema/outside defects to `## Out-of-scope leads`. The decisive check is `check_area.py T-AUD-674` exiting 0 with `OK area T-AUD-674: 12 modules read, <d> defects (<r> reproduced, <u> unreproduced)` plus the red-demo check exiting 1 with `ERROR missing module`.

## Assumptions worked past
- Lane rule: working branch is `agy/T-AUD-674` rather than `audit-T-AUD-fixes-20261211`; no git commit, push, switch, or checkout is run, and Verification step 3 checks `git diff HEAD` / `git status --porcelain`.
- Lane rule: because the shared venv editable installs point at `C:/4DApp/repo`, probes will be verified both directly via `check_area.py` and with `PYTHONPATH` pointing at this worktree (`labs/obdlab`, `apps/wired`, `apps/ui`); since this is a read-only audit, worktree app code equals `HEAD`.

## Cowork note 2026-12-14 (lane to headless)
The agy run stopped on quota after it wrote the area file and probes D1-D17 in its worktree. Cowork copied those
files here unchanged (`check_area.py T-AUD-674` prints OK, 17 defects, 17 reproduced). Continue from here on branch
`audit-T-AUD-fixes-20261211`: re-check your work, finish the Verification, the RESULT and the commits.

## Headless session 2026-12-14 (continuation)

### Readiness challenge (this session)
(a) Starting state: branch `audit-T-AUD-fixes-20261211`, `BASE=5b2f3e45`, `--list` prints 12 (P1), preconditions print `checked`. `git status --porcelain` shows 3 untracked paths, all this row's (note, area file, probes dir). The task expected none. The Cowork note above explains them. In-scope code is unchanged since the agy base: `git diff --stat 8882c086 HEAD -- labs/obdlab apps/wired/wired/composition.py apps/ui/ui_payload.py audit/logic_20261213/check_area.py audit/logic_20261213/CHARTER.md` prints nothing.
(b) Test state: `check_area.py T-AUD-674` already prints `OK area T-AUD-674: 12 modules read, 17 defects (17 reproduced, 0 unreproduced)`, exit 0, because the copied area file exists. The red state (no area file) was recorded by the agy run in (b) above. It is not re-creatable without deleting this row's work.
(c) Independent check: I printed each cited `file:line` (40 lines) and each one holds the code the summary names. All 17 probes print `REPRO D<n>` and exit 0. P2 = 7 classes; the class numbers of D1-D17 fit the charter definitions.
(d) No contradiction blocks the work. Three summaries need precision: D2 (`labs/obdlab/docs/DLD_OBDLab.md:229` documents "default CL when absent", against wiki §9), D3 (wiki §6.7 documents the STUCK_RICH clamp for pinned > 0.90 V; the physical bound comes from `apps/ui/ui_payload.py:68-69`), D7 (`ve_engine.py:158` tags the 25 °C default as a design parameter, T-AUD-706).
(e) Teach-back: the deliverable is the area file that rules L1 and lists D1-D17 with a probe each, plus the note and the RESULT, committed on `audit-T-AUD-fixes-20261211`. The decisive check is Verification step 1 printing `OK area T-AUD-674: 12 modules read, 17 defects (17 reproduced, 0 unreproduced)` with exit 0, and step 2 printing `ERROR missing module` with exit 1.

### Assumptions worked past (this session)
- The untracked files at the start are this row's work, copied by Cowork. This is a stop (d) by the letter. Triage: SOFT, because the reviewer can compare them with the agy worktree. I continue and make no blocker JSON, because the Cowork note authorises the continuation.
- The header tip sha is updated to the current HEAD `5b2f3e45`, with the agy base `8882c086` named. The in-scope code is identical on both.
- No full re-audit of the 12 modules. The re-check covers every cited line, every probe, and the sources of the two HIGH rows.

### Work done this session
- Area file: tip sha set to `5b2f3e45` (first read named `8882c086`). D2, D3 and D7 summaries now name the conflicting design text (`DLD_OBDLab.md:229`, wiki §6.7 clamp, `ve_engine.py:158` T-AUD-706 tag). No row, class, severity or location changed.
- Probes D10-D17: `# noqa: E402` on the module-level `from obdlab` imports (the R5 `sys.path` insert must come first). Behaviour unchanged; all 17 still print `REPRO`.

## VERIFICATION GATE
| step | command | expected | observed |
|---|---|---|---|
| 1 | `check_area.py T-AUD-674` | `OK area T-AUD-674: 12 modules read, ...`, exit 0 | `OK area T-AUD-674: 12 modules read, 17 defects (17 reproduced, 0 unreproduced)`, `exit=0` |
| 2 | red demo, first `## Modules read` row removed, `--no-probes` | `ERROR missing module`, exit 1 | `ERROR missing module labs/obdlab/obdlab/__init__.py`, `exit=1` |
| 3 | `git status --porcelain` | this row's files only, plus parallel-row files | this row's 3 untracked paths; ` M` on 4 CSVs under `apps/wired/audit_tasks/codeaudit/` and `labaudit/` from another process (not in the baseline at 11:00Z; left alone) |
| probes | each `D<n>.py` run alone | `REPRO D<n>`, exit 0 | 17/17 `REPRO`, exit 0 |
| lint | `py -m ruff check`, `--select S`, pyright on 17 probes | clean | ruff `All checks passed!` (after noqa), S `All checks passed!`, pyright `0 errors` |
Verdict: CLEAN.

## CODE REVIEW
- Scope: writes are the area file, 17 probes, this note and the RESULT. No app, lab, charter or checker edit (R7).
- Probes: stdlib plus app packages; a scan for `open(...'w'`, `urllib`, `socket`, `requests` finds nothing. Each exits 0 on REPRO and 1 on NOREPRO (R5).
- Locations: all 40 cited `file:line` checked against HEAD.
- Residual: the re-check did not re-read the 12 modules end to end for new defects; the agy run did the full read.
Verdict: CLEAN.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| headless re-check, verification, result | 2026-12-14T11:00:03Z | 2026-12-14T11:03:22Z | 3.3 (command: python datetime diff) | ABSENT |
The agy phase is ABSENT: the agy run recorded no times.
