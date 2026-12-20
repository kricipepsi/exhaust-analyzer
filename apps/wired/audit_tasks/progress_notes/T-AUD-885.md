# T-AUD-885 progress note

## Baseline

- UTC start: `2026-12-18T21:24:42Z`
- First action: `git status --porcelain` -> empty; `git branch --show-current` -> `agy/T-AUD-885` (expected per lane rules); `git rev-parse --short HEAD` -> `5c74edd1` (`BASE`).
- `PYTHONPATH` check: `comlab.__file__` -> `C:\4DApp\.agy\T-AUD-885\labs\comlab\comlab\__init__.py`; `wired.__file__` -> `C:\4DApp\.agy\T-AUD-885\apps\wired\wired\__init__.py`.
- Preconditions: `checked`, no `MISSING` line.
- Verification on `BASE` (`5c74edd1`):
  1. Probe `D2.py | cut -c1-9`: `REPRO D2 `
  2. `enable_fatal_gates: bool = False` counts: `apps/wired/wired/composition.py:1`, `labs/comlab/comlab/core/lab_pipeline_aggregator.py:1`
  3. `labs/comlab` pytest: `1326 passed, 5 skipped in 9.95s` (followed by `git restore labs/comlab/registry/docs/case_library.html`)
  4. `apps/wired` pytest: `322 passed in 40.37s`
  5. `apps/ui` pytest: `171 passed in 22.78s`
  6. `git status --porcelain`: empty

## Readiness

(a) Starting state matches the task: clean worktree on `agy/T-AUD-885` (lane-expected), `BASE` `5c74edd1`, all 7 precondition files present, and baseline Verification steps 1–6 match expected (`REPRO D2 `, `:1`/`:1`, 1326/5, 322, 171, clean).
(b) The new test (`test_t_aud_885_default_fatal_gates.py`) fails on `BASE` for the intended reason: `diagnose(load_case("INVALID_sample"))` defaults `enable_fatal_gates=False` so it returns `GAS_DOMINANT` instead of `FATAL_INCOMPLETE`, and `LabPipelineAggregator.__init__` default is `False` instead of `True`; `diagnose(load_case("MW-002"))` passes on `BASE`.
(c) Independently derived decisive expected value: `labs/comlab/wiki/07_pipeline_stages.md` §`STAGE_A` specifies that Stage A fatal gates abort before fault evaluation without a flag; setting `enable_fatal_gates: bool = True` in `composition.py::diagnose` and `lab_pipeline_aggregator.py::LabPipelineAggregator.__init__` causes `diagnose(load_case("INVALID_sample"))` to return `degradation_mode == "FATAL_INCOMPLETE"` and `fault_code == "ERR-ABORT-001"`, `D2.py` to print `NOREPRO D2 ...`, and the `False` default grep counts to drop from `1`/`1` to `0`/`0`.
(d) No contradiction or missing decision prevents implementation; lane rules in `T-AUD-885.go.txt` override commit/branch instructions cleanly (no `git commit` in this worktree; Cowork promotes).
(e) Teach-back: flip `enable_fatal_gates` default from `False` to `True` (and update the two default-off comments) in `diagnose` and `LabPipelineAggregator.__init__`, add `test_t_aud_885_default_fatal_gates.py`, and re-pin the four R3 tests that asserted the old default. Decisive checks: `D2.py` flips from `REPRO D2 ` to `NOREPRO D`, `enable_fatal_gates: bool = False` grep counts drop to `0`/`0`, new tests pass (after red-gate failure on `BASE`), and comlab (1326/5), wired (325), and ui (171) suites all pass.

## Assumptions worked past

- Lane rules (`T-AUD-885.go.txt`) prohibit `git commit`, `git push`, `git switch`, and `git checkout`. Instead of creating commits 1–3, all authorised file changes remain unstaged in the `agy/T-AUD-885` worktree for Cowork to promote, and `git restore` is used to revert `labs/comlab/registry/docs/case_library.html` after comlab pytest.
- R3 directs recording the four re-pinned tests as soft `SCOPE` findings; they are recorded in `T-AUD-885.blocker.json` (`stopped: false`, `blocks_first_edit: false`, validated `OK`) and listed below.

## Red gate (BASE, before the R1 edit)

Command: `pytest -p no:cacheprovider -v --tb=short tests/test_t_aud_885_default_fatal_gates.py` (from `apps/wired`, with `PYTHONPATH="$PWD/labs/comlab;$PWD/apps/wired"` and `PYTHONDONTWRITEBYTECODE=1`).
Result: `2 failed, 1 passed in 1.02s`.
- (a) `test_diagnose_invalid_sample_aborts_by_default`: `FAILED` — `AssertionError: assert 'GAS_DOMINANT' == 'FATAL_INCOMPLETE'`
- (b) `test_diagnose_normal_case_not_fatal_by_default`: `PASSED`
- (c) `test_aggregator_enable_fatal_gates_defaults_true`: `FAILED` — `AssertionError: assert False is True`

## Implementation

- **R1 Fix:**
  - `apps/wired/wired/composition.py`: changed `diagnose(..., enable_fatal_gates: bool = False)` to `True` and updated its docstring sentence from default-off to default-on.
  - `labs/comlab/comlab/core/lab_pipeline_aggregator.py`: changed `LabPipelineAggregator.__init__(..., enable_fatal_gates: bool = False)` to `True` (keeping `enable_delta_v2=False` and `enable_vpwr_gate=False`) and updated the `WHY:` comment above `if self._enable_fatal_gates:` to cite `wiki/07_pipeline_stages.md §STAGE_A`.
- **R2 Tests:**
  - Created `apps/wired/tests/test_t_aud_885_default_fatal_gates.py` covering (a) `diagnose(load_case("INVALID_sample"))` -> `FATAL_INCOMPLETE` / `ERR-ABORT-001`, (b) `diagnose(load_case("MW-002"))` != `FATAL_INCOMPLETE`, and (c) `inspect.signature(LabPipelineAggregator.__init__).parameters["enable_fatal_gates"].default is True`.
- **R3 Pins (4 soft SCOPE findings, recorded in `T-AUD-885.blocker.json`):**
  1. `labs/comlab/tests/unit/test_fatal_gate_wiring.py::test_fatal_gates_inert_when_off`: passed `enable_fatal_gates=False` to its three `LabPipelineAggregator()` calls.
  2. `labs/comlab/tests/unit/test_t_coma_17_gas_sample_reasons.py::test_invalid_sample_is_scored_at_low_certainty_with_reason`: passed `enable_fatal_gates=False`.
  3. `apps/wired/tests/test_tunable_reweight.py`: passed `enable_fatal_gates=False` to both `diagnose(raw_inputs)` calls (case `CSV-095` fails the sample gate; corpus data is T-AUD-1018's).
  4. `apps/wired/tests/test_fatal_gate.py::test_default_off_verdict_unchanged`: renamed to `test_default_on_verdict_unchanged`, compared default verdict against `enable_fatal_gates=True`, and updated its docstring.

## VERIFICATION GATE

Run from `C:\4DApp\.agy\T-AUD-885` with `PYTHONPATH="$PWD\labs\comlab;$PWD\apps\wired"`, `PYTHONDONTWRITEBYTECODE=1`, `$PY = C:/4DApp/.venv/Scripts/python.exe`:

1. Probe `D2.py | cut -c1-9`: `NOREPRO D` — PASS (base: `REPRO D2 `).
2. `enable_fatal_gates: bool = False` counts:
   - `apps/wired/wired/composition.py:0` — PASS (base: `:1`).
   - `labs/comlab/comlab/core/lab_pipeline_aggregator.py:0` — PASS (base: `:1`).
3. `labs/comlab` pytest: `1326 passed, 5 skipped in 10.07s` (followed by `git restore labs/comlab/registry/docs/case_library.html`) — PASS (base: `1326 passed, 5 skipped`).
4. `apps/wired` pytest: `325 passed in 38.96s` — PASS (base: `322 passed`; +3 new tests in `test_t_aud_885_default_fatal_gates.py`).
5. `apps/ui` pytest: `171 passed in 25.24s` — PASS (base: `171 passed`).
6. `git status --porcelain`: shows only the 6 modified authorised files and 3 untracked authorised files (`T-AUD-885.blocker.json`, `T-AUD-885.md`, `test_t_aud_885_default_fatal_gates.py`; plus `RESULT_T-AUD-885.md` written at finish) — PASS (no commits per lane rules).

Additional checks:
- `py_compile`: exit 0 on all 7 touched `.py` files.
- `ruff check`: `All checks passed!` on `composition.py`, `lab_pipeline_aggregator.py`, `test_t_aud_885_default_fatal_gates.py`, `test_fatal_gate_wiring.py`, `test_t_coma_17_gas_sample_reasons.py`, and `test_fatal_gate.py`. (`test_tunable_reweight.py` has 8 pre-existing `I001`/`W293` findings on untouched lines; left untouched per R3 scope.)
- `ruff check --select S` on production files (`composition.py`, `lab_pipeline_aggregator.py`): `All checks passed!`.
- `pyright`: 0 errors on all 5 test files and 0 errors on changed lines in `composition.py` and `lab_pipeline_aggregator.py` (8 pre-existing errors on untouched lines 283, 401, 758–768 of `composition.py` and line 342 of `lab_pipeline_aggregator.py`).
- `validate_blocker_record.py`: `OK apps\wired\audit_tasks\progress_notes\T-AUD-885.blocker.json (1 record(s), 0 failing)`.

Verdict: `CLEAN` (all in-scope gates passed; pre-existing lint/type noise is exclusively on untouched lines).

## CODE REVIEW

- **Scope:** Every modified line traces directly to R1, R2, or R3. `enable_delta_v2` and `enable_vpwr_gate` remain `False`. No explicit `enable_fatal_gates=` call site in `run_case.py`, `v7/run_suite.py`, or `fl_tasks/*` was changed. No probe or corpus file was edited. CLEAN.
- **Contracts:** No schema or payload field added or removed. Existing `# consumer: Stage-A fatal gates (ERR-ABORT-00x → FATAL_INCOMPLETE)` comment preserved on `enable_fatal_gates`. CLEAN.
- **Provenance:** No new numeric literal. Comment cites `wiki/07_pipeline_stages.md §STAGE_A`. CLEAN.
- **Boundaries:** No cross-lab Python import added in `labs/`. New test lives in `apps/wired/tests/`. CLEAN.
- **Tests:** Red-gated on `BASE` (a and c failed for intended reason, b passed); all 3 pass after R1. No network calls. CLEAN.

## Time

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| precheck + implement + verify | 2026-12-18T21:24:42Z | 2026-12-18T21:29:11Z | 4.5 | ABSENT |
