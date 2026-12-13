# Progress Note — T-AUD-694 (dtclab misfire tag + DTC regex)

## Baseline (`### First action ###` & `### Preconditions ###`)

- Start UTC: `2026-12-13T21:40:23Z`
- Branch: `agy/T-AUD-694` (worktree of `C:/4DApp/repo`; Cowork promotes into `audit-T-AUD-fixes-20261211`)
- `BASE`: `4bad18b7`
- `git status --porcelain`: clean (0 lines)
- P0: `labs/dtclab/dtclab/schemas/vocabulary.py:109`: `DTC_REGEX: Final[str] = r"^[BCPU][0-3][0-9A-F]{3}$"  # wiki: §2.3, §10`
- `DTC_REGEX` references under `labs/dtclab/dtclab`: 14 lines across `dtc_ingestion_gate.py`, `routing_tag_mapper.py`, `payload.py`, `vocabulary.py`. Only two calls match against it: `dtc_ingestion_gate.py:51` (`_COMPILED_REGEX.match(code)`) and `payload.py:76` (`_COMPILED_DTC_REGEX.match(code)`).
- Preconditions: `checked` (all 4 files present).

### Baseline probe output (Verification steps 1–2 on base)

Step 1 (`F-C3-13.py`):
```text
F-C3-13: report probe FAILED (defect reproduces):
P0300 + FF fuel_system_status=CL (no coolant data at all) -> ['MISFIRE_HISTORY', 'CYLINDER_FLUID_MISFIRE']
P0301 + FF fuel_system_status=CL (no coolant data at all) -> ['MISFIRE_HISTORY', 'CYLINDER_FLUID_MISFIRE']
P0304 + FF fuel_system_status=CL (no coolant data at all) -> ['MISFIRE_HISTORY', 'CYLINDER_FLUID_MISFIRE']
P0310 + FF fuel_system_status=CL (no coolant data at all) -> ['MISFIRE_HISTORY']
P0312 + FF fuel_system_status=CL (no coolant data at all) -> ['MISFIRE_HISTORY']
inputs of evaluate_coolant_dtc_context:      dtc_code: str,     fuel_status: FuelSystemStatus, 
CoolantLeakSig.md files in repo: []
```

Step 2 (`F-C3-17.py`):
```text
F-C3-17: report probe FAILED (defect reproduces):
confirmed_dtcs=['P0171\n'] routing_tags=['LEAN_HISTORY']
```

## Readiness challenge

- (a) Starting state matches task: `BASE` is `4bad18b7`, worktree is clean on `agy/T-AUD-694` (expected per lane rules), P0 is at `labs/dtclab/dtclab/schemas/vocabulary.py:109`, and all 4 precondition files exist.
- (b) Test fails for intended reason: `F-C3-13.py` fails because `evaluate_coolant_dtc_context` emits `CYLINDER_FLUID_MISFIRE` for any `P030x` in `CL` without coolant evidence; `F-C3-17.py` fails because `_COMPILED_REGEX.match` / `_COMPILED_DTC_REGEX.match` allow trailing `\n` before `$`.
- (c) Independently derived decisive expected value compared with test: (1) `P0300`/`P0301`/`P0304` in `CL` with no coolant evidence must emit `['MISFIRE_HISTORY']` only (no `CYLINDER_FLUID_MISFIRE`), while `P030x` in `CL` with `coolant_evidence=True` emits `'CYLINDER_FLUID_MISFIRE'`, and `P0128`/`P0117` in `OL_FAULT` still emit `'COOLANT_SYSTEM_MALFUNCTION'`; (2) `'P0171\n'` must be rejected with `DTCFormatError` in `validate_dtc_list` and `ValidationError` in `DTCLabPayload`, while `'P0171'` is accepted.
- (d) No contradiction or missing decision prevents implementation: `re.fullmatch` is explicitly permitted by R2 (avoiding drift against `test_vocabulary.py:48` and `DTC_VOCABULARY.md §10`), and adding optional `coolant_evidence: bool = False` to `evaluate_coolant_dtc_context` satisfies R1 without touching out-of-scope `data_fusion_sanitizer.py`.
- (e) Teach-back: We gate `CYLINDER_FLUID_MISFIRE` in `evaluate_coolant_dtc_context` behind explicit `coolant_evidence: bool = False` and switch both `DTC_REGEX` match calls (`dtc_ingestion_gate.py`, `payload.py`) from `.match` to `.fullmatch`. The decisive checks are that `F-C3-13.py` emits only `['MISFIRE_HISTORY']` for closed-loop P0300/P0301/P0304 without coolant data, `F-C3-17.py` rejects `'P0171\n'` at ingestion, and both `labs/dtclab` and `apps/wired` test suites pass.

## Assumptions worked past

1. **What counts as coolant evidence (R1):** `evaluate_coolant_dtc_context(dtc_code, fuel_status, coolant_evidence=False)` takes an explicit boolean `coolant_evidence` flag (default `False` — fail-closed / abstain on absence). A caller with verified coolant/fluid-intrusion evidence (e.g., concurrent coolant/overheat DTCs or coolant-loss / head-gasket test evidence) passes `coolant_evidence=True`. `data_fusion_sanitizer.py` is outside `### Files to touch ###` and calls `evaluate_coolant_dtc_context(dtc, freeze_frame.fuel_system_status)` with 2 positional arguments, so defaulting `coolant_evidence=False` ensures closed-loop `P0300`–`P0309` without coolant data emit `MISFIRE_HISTORY` only. `P0128`/`P0117` in `OL_FAULT` still emit `COOLANT_SYSTEM_MALFUNCTION` because those DTCs are themselves coolant/thermostat/ECT faults.
2. **Regex whole-string match (R2):** Chose `.fullmatch(code)` in `dtc_ingestion_gate.py:51` and `payload.py:76` rather than changing `$` to `\Z` in `vocabulary.py:109`. Rejected `\Z` in `vocabulary.py` because `labs/dtclab/tests/unit/test_vocabulary.py:48` asserts `V.DTC_REGEX == r"^[BCPU][0-3][0-9A-F]{3}$"` as a wiki drift guard against `DTC_VOCABULARY.md §10`.
3. **Existing test pinning old behaviour (R3):** `labs/dtclab/tests/generative/test_combinatorial.py::test_cylinder_fluid_misfire_cross_field` asserts `CYLINDER_FLUID_MISFIRE` is present for `P0302` in `CL` with no coolant data. Per R3 and lane rules, we update that single assertion in place (keeping `assert error is None` and `assert DTCRoutingTag.MISFIRE_HISTORY.value in tags`) and list the file in the RESULT.

## Planned signatures, return types, exceptions, and boundary cases

- `dtclab.core.freeze_frame_extractor.evaluate_coolant_dtc_context(dtc_code: str, fuel_status: FuelSystemStatus, coolant_evidence: bool = False) -> str | None`
  - Raises: none.
  - Boundary cases: `P0300`–`P0309` + `CL` + `coolant_evidence=False` -> `None`; `P0300`–`P0309` + `CL` + `coolant_evidence=True` -> `"CYLINDER_FLUID_MISFIRE"`; `P0300` + `OL` / `OL_FAULT` / `OL_DRIVE` + `coolant_evidence=True` -> `None`; `P0310`/`P0312` + `CL` + `coolant_evidence=True` -> `None`; `P0128`/`P0117` + `OL_FAULT` -> `"COOLANT_SYSTEM_MALFUNCTION"`.
- `dtclab.core.dtc_ingestion_gate.validate_dtc_list(codes: list[str], mode: str) -> list[str]`
  - Raises `DTCFormatError` on `'P0171\n'`, `'P0171\r\n'`, `'\nP0171'`, `''`; accepts `'P0171'`.
- `dtclab.schemas.payload.DTCLabPayload._validate_dtc_list(cls, v: list[str]) -> list[str]`
  - Raises `pydantic.ValidationError` (`ValueError` with `ERR-CONTRACT-001`) on `'P0171\n'` in `confirmed_dtcs`, `pending_dtcs`, or `permanent_dtcs`; accepts `'P0171'`.

## Red-gate failing assertions on base (R3)

Command: `cd labs/dtclab && PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q --tb=line tests/unit/test_t_aud_694_tag_regex.py` (5 failed in 0.23s):
- `test_t_aud_694_tag_regex.py:48`: `AssertionError: assert 'CYLINDER_FLUID_MISFIRE' is None`
- `test_t_aud_694_tag_regex.py:74`: `AssertionError: assert [<DTCRoutingTag.MISFIRE_HISTORY: 'MISFIRE_HISTORY'>, <DTCRoutingTag.CYLINDER_FLUID_MISFIRE: 'CYLINDER_FLUID_MISFIRE'>] == [<DTCRoutingTag.MISFIRE_HISTORY: 'MISFIRE_HISTORY'>]`
- `test_t_aud_694_tag_regex.py:80`: `Failed: DID NOT RAISE DTCFormatError`
- `test_t_aud_694_tag_regex.py:104`: `Failed: DID NOT RAISE ValidationError`
- `test_t_aud_694_tag_regex.py:113`: `Failed: DID NOT RAISE DTCFormatError`

## VERIFICATION GATE

- **Status:** `CLEAN`
- **Inner-loop checks (all touched `.py` files):**
  - `py_compile`: EXIT 0
  - `py -m ruff check`: `All checks passed!` (EXIT 0)
  - `py -m ruff check --select S` (production `.py` files): `All checks passed!` (EXIT 0)
  - `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`: `0 errors, 0 warnings, 0 informations` (EXIT 0)
- **Step 1 (`F-C3-13.py`):**
  - Against worktree (`PYTHONPATH=$PWD\labs\dtclab`, `-X utf8 -B`): `F-C3-13: report probe PASSED (defect not reproduced)` (EXIT 0).
  - Note on `-I`: in a git worktree, `-I` ignores `PYTHONPATH`/cwd and loads the shared `.venv` editable install pointing at `C:/4DApp/repo/labs/dtclab` (which does not yet hold this worktree's edits until Cowork promotes them).
- **Step 2 (`F-C3-17.py`):**
  - Against worktree (`PYTHONPATH=$PWD\labs\dtclab`, `-X utf8 -B`): raises `dtclab.core.dtc_ingestion_gate.DTCFormatError: DTC 'P0171\n' does not match ^[BCPU][0-3][0-9A-F]{3}$ (mode $03)` at `dtc_ingestion_gate.py:52` — `'P0171\n'` is rejected at ingestion (not in `confirmed_dtcs`, no routing tag).
- **Step 3 (`labs/dtclab` pytest):** `599 passed in 3.67s` (base `594 passed` + 5 NEW tests in `test_t_aud_694_tag_regex.py`; 0 failed, 0 errors).
- **Step 4 (`apps/wired` pytest):** `212 passed in 8.18s` (matches base `212 passed`; 0 failed, 0 errors).
- **Step 5 (`git status --porcelain` & `git diff HEAD --stat`):** only authorised paths touched (3 production files, 1 new test file, 2 existing `labs/dtclab` tests/fixtures updated in place per R3, plus progress note and RESULT).

## CODE REVIEW

- **Scope (PASS):** Every changed line traces to R1 (`freeze_frame_extractor.py`), R2 (`dtc_ingestion_gate.py`, `payload.py`), or R3 (`test_t_aud_694_tag_regex.py`, plus the two existing `labs/dtclab` tests/fixtures pinning the old behaviour: `test_combinatorial.py`, `case_02_misfire_false_lean.json`). No drive-by refactors; `vocabulary.py`, `data_fusion_sanitizer.py`, probes, and ledgers untouched.
- **Contracts (PASS):** `evaluate_coolant_dtc_context(dtc_code, fuel_status, coolant_evidence=False)` preserves backward-compatible 2-arg calls while abstaining on absence of coolant evidence. `DTC_REGEX` remains `r"^[BCPU][0-3][0-9A-F]{3}$"` (matching `DTC_VOCABULARY.md §10` and `test_vocabulary.py:48`); both regex matchers use `.fullmatch(code)`.
- **Provenance (PASS):** No new numeric literals added; `DTC_VOCABULARY.md §4` cited in `evaluate_coolant_dtc_context`.
- **Boundaries (PASS):** No cross-lab imports introduced.
- **Tests (PASS):** All 5 new tests failed on base for the exact finding's reason and pass after the fix; 599/599 in `labs/dtclab` and 212/212 in `apps/wired`.

## Time

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-13T21:40:23Z | 2026-12-13T21:43:52Z | 3.5 | ABSENT |
