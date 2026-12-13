# Progress Note — T-AUD-716 (`comlab` router unknown state)

## Baseline (read-only)

- **Branch:** `agy/T-AUD-716` (worktree lane expected)
- **BASE:** `f4b8ee25`
- **git status --porcelain:** clean (empty)
- **P0:** `labs/comlab/comlab/core/symptom_router.py:38:def route_symptom(symptom_dna: Mapping[str, Any]) -> LabRoutingDirective:`
- **Preconditions:** `checked` (`labs/comlab/comlab/core/symptom_router.py` and `audit/recheck_20261213/probes_D2/F-D2-9.py` both exist)

### Verification step 1 on base (`F-D2-9.py`)
```
won_not_start -> LabRoutingDirective(suppress_gaslab=False, suppress_obd_live_pids=False, suppress_mode06_ui=False, cold_start_mode=False, reasons=())
docs won_not_start hits: 0
labs/comlab/comlab/schemas/ingestion.py:144: symptom_dna: dict | None = None  # lld: §3.2 — back-compat; new code reads top-level
labs/comlab/comlab/schemas/ingestion.py:534: symptom_dna: dict = Field(default_factory=dict)
RESULT: PARTLY: spelling fixed (docs hits=0); an unknown value routes nothing silently=True; symptom_dna is an untyped dict
```

### Verification step 2 on base (`pytest -p no:cacheprovider -q registry tests`)
```
1091 passed, 5 skipped in 11.33s
```
(`labs/comlab/registry/docs/case_library.html` restored with `git restore`.)

## Readiness challenge (before first edit)

- **(a) Starting state matches task:** YES — clean tree on `agy/T-AUD-716` (`BASE=f4b8ee25`), P0 at `labs/comlab/comlab/core/symptom_router.py:38`, preconditions `checked`, baseline probe shows `reasons=()` and `silently=True`.
- **(b) Test fails for intended reason:** YES (pre-edit verification) — `route_symptom({"environmental_conditions": {"engine_state": "won_not_start", "occurs_during": "always"}})` returns `reasons=()` with no WARNING logged, and `route_symptom({})` returns `reasons=()`.
- **(c) Independently derived decisive expected value compared with test:** Under R1, `engine_state` values outside `{"running", "cranking", "will_not_start"}` (mirroring `symptomlab/models.py::EngineState`) must keep all flags False, log a WARNING, and add `"unknown engine_state '<value>'"` (or `"unknown engine_state '<missing>'"` when absent) to `directive.reasons`.
- **(d) No contradiction or missing decision prevents implementation:** **STOP — HARD CONTRADICTION / SCOPE DEFECT.** See `## Blocked` below and sibling `T-AUD-716.blocker.json`.
- **(e) Teach-back:** `route_symptom` is supposed to emit a diagnostic reason string (`unknown engine_state '<value>'` / `'<missing>'`) and a WARNING log whenever `engine_state` is absent or unknown, verified by `F-D2-9.py` (`silently=False`) and the full `labs/comlab` pytest suite. Because `LabRoutingDirectiveOut.reasons` is a Pydantic v2 `list[LabRoutingDirectiveReason]` closed `StrEnum` and `response.py`/`vocabulary.py`/`lab_pipeline_aggregator.py` are outside `### Files to touch ###`, emitting that string breaks `LabPipelineAggregator.process()` in existing tests.

## Blocked

Stopped before first edit (`reached_first_edit: false`, `stopped: true`). Machine-readable record: `apps/wired/audit_tasks/progress_notes/T-AUD-716.blocker.json`.

### Finding 1 — `CONTRADICTION` (HARD, `blocks_first_edit: true`)

- **Anchor:** `apps/wired/audit_tasks/T-AUD-716_comlab_router_unknown_state_716(2).md:45` (R1) vs lines 81-85 (`### Files to touch ###`) and line 107 (Verification Step 2).
- **Task says (line 45):**
  > - **R1 Reason.** For an `engine_state` that is not one of the router's known values (absent included), `route_symptom` returns the same flags as today and adds one reason `unknown engine_state '<value>'` (absent: `'<missing>'`) to the directive's reasons, and logs it at WARNING. Known values are unchanged.
- **Tree says:**
  - `labs/comlab/comlab/schemas/vocabulary.py:617`: `reasons: tuple[LabRoutingDirectiveReason, ...] = ()` where `LabRoutingDirectiveReason` (lines 640-655) is a closed 6-member `StrEnum`.
  - `labs/comlab/comlab/schemas/response.py:64`: `class LabRoutingDirectiveOut(BaseModel)` defines `reasons: list[LabRoutingDirectiveReason] = Field(default_factory=list)`.
  - `labs/comlab/comlab/core/lab_pipeline_aggregator.py:468-504`: calls `directive = route_symptom(request.symptom_dna)`, copies `reasons_out: list[LabRoutingDirectiveReason] = list(directive.reasons)`, and constructs `LabRoutingDirectiveOut(..., reasons=reasons_out)`.
  - `labs/comlab/tests/e2e/test_pipeline_round_trip.py:47,61` (part of Verification Step 2 `registry tests`): calls `LabPipelineAggregator().process(request)` with `"symptom_dna": {}` (absent `engine_state`).
  - `### Files to touch ###` (lines 81-85) authorises only `labs/comlab/comlab/core/symptom_router.py` as a production file.
- **Settling command:**
  ```powershell
  C:/4DApp/.venv/Scripts/python.exe -c "from comlab.schemas.response import LabRoutingDirectiveOut; LabRoutingDirectiveOut(suppress_gaslab=False, suppress_obd_live_pids=False, suppress_mode06_ui=False, cold_start_mode=False, reasons=[\"unknown engine_state '<missing>'\"])"
  ```
- **Settling output:**
  ```
  pydantic_core._pydantic_core.ValidationError: 1 validation error for LabRoutingDirectiveOut
  reasons.0
    Input should be 'NON_STARTER_NO_EXHAUST', 'NON_RUNNING_NO_LIVE_PIDS', 'NON_RUNNING_MONITORS_NOT_READY', 'COLD_START_HYPOTHESIS', 'GAS_SAMPLE_INVALID' or 'GAS_SAMPLE_O2_SUSPECT' [type=enum, input_value="unknown engine_state '<missing>'", input_type=str]
  ```
- **Triage:** HARD. No implementation confined to `symptom_router.py` can satisfy both R1 and Verification Step 2 (and `pyright` on `symptom_router.py`). Resolving it requires an architect decision on the schema contract (`LabRoutingDirective.reasons` / `LabRoutingDirectiveOut.reasons` type vs enum member) and expanding `### Files to touch ###`.

## Round 2 (Correction 01 — B53 upheld, 2026-12-14)

### Baseline (Round 2, read-only)

- **Branch:** `agy/T-AUD-716` (worktree lane expected)
- **BASE:** `f4b8ee25`
- **git status --porcelain:** task file + authoring file patched by Cowork (`M apps/wired/audit_tasks/T-AUD-716_comlab_router_unknown_state_716(2).md`, `M apps/wired/audit_tasks/authoring/T-AUD-716.author.md`), plus Round 1 hand-back artefacts (`T-AUD-716.blocker.json`, `T-AUD-716.md`, `RESULT_T-AUD-716.md`). No production or test files modified.
- **P0:** `labs/comlab/comlab/core/symptom_router.py:38:def route_symptom(symptom_dna: Mapping[str, Any]) -> LabRoutingDirective:`
- **Preconditions:** `checked`

### Design & Boundary Cases (before first edit)

- **Target signatures:**
  - `LabRoutingDirectiveReason.UNKNOWN_ENGINE_STATE = "UNKNOWN_ENGINE_STATE"` (`labs/comlab/comlab/schemas/vocabulary.py`, StrEnum member, `# lld: §6.2 — consumer: symptom_router.route_symptom (T-AUD-716)`).
  - `route_symptom(symptom_dna: Mapping[str, Any]) -> LabRoutingDirective` (`labs/comlab/comlab/core/symptom_router.py`; no new raised exceptions; return type unchanged).
- **Known `engine_state` values (mirroring `symptomlab/models.py::EngineState` without cross-lab import):** `{"running", "cranking", "will_not_start"}`.
- **Boundary cases:**
  - Absent `environmental_conditions` (`{}`), `environmental_conditions: None`, absent `engine_state`, `engine_state: None`, `engine_state: ""` → all flags same as today, `LabRoutingDirectiveReason.UNKNOWN_ENGINE_STATE` appended to `reasons`, WARNING logged containing `unknown engine_state '<missing>'` (and preserving `engine_state missing` for existing log assertions).
  - Unknown string `engine_state` (e.g., `"won_not_start"`, `"parked"`) → all flags same as today, `LabRoutingDirectiveReason.UNKNOWN_ENGINE_STATE` appended to `reasons`, WARNING logged containing `unknown engine_state '<value>'`.
  - Unknown `engine_state` + `occurs_during == "cold_only"` → `cold_start_mode=True`, `reasons=(UNKNOWN_ENGINE_STATE, COLD_START_HYPOTHESIS)`, WARNING logged.
  - Known `engine_state` (`"running"`, `"cranking"`, `"will_not_start"`) → unchanged flags, unchanged reasons, no WARNING.
- **Chosen vs rejected approach:**
  - Chosen: check against the three known string constants (`_ENGINE_STATE_RUNNING`, `_ENGINE_STATE_NON_STARTER`, `_ENGINE_STATE_CRANKING`); append `LabRoutingDirectiveReason.UNKNOWN_ENGINE_STATE` and log WARNING with the raw value or `'<missing>'`.
  - Rejected: importing `EngineState` from `symptomlab` (violates lab isolation rule 5); putting raw value into `reasons` (closed StrEnum, ruled out by Correction 01).

### Readiness challenge (Round 2, before first edit)

- **(a) Starting state matches task:** YES — on `agy/T-AUD-716` (`BASE=f4b8ee25`), P0 at `labs/comlab/comlab/core/symptom_router.py:38`, preconditions `checked`, baseline probe shows `won_not_start -> ... reasons=()` and `silently=True`, baseline pytest `1091 passed, 5 skipped`.
- **(b) Test fails for intended reason:** YES (to be confirmed by running NEW `labs/comlab/tests/unit/test_t_aud_716_unknown_state.py` on base before any production edit).
- **(c) Independently derived decisive expected value compared with test:** For unknown/absent `engine_state`, `route_symptom` keeps flags identical to base, appends `LabRoutingDirectiveReason.UNKNOWN_ENGINE_STATE` to `directive.reasons`, and logs WARNING with `unknown engine_state '<value>'` (or `'<missing>'` when absent); `F-D2-9.py` computes `silent = not (suppress_...) and not d.reasons`, which becomes `False`.
- **(d) No contradiction or missing decision prevents implementation:** YES — Correction 01 resolves B53 cleanly: `LabRoutingDirectiveReason` in `vocabulary.py` and pinning tests in `test_symptom_router.py` are now authorised in `### Files to touch ###`, and `response.py` / `lab_pipeline_aggregator.py` already accept any `LabRoutingDirectiveReason` member.
- **(e) Teach-back:** We add `LabRoutingDirectiveReason.UNKNOWN_ENGINE_STATE` to `vocabulary.py` and update `route_symptom()` in `symptom_router.py` to emit that reason and log a WARNING (`unknown engine_state '<value>'` / `'<missing>'`) whenever `engine_state` is absent or not in `{"running", "cranking", "will_not_start"}`. The decisive checks are `F-D2-9.py` reporting `silently=False` with `UNKNOWN_ENGINE_STATE` in `reasons`, the new unit tests failing on base and passing after, and the full `labs/comlab` pytest suite (`registry tests`) passing.

### Assumptions worked past (Round 2)
- `test_missing_env` and `test_missing_engine_state` in `test_symptom_router.py` assert `"engine_state missing" in caplog.text`. Including both `unknown engine_state '<missing>'` and `engine_state missing` in the absent-state WARNING message satisfies R1 while keeping every other existing assertion in `test_symptom_router.py` untouched per R2.
- `F-D2-9.py` checks `not d.reasons` (`silently=False`) and prints `d` (which shows `LabRoutingDirectiveReason.UNKNOWN_ENGINE_STATE`); the raw unknown value goes to the WARNING log per R1 Correction 01 (not into `reasons`).

### Red gate (before production edits)

Ran NEW `labs/comlab/tests/unit/test_t_aud_716_unknown_state.py` against base (`f4b8ee25`): `8 failed in 0.41s`.
Failing assertion lines:
- `tests/unit/test_t_aud_716_unknown_state.py:33`: `AssertionError: assert 'UNKNOWN_ENGINE_STATE' in ()` (`test_misspelt_engine_state_adds_reason_and_logs_warning`)
- `tests/unit/test_t_aud_716_unknown_state.py:63`: `AssertionError: assert 'UNKNOWN_ENGINE_STATE' in ()` (`test_missing_engine_state_adds_reason_and_logs_warning[empty_dna|empty_env|absent_engine_state|empty_string_engine_state|none_engine_state]`)
- `tests/unit/test_t_aud_716_unknown_state.py:83`: `AssertionError: assert 'UNKNOWN_ENGINE_STATE' in (<LabRoutingDirectiveReason.COLD_START_HYPOTHESIS: 'COLD_START_HYPOTHESIS'>,)` (`test_unknown_engine_state_with_cold_only_keeps_cold_start_flag_and_reason`)
- `tests/unit/test_t_aud_716_unknown_state.py:94`: `AssertionError: assert 'UNKNOWN_ENGINE_STATE' in ()` (`test_unknown_engine_state_validates_in_response_schema`)

## VERIFICATION GATE

- **Verdict:** `CLEAN`
- **Step 1 (`F-D2-9.py`):**
  ```
  symptom_router: unknown engine_state 'won_not_start' — defaulting to neutral routing
  won_not_start -> LabRoutingDirective(suppress_gaslab=False, suppress_obd_live_pids=False, suppress_mode06_ui=False, cold_start_mode=False, reasons=(<LabRoutingDirectiveReason.UNKNOWN_ENGINE_STATE: 'UNKNOWN_ENGINE_STATE'>,))
  docs won_not_start hits: 0
  labs/comlab/comlab/schemas/ingestion.py:144: symptom_dna: dict | None = None  # lld: §3.2 — back-compat; new code reads top-level
  labs/comlab/comlab/schemas/ingestion.py:534: symptom_dna: dict = Field(default_factory=dict)
  RESULT: PARTLY: spelling fixed (docs hits=0); an unknown value routes nothing silently=False; symptom_dna is an untyped dict
  ```
- **Step 2 (`labs/comlab` pytest `registry tests`):** `1099 passed, 5 skipped in 9.69s` (base `1091 passed, 5 skipped` + 8 NEW tests; `labs/comlab/registry/docs/case_library.html` restored with `git restore`).
- **Step 3 (`git status --porcelain` & `git diff HEAD --stat`):** only authorised files of `### Files to touch ###` modified/created, plus pre-existing Cowork Correction 01 patches (`apps/wired/audit_tasks/T-AUD-716_comlab_router_unknown_state_716(2).md`, `apps/wired/audit_tasks/authoring/T-AUD-716.author.md`) and Round 1 `apps/wired/audit_tasks/progress_notes/T-AUD-716.blocker.json` preserved untouched.
- **Static checks (4 touched `.py` files):**
  - `py_compile`: `OK`
  - `py -m ruff check`: `All checks passed!`
  - `py -m ruff check --select S` (production files): `All checks passed!`
  - `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`: `0 errors, 0 warnings, 0 informations`
- **Anti-orphan (`UNKNOWN_ENGINE_STATE`):** read/emitted in `labs/comlab/comlab/core/symptom_router.py:96` and asserted in `test_symptom_router.py` and `test_t_aud_716_unknown_state.py`.

## CODE REVIEW

- **1. Scope (BLOCKING):** PASS — only `vocabulary.py` (+1 enum member), `symptom_router.py` (known-state check, `UNKNOWN_ENGINE_STATE` reason, WARNING log), `test_symptom_router.py` (3 pinning tests updated in place), and `test_t_aud_716_unknown_state.py` (8 new tests) were touched. No out-of-scope files or drive-by refactors.
- **2. Contracts (BLOCKING):** PASS — `LabRoutingDirectiveReason.UNKNOWN_ENGINE_STATE` carries `# lld: §6.2 — consumer: symptom_router.route_symptom (T-AUD-716)` and validates cleanly in `LabRoutingDirectiveOut.reasons` without modifying `response.py` or `lab_pipeline_aggregator.py`.
- **3. Provenance (BLOCKING):** PASS — no new numeric literals introduced.
- **4. Boundaries (BLOCKING):** PASS — no cross-lab imports; `"running"`, `"cranking"`, `"will_not_start"` mirrored locally in `symptom_router.py`.
- **5. Tests:** PASS — pure unit tests, no network, all 8 new tests failed on base and pass after; all 3 updated pinning tests keep every other assertion intact.
- **6. Structural craft (WARNING):** PASS — clean, minimal diff; no mutable memo or side effects.

## Time

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| precheck | `2026-12-13T23:13:45Z` | `2026-12-13T23:15:28Z` | `1.7` | `ABSENT` |
| round2-impl | `2026-12-13T23:21:43Z` | `2026-12-13T23:23:53Z` | `2.2` | `ABSENT` |
