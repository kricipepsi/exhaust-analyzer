# Progress Note — T-AUD-752

## Readiness challenge

- **(a) Starting state matches task:** Yes. Worktree `C:/4DApp/.agy/T-AUD-752` on branch `agy/T-AUD-752` (expected per lane override in `T-AUD-752.go.txt`), `BASE = 19ad7f47`, `git status --porcelain` clean, all 6 precondition files present (`checked`).
- **(b) Test fails for intended reason:** Yes. Baseline `F-D2-19.py` prints 6 stale-figure lines (`Python 3.10`, `120 rule rows`, `~120 rows`, two `repo-root registry/` lines, `6 derived symptom`) before `REG-V2 rules: 84 | derived ff_ flags in code: 7 | registry/ at repo root: False`. Baseline `F-D2-20.py` prints 8 superseded statements (`PARTLY: 8 superseded statements remain`).
- **(c) Independently derived decisive expected value compared with test:** Verified directly from code and config: `labs/comlab/pyproject.toml:55` pins `pythonVersion = "3.14"` (`requires-python = ">=3.11"` at line 10); `labs/comlab/registry/rules/*.json` contains 84 rules; `labs/comlab/registry/` is the registry path (`registry/` at repo root is `False`); `labs/comlab/comlab/schemas/ingestion.py` defines 7 `ff_*` flags; all 8 F-D2-20 statements checked against current code (`fault_atlas_router.py:307-329,544`, `response.py:26,54-64,76,104,142`, `ingestion.py:537`, `lab_pipeline_aggregator.py:122-124,135-146,246,282,329,498,527`, `vocabulary.py:566-578`, `labs/comlab/tests/fixtures/`).
- **(d) No contradiction or missing decision prevents implementation:** Confirmed. All 4 doc files to modify are authorised by `### Files to touch ###`; `labs/comlab/docs/Vocabulary/DTC_VOCABULARY.md` has 0 probe hits and will not be touched.
- **(e) Teach-back:** Update the COMLab design docs (`COMLab_DLD.md`, `COMLab_HLD.md`, `COMLab_LLD.md`, `ADR-0002_no_cross_lab_python_imports.md`) so every figure matches BASE measurements (`Python 3.14`, `84` REG-V2 rules, `labs/comlab/registry/`, `7` derived `ff_` flags) and every superseded statement flagged by `F-D2-20.py` reflects the current codebase. Decisive checks: `F-D2-19.py` prints no document lines before `REG-V2 rules:`, `F-D2-20.py` prints `PARTLY: 0 superseded statements remain`, and `git diff HEAD --stat` lists only authorised `.md` paths.

### Assumptions worked past

- `labs/comlab/pyproject.toml` lists `requires-python = ">=3.11"` (line 10) and `[tool.pyright] pythonVersion = "3.14"` (line 55). Per `### Goal ###` ("Python 3.14") and R1, `COMLab_DLD.md:145` is updated to `Python 3.14`.

## Baseline (BASE = `19ad7f47`)

### Step 1 (`F-D2-19.py`)

```text
labs/comlab/docs/COMLab_DLD.md:145: - Python 3.10 with `pydantic v2` and `orjson`.
labs/comlab/docs/COMLab_DLD.md:166: | Fault-atlas walk (Stage B) | §4.2 | 60 ms | Up to 120 rule rows × ≤ 5 operator clauses each |
labs/comlab/docs/COMLab_DLD.md:364: **not** safe in production: rule-row logging at ~120 rows per session
labs/comlab/docs/COMLab_HLD.md:696: `route()`), a one-way dependency on the repo-root `registry/`, not a cross-lab
labs/comlab/docs/adr/ADR-0002_no_cross_lab_python_imports.md:17: (`fault_atlas_router.py`), a one-way dependency on the repo-root `registry/`

labs/comlab/docs/COMLab_LLD.md:379: The `FreezeFrameRecord` (12 mandatory + 7 optional PIDs + 6 derived symptom
REG-V2 rules: 84 | derived ff_ flags in code: 7 | registry/ at repo root: False
RESULT: PARTLY: the 2.78 MB and 19-tag figures are fixed; ~120 rows, Python 3.10, repo-root registry/ and 6 derived flags remain
```

### Step 2 (`F-D2-20.py`)

```text
labs/comlab/docs/COMLab_HLD.md:342: from Stage B step 8, attach a slim `{fault_id, fault_name,
labs/comlab/docs/COMLab_HLD.md:419: | `differential_siblings` | list[fault_id] (0..5) | `fault_atlas_router` Stage B step 8 + `response.diagnostic_verdict.differential_siblings
labs/comlab/docs/COMLab_HLD.md:440: 1. **Runtime top-3** (Stage B step 8). These are the next-highest
labs/comlab/docs/COMLab_HLD.md:564: it does not appear in the inbound or outbound JSON.
labs/comlab/docs/COMLab_HLD.md:769: | `orchestrator_skg_map.json` JSON shape | **Kept in spirit** as `fault_atlas_kg.json`. | Renamed to "KG" honestly; same on-disk pattern. |
labs/comlab/docs/COMLab_HLD.md:771: | `user_input_echo_audit` block | **Rejected from COMLab's contract.** | No consumer in COMLab analytics or routing. UI layer's responsibili
labs/comlab/docs/COMLab_LLD.md:723: """FULL_FUSION | GAS_DOMINANT — per HLD §4.1 step 5."""
labs/comlab/docs/COMLab_LLD.md:1202: │   ├── vehicle_dna_ford_mustang_2017.json    (HORIZON_MODERN, EURO_6, GDI, WB AFR)
fault_atlas_kg.py (alias-map host) exists: False
RESULT: PARTLY: 8 superseded statements remain (HLD, LLD); OBD 2010-2020, the SAI gate, the S4 mirror note and the alias map are gone
```

## Code Verification (R1 & R2)

### R1 Figures (F-D2-19)

| Document & Line | Old value | New value | Source verified at BASE |
|---|---|---|---|
| `labs/comlab/docs/COMLab_DLD.md:145` | `Python 3.10` | `Python 3.14` | `labs/comlab/pyproject.toml:55` (`[tool.pyright] pythonVersion = "3.14"`; `requires-python = ">=3.11"` at line 10) |
| `labs/comlab/docs/COMLab_DLD.md:166` | `Up to 120 rule rows` | `84 REG-V2 rule rows` | `F-D2-19.py` (`REG-V2 rules: 84` across `labs/comlab/registry/rules/*.json`) |
| `labs/comlab/docs/COMLab_DLD.md:364` | `~120 rows` | `84 REG-V2 rule rows` | `F-D2-19.py` (`REG-V2 rules: 84`) |
| `labs/comlab/docs/COMLab_HLD.md:696` | ``repo-root `registry/` `` | `` `labs/comlab/registry/` `` | `F-D2-19.py` (`registry/ at repo root: False`); `labs/comlab/registry/` |
| `labs/comlab/docs/adr/ADR-0002_no_cross_lab_python_imports.md:17` | ``repo-root `registry/` `` | `` `labs/comlab/registry/` `` | `F-D2-19.py` (`registry/ at repo root: False`); `labs/comlab/registry/` |
| `labs/comlab/docs/COMLab_LLD.md:379` | `6 derived symptom` | `7 derived symptom` | `F-D2-19.py` (`derived ff_ flags in code: 7` in `labs/comlab/comlab/schemas/ingestion.py`) |

### R2 Superseded Statements (F-D2-20)

| Document & Line | Superseded statement | Current state verified in code (`file:line`) |
|---|---|---|
| `labs/comlab/docs/COMLab_HLD.md:341-344` | `top-3 sibling fault_ids from Stage B step 8` | Stage B step 9 (`COMLab_HLD.md:331`); `FaultAtlasRouter._build_v2_differential_siblings()` at `labs/comlab/comlab/core/fault_atlas_router.py:307-329` (called at `:544`) builds up to 5 slim `DifferentialSiblingOut` summaries from ranked `scored_rules`. |
| `labs/comlab/docs/COMLab_HLD.md:419` | `Stage B step 8` + editor-curated KG siblings | `labs/comlab/comlab/core/fault_atlas_router.py:307-329,544` and `labs/comlab/comlab/schemas/response.py:104`: `list[DifferentialSiblingOut]` (max 5) built from runtime `scored_rules`. |
| `labs/comlab/docs/COMLab_HLD.md:440-442` | `Runtime top-3 (Stage B step 8)` | `labs/comlab/comlab/core/fault_atlas_router.py:307-329`: up to 5 runtime runner-ups in Stage B step 9. |
| `labs/comlab/docs/COMLab_HLD.md:560-564` | `it does not appear in the inbound or outbound JSON.` | `labs/comlab/comlab/schemas/response.py:54-64,76` (`LabRoutingDirectiveOut` on `ExecutionMeta.lab_routing_directive`), populated at `labs/comlab/comlab/core/lab_pipeline_aggregator.py:282,498`. Not in inbound JSON; serialized in outbound JSON. |
| `labs/comlab/docs/COMLab_HLD.md:769` | `Kept in spirit as fault_atlas_kg.json` | `labs/comlab/comlab/core/fault_atlas_kg.py` does not exist (`F-D2-20.py` confirms `False`); enrichment served from `labs/comlab/registry/rules/*.json` via `labs/comlab/registry/integration_shim.py`. |
| `labs/comlab/docs/COMLab_HLD.md:771` | `Rejected from COMLab's contract.` (`user_input_echo_audit`) | Optional on `OrchestratorInboundRequest` at `labs/comlab/comlab/schemas/ingestion.py:537` and echoed verbatim (or sentinel-filled) on `OrchestratorFinalUIOutput.user_input_echo_audit` at `labs/comlab/comlab/schemas/response.py:142` (wired at `labs/comlab/comlab/core/lab_pipeline_aggregator.py:122-124,246,329,527`). |
| `labs/comlab/docs/COMLab_LLD.md:723` | `FULL_FUSION \| GAS_DOMINANT` | `DegradationMode` at `labs/comlab/comlab/schemas/vocabulary.py:566-578` (`FULL_FUSION`, `GAS_DOMINANT`, `SINGLE_POINT`), `DegradationLit` at `labs/comlab/comlab/schemas/response.py:26` (`FULL_FUSION`, `GAS_DOMINANT`, `SINGLE_POINT`, `FATAL_INCOMPLETE`), `_map_degradation` at `labs/comlab/comlab/core/lab_pipeline_aggregator.py:135-146`. |
| `labs/comlab/docs/COMLab_LLD.md:1200-1216` | `vehicle_dna_ford_mustang_2017.json` / `vehicle_dna/` / `inbound/` / `cases/` tree | Replaced with actual `labs/comlab/tests/fixtures/` contents (`__init__.py`, `comlab_cases.csv`, `descriptor.py`, `mock_dtc_lab.py`, `mock_gas_lab.py`, `mock_obd_lab.py`). |

## VERIFICATION GATE

- **Step 1 (`F-D2-19.py`):** PASS — 0 document lines printed before `REG-V2 rules: 84 | derived ff_ flags in code: 7 | registry/ at repo root: False` (down from 6 stale lines at BASE).
- **Step 2 (`F-D2-20.py`):** PASS — `RESULT: PARTLY: 0 superseded statements remain (HLD, LLD); OBD 2010-2020, the SAI gate, the S4 mirror note and the alias map are gone` (down from 8 superseded statements at BASE).
- **Step 3 (`git diff HEAD --stat` + `git status --porcelain`):** PASS — only the 4 authorised `.md` files under `labs/comlab/docs/` modified, plus this progress note and `results/RESULT_T-AUD-752.md` untracked.
- **Verdict:** `CLEAN`.

## CODE REVIEW

- **Scope (BLOCKING):** PASS — every modified line maps directly to R1 (F-D2-19) or R2 (F-D2-20). `ADR-0002` touched only on the registry path (line 17). `Vocabulary/` untouched (0 probe hits). No `.py` files edited (R3).
- **Contracts (BLOCKING):** N/A (docs-only row).
- **Provenance (BLOCKING):** PASS — every updated figure and rewritten statement cites measured probe output or verified code `file:line`.
- **Boundaries (BLOCKING):** PASS — no cross-lab imports or code edits.
- **Tests:** N/A (R3: no tests added; docs-only row).
- **Structural craft (WARNING):** Clean minimal diffs (+28/-34 across 4 `.md` files).

## Time

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-14T08:08:15Z | 2026-12-14T08:09:48Z | 1.6 | ABSENT |
