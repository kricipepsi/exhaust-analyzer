# T-AUD-670 progress note

## Readiness

(a) Starting state matches. First action: empty `git status --porcelain`; branch `agy/T-AUD-670` (expected per `T-AUD-670.go.txt` worktree lane); `BASE` = `a75d5ca2` (`git rev-parse --short=8 HEAD`); `audit/logic_20261213` is `absent`. Preconditions: `checked`, no `MISSING` line.
(b) Red state: `audit/logic_20261213/traces/*.json` and `audit/logic_20261213/CHARTER.md` do not exist yet, so `trace_e2e.py check` must fail with `ERROR` and exit 1 before `build` and charter authoring run (recorded under `## Log` once the script is written).
(c) Independent derivation on `a75d5ca2` via `apps/wired/v7/load_corpus.py::row_to_raw_inputs` -> `wired.composition.diagnose`:
  - P1 `era3_014` -> `NF-001` `no_fault` `0.93` (matches P1)
  - P2 `era1_005` -> `LC-001` `lean_condition` `1.0` (matches P2)
  - P3 `era1_002` -> `MF-001` `misfire` `1.0` (matches P3)
  - P4 7 stage boundaries B1..B7 (matches P4)
  UI widget path (`build_diagnose_payload` -> `diagnose`) gives the same three primary verdicts, with `era1_005` sibling order shifted (`MF-001`/`MF-002` boosted to `1.0` by `_csv_primary_symptom`), plus case fields with no UI widget (`coc_*`, `lambda_2500`, `obd.active_dtcs`) — all recorded under `## Trace deviations`.
(d) No contradiction or missing decision prevents implementation.
(e) Teach-back: build a deterministic end-to-end tracer (`audit/logic_20261213/trace_e2e.py`) with `build`/`check` modes capturing stages S1..S8 for `era3_014`, `era1_005`, `era1_002`, and author `audit/logic_20261213/CHARTER.md` with the data-flow map, B1..B7 invariants, trace deviations, seven defect classes, and per-area reading list for T-AUD-671..678. The decisive check is `trace_e2e.py check` printing the three `TRACE` lines plus `OK logic charter: 3 traces, 7 boundaries, <k> invariants` (exit 0) and failing with `ERROR boundary B4` (exit 1) when B4 rows are stripped from a charter copy.

## Assumptions worked past

- Worktree lane (`T-AUD-670.go.txt`): `trace_e2e.py` resolves `REPO_ROOT = Path(__file__).resolve().parents[2]` and prepends `apps/wired`, `apps/ui`, and the 7 `labs/<lab>` packages to `sys.path` so it imports the worktree packages when run here and `C:/4DApp/repo` packages after Cowork promotes it.
- Verification step 2 red demo: per the lane rule ("write nothing outside `C:\4DApp\.agy\T-AUD-670`"), the temporary B4-stripped red charter copy is written inside the worktree during Verification step 2 and deleted immediately afterward; `trace_e2e.py check --charter <path>` accepts any path including `C:/4DApp/recheck/scratch/charter670_red.md` when Cowork runs it.
- `check` mode prints the three `TRACE <case_id> stages=<n> verdict=<fault_code>` lines before checking diffs and charter invariants, matching Verification step 1 Expected ("three `TRACE` lines and `OK logic charter: ...`").
- Lab stdout (`FaultAtlasRouter` print lines) is captured/suppressed during `diagnose()` inside `trace_e2e.py` per R3 ("Lab log lines on stdout are not trace output").
- Volatile keys dropped per R3: `session_id`, `timestamp`, `submitted_at` (listed in `trace_e2e.py` header and stripped recursively before JSON serialization and comparison).
- S8 invokes all UI read helpers `app.py` calls from `apps/ui/ui_payload.py` (`abort_banner`, `severity_banner`, `routing_notices`, `basic_mode_notice`, `horizon_meaning`, `distinct_family_siblings`, `input_echo_rows`), recording `abort_banner` output both unconditionally (to exercise the helper on every trace per R1) and noting whether `degradation_mode == "FATAL_INCOMPLETE"`.

## Design & Signatures (`trace_e2e.py`)

- Approach chosen: monkeypatch S2..S7 callables on `wired.composition` inside a `try/finally` context manager (`_capture_composition_stages`), deep-copying mutable dicts (`vin_dna`) at call/return boundaries so in-place overrides in `_diagnose` do not mutate earlier stage snapshots.
- Approach rejected: using `apps/wired/wired/tracing.py` OpenTelemetry spans (explicitly out of scope per `### Out of scope ###`; also does not serialize stage inputs/outputs).
- Key functions:
  - `load_case_rows(csv_path: Path) -> dict[str, dict[str, str]]`
  - `case_to_widgets(raw: dict[str, Any], vin_dna_preview: dict[str, Any]) -> dict[str, Any]`
  - `strip_volatile(obj: Any) -> Any`
  - `trace_case(case_id: str, row: dict[str, str]) -> tuple[dict[str, Any], str]`
  - `diff_json(expected: Any, actual: Any, path: str = "$") -> list[str]`
  - `check_charter_boundaries(charter_path: Path) -> tuple[list[str], int]`
  - `cmd_build() -> int`, `cmd_check(charter_path: Path) -> int`, `main(argv: list[str] | None = None) -> int`
- Boundary cases handled: missing trace file or charter file -> `ERROR` + exit 1; missing `## Boundary invariants` section or empty invariant/enforced-by cell -> `ERROR boundary <Bn>` + exit 1; non-ASCII UTF-8 characters (`°`, `₂`, `—`, `λ`) preserved with `ensure_ascii=False` and UTF-8 LF output; patching always restored in `finally`.

## Log

- Red gate: ran `trace_e2e.py check` before `build` and before `CHARTER.md` existed -> printed three `TRACE` lines (`era3_014` `NF-001`, `era1_005` `LC-001`, `era1_002` `MF-001`), three `ERROR <case_id> $ (missing file ...)` lines, and `ERROR charter missing: ...CHARTER.md`, `exit=1`.
- Polish: muted INFO-level lab logging and stdout/stderr inside `diagnose()` (restored in `finally`) so lab logs never appear on trace stdout (R3).
- Built three deterministic trace JSON files (`era3_014.json` 35,738 B, `era1_005.json` 33,345 B, `era1_002.json` 33,132 B); confirmed zero UUIDs and zero timestamps anywhere in the trace JSONs.
- Measured production line counts per area `T-AUD-671..678` (tests/docs/wiki/graph/archive excluded) and authored `audit/logic_20261213/CHARTER.md` with all six R5 sections (30 boundary invariants across B1..B7, 11 trace deviations, 7 defect classes, reading list + leads).

## VERIFICATION GATE

| step | command | result |
|---|---|---|
| 1 | `PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe -X utf8 audit/logic_20261213/trace_e2e.py check` | `TRACE era3_014 stages=8 verdict=NF-001`, `TRACE era1_005 stages=8 verdict=LC-001`, `TRACE era1_002 stages=8 verdict=MF-001`, `OK logic charter: 3 traces, 7 boundaries, 30 invariants`, exit 0 |
| 2 | B4 rows stripped (`r'^\|\s*B4\b'`) to temporary worktree red copy (removed after run), `trace_e2e.py check --charter <red>` | `ERROR boundary B4`, exit 1 |
| 3 | `git diff HEAD` + `git status --porcelain` | `git diff HEAD` empty (no tracked file modified); `git status --porcelain` lists only this row's 7 new files (`audit/logic_20261213/` + note + RESULT) |

Previous decisive failure (missing trace files and missing `CHARTER.md` -> `ERROR` lines, exit 1) is gone.

## CODE REVIEW

- `py_compile`: exit 0 on `audit/logic_20261213/trace_e2e.py`.
- `py -m ruff check audit/logic_20261213/trace_e2e.py`: All checks passed (exit 0).
- `py -m ruff check --select S audit/logic_20261213/trace_e2e.py`: All checks passed (exit 0).
- `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe audit/logic_20261213/trace_e2e.py`: 0 errors, 0 warnings, 0 informations (exit 0).
- Scope (R6): read-only on engine, labs, UI, corpus, and ledgers; only the 7 authorized files in `### Files to touch ###` created inside the worktree. No `__pycache__` in `git status`.
- Not applicable (NOT RUN): anti-orphan (no new field/symbol added to `labs/` or `apps/`), `baseline.sh` and `isolation.py` (no lab/app code modified; not in this row's `### Verification ###`).
- Verdict: CLEAN.

## Time

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| precheck + build + charter + verify | 2026-12-14T08:27:35Z | 2026-12-14T08:35:43Z | 8.1 | ABSENT |
