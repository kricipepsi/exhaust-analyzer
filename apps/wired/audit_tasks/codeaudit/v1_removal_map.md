# Survey T-AUD-142: removing the COMLab v1 routing path (evidence only)

Repo: C:/4DApp/repo, branch fix/T-AUD-141. All paths are relative to repo. Line numbers are from the working tree as read.
Router file = `labs/comlab/comlab/core/fault_atlas_router.py` (2416 lines, `wc -l`).

Process note: an earlier attempt wrote a scratch script `/tmp/s.py` (Git Bash temp, outside the repo). It failed with a syntax error. It was not deleted, because the hard limits forbid deleting.

## 1. fault_atlas_router.py: flag branches and method classification

Flag occurrences (`grep -n "use_v2\|_v2\b"`):
- `:610` `use_v2_registry: bool = True,  # consumer: router v1/v2 path gate (:742)` (constructor kwarg; the ":742" in the comment is stale).
- `:639` `self._use_v2_registry: bool = use_v2_registry`.
- `:1977` `if self._use_v2_registry:` is the ONLY branch on the flag. It sits inside `route()` (def at :1963). The v2 block runs :1977-2210, ending in `:2210  return v2_result`. The v1 tail is :2212-2405 (`:2212  request: OrchestratorInboundRequest = sanitized["request"]`).
- `enable_delta_v2` (:612, :641, :2131) is a separate flag (v2 re-rank), not the path gate.
- The v2 block comment at :1971-1976 reads "Lazy import keeps the v1 default path free of any registry dependency." That comment is stale: the default is v2.

Method classification. "Callers" come from `grep -n "\bname\b"` on the router file. Ranges are def line to the line before the next def.

| Item | Lines | Count | Class | Evidence |
|---|---|---|---|---|
| `execute_triage_loop` | 947-1745 | 799 | v1-only | Only call is `:2221 verdict = self.execute_triage_loop(sanitized)`, which is after the v2 return. |
| `route()` v1 tail | 2212-2405 | 194 | v1-only | Follows `return v2_result` at :2210. |
| `route()` v2 block | 1977-2210 | 234 | v2-only | |
| `evaluate_operator` | 795-854 | 60 | v1-only | Called only at :1036 (inside the loop). |
| `_prune_candidates` | 855-946 | 92 | v1-only | Called only at :1012. |
| `_evaluate_dtc_gate` | 1746-1790 | 45 | v1-only | Called only at :1056. |
| `_resolve_output_fault_family` | 1823-1833 | 11 | v1-only | Called only at :1881, :1914, :1934 (build/merge siblings). |
| `_merge_differential_siblings` | 1892-1948 | 57 | v1-only | Called only at :2274 (v1 tail). |
| `generate_remediation` | 1949-1962 | 14 | v1-only | Called at :2269 (v1 tail). :677 is a comment. |
| `build_differential_siblings` | 1858-1891 | 34 | not called by the router v2 block | External caller `labs/comlab/comlab/core/lab_pipeline_aggregator.py:607  siblings = self._router.build_differential_siblings(kg_node)`. That is the aggregator fault_code-override path, :598 "fault_code override path (test hook)". |
| `_build_v2_differential_siblings` | 1834-1857 | 24 | v2-only | Called at :2194. |
| helpers `_BankAsymmetryVerdict` through `_resolve_pid` (`_bank_asymmetry_verdict`, `_ve_evidence_gate`, `_fuel_system_gate`, `_ecu_fault_verdict`, `_resolve_o2_sensor_fault`, `_misfire_locality`, `_maf_linearity_band`, `_ltft_cell_pattern`, `_no_start_branch`, `_resolve_dotted`, `_resolve_pid`) | 238-576 | 339 | v1-only (all call sites are inside :947-1745) | Call sites: :1035, :1181, :1222, :1269, :1311, :1380, :1449, :1486, :1543, :1595. `_resolve_dotted` is called at :563 by `_resolve_pid`. |
| `_set_expected_rule_attrs` | 172-184 | | shared | Called at :1715 (v1) and :2031 (v2). |
| `_within_abstain_margin` | 577-581 | | shared | Called at :2186 (v2) and :2345 (v1). |
| `_reported_fault_score` | 587-598 | | v2 block only | Called at :2081, :2124. |
| `_discriminator_families` | 582-586 | | v2 block only | Called at :2110. |
| `_load_registry` | 659-687 | | shared (runs for both paths) | `:635 self._load_registry()` is unconditional in `__init__`, before `_use_v2_registry` is set at :639. |
| `_load_prior_table`, `_load_discriminator_table`, `_load_taxonomy_backbone` | 688-794 | | shared | Called at :636-638 unconditionally. `_prior_table` is used in the v2 block at :2036 and `_discriminator_*` at :2110. |
| `apply_catalyst_damage_override` | 1791-1822 | | shared | Called at :2205 (v2) and :2255 (v1). |

v1-only line total, summing the v1-only rows (excluding `build_differential_siblings`):
799 + 194 + 60 + 92 + 45 + 11 + 57 + 14 + 339 = 1611 of 2416 lines.
Command: `awk 'BEGIN{print 799+194+60+92+45+11+57+14+339}'` gives 1611 (arithmetic done by hand from the ranges above).

Pydantic models at :185-229 (`RegistryRow`, `RegistryFile`, etc.) are used by `_load_registry`, which is shared.

## 2. Non-test readers of global_fault_registry.json

Command: `rg -n "global_fault_registry" labs apps` with test, graph, audit_tasks and Vault paths excluded. Code hits are:
- `labs/comlab/comlab/core/lab_pipeline_aggregator.py:73`: `_DEFAULT_REGISTRY_PATH = _PKG_ROOT / "config" / "global_fault_registry.json"`. It is passed at `:133-134` (`FaultAtlasRouter(registry_path if registry_path is not None else _DEFAULT_REGISTRY_PATH, ...`). This is on the default path, because the router loads the file at construction whichever flag is set.
- `labs/comlab/comlab/core/fault_atlas_router.py:226` is a docstring. `:660` is a docstring; the read is `:664  raw = json.loads(self.registry_path.read_text(encoding="utf-8"))`.
- `apps/wired/fl_tasks/capture_upstream_evidence.py:49`: `DEFAULT_REGISTRY = WORKSPACE_ROOT / "labs/comlab/comlab/config/global_fault_registry.json"`. `_read_registry` at :74-79 reads `payload["registry"]` rows; :150 and :167-172 use it for `_registry_gas_state`. It is an evidence-capture script, not the router.
- `apps/wired/fl_tasks/reports/FL_UPSTREAM_2026-06-30.json:592` is a report data file naming the path.
- No yaml/toml/render.yaml/app.py/harness/scripts hit (`rg -n "USE_V2_REGISTRY|use_v2_registry|global_fault_registry" render.yaml app.py harness scripts requirements.txt package.json .github` gave no output).
- Docs mentions (not readers): labs/comlab/docs/*.md, labs/comlab/wiki/*.md, apps/wired/v7_tasks/*.md and others (`rg -l` list of about 38 files, mostly .md).

Fields read from the registry file in the router:
- `:664-675` loads `registry` rows.
- `:677-680` loads `remediation_map` into `self._remediation_map`.
- `_remediation_map` is read only in `generate_remediation` (:1954, :1957), which is v1-only (caller :2269).
- `ui_diagnostic_string` is read from the registry row at `:2250` in the v1 tail: `display_headline = winner.ui_diagnostic_string or fault_name`. This is inside the v1 tail (the offset-corrected sed of :2216 line 50 -> about :2265).
- `self.registry` rows are used at :1007 and :1013 (inside `execute_triage_loop`, v1-only).
- The v2 default output (:1977-2210) takes `fault_name`, `ui_diagnostic_string` and `ui_remediation_steps` from the shim. See `labs/comlab/registry/integration_shim.py:1357  "ui_diagnostic_string": rule.description[:140],`. `grep -n "_remediation_map\|self.registry" ` in :1977-2210 gave no hits. The registry file is loaded and validated on the v2 path, but its content is not read by the v2 block.
- Caveat on `ui_diagnostic_string`: the quote above came from the sed output piped through `grep -n`, with line numbers relative to the start of the :2216 offset, so :2265 is approximate. The relevant text is `display_headline = winner.ui_diagnostic_string or fault_name`.

## 3. Non-test places passing use_v2_registry / setting USE_V2_REGISTRY

Command: `rg -n "use_v2_registry|USE_V2_REGISTRY" labs apps ...` (tests, graph, audit and Vault excluded).

Code (live):
- `labs/comlab/comlab/core/lab_pipeline_aggregator.py:110` `use_v2_registry: bool | None = None,`
- `:124-125` `if use_v2_registry is None:` / `use_v2_registry = os.environ.get("USE_V2_REGISTRY", "1") == "1"`
- `:137` `use_v2_registry=use_v2_registry,` (passed to `FaultAtlasRouter`; this is the only non-test constructor call: `grep -rn "FaultAtlasRouter(" labs apps` outside tests gives `lab_pipeline_aggregator.py:133` only)
- Router: `:610`, `:639`, `:1977` (section 1).
- `labs/comlab/registry/integration_shim.py:2` is a docstring: "COMLab fault-atlas router behind ``USE_V2_REGISTRY=1``."
- `labs/comlab/comlab/schemas/ingestion.py:337` (docstring) and `:356,363,366,372,375,404,409,411` ("consumer: v1 execute_triage_loop only ..." comments).
- `apps/wired/wired/composition.py`: comments only (section 4). `apps/wired/wired/` has no `use_v2_registry=` argument and no env set. `apps/wired/trace/README.md:57`: "It intentionally does not export `USE_V2_REGISTRY`: no live `apps/wired` source consumer reads that variable in the current tree."
- `apps/wired/fl_tasks/score_v3_yardstick.py:80` `BUILD_ENV_KEYS = ("USE_V2_REGISTRY", "WIRED_OTEL")` and `:285` `"env": {"USE_V2_REGISTRY": "<unset>", "WIRED_OTEL": "<unset>"}`. These record the env in the scoreboard and do not set it.
- render.yaml, app.py, harness/, scripts/: no hits (command in section 2).

Docs and notes only (not code): `apps/wired/v7_tasks/**` (T-V7-9 runs `USE_V2_REGISTRY=0` as the v1 proxy: `progress_notes/T-V7-9.md:30  cd /agent_workspace && USE_V2_REGISTRY=0 .venv-wired/bin/python apps/wired/v7/run_suite.py`), `apps/wired/fl_tasks/*.md`, `apps/wired/HANDOFF_2026-06-30_NEXT_SESSION.md:35`, `apps/vault/eval/runs/EVAL-VLIVE-1__claude.md:38`, `labs/comlab/_comlab_skills/*/SKILL.md`, `labs/comlab/docs/CROSS_LAB_DEPENDENCIES.md:34`, `audit/FINDINGS.md:36` (F-C1-16: "The v1 path (`USE_V2_REGISTRY=0`) crashes when DTCLab output is absent"), `audit/reports/R1_D2_20261017.md:49`.
- `apps/wired/v7_tasks/reports/V7_V1_BASELINE_2026-06-30.md:115`: "`USE_V2_REGISTRY=0` produced **93 engine crashes** (vs v2's clean 0)."

## 4. apps/wired/wired/composition.py: "consumer: v1 execute_triage_loop only"

Command: `rg -n "consumer: v1 execute_triage_loop only" apps/wired/wired/composition.py` gives 10 lines: 572, 578, 580, 584, 586, 594, 604, 606, 612, 614.
Each comment is followed by one field, from `grep -n -A1`:
- 573 `lambda_perception_delta`
- 579 `ltft_cell_vector`
- 581 `control_module_voltage_v`
- 585 `sensor_error_delta`
- 587 `shrtft1`
- 595 `coolant_temp_c`
- 605 `ve_validity`
- 607 `rpm_state_bucket`
- 613 `o2_failure_mode`
- 615 is `# maf_status/map_status: not mirrored, no reader (F-C4-5, T-AUD-4p)` (a comment, not a field).

The comment at :604 follows `ve_pct`. The `ve_pct` and `ve_validity` comments are paired in ingestion.py:404 as "consumer (ve_pct, ve_validity)". The `grep -A1` output lists 9 fields and 1 trailing comment for 10 comment lines. The field-to-comment alignment at :604/:606 is as printed by `grep -A1`; `ve_pct` itself is at :603 under a different "consumer: perception_contradiction" comment at :602.
The same text appears in `labs/comlab/comlab/schemas/ingestion.py` (8 lines by rg count: 356, 363, 366, 372, 375, 404, 409, 411).

## 5. Tests

Detection pattern: `use_v2_registry\s*=\s*False | USE_V2_REGISTRY[^\n]{0,40}["']0["'] | USE_V2_REGISTRY=0`, over test files under labs and apps (Python AST, run with `C:/4DApp/.venv-loop/Scripts/python -I -`).
Only labs/comlab has any hits. There are none in apps/ test dirs or in other labs.

- Test files containing the pattern: 21, all under `labs/comlab/tests/`.
- Test functions (`def test_*`) whose own body contains the pattern: 36.
- Further files (marked "fixture" below) construct the router with the flag only in fixtures/helpers. Their dependent test functions are not counted in the 36.

Per file (`direct test count`, fixtures/helpers containing the pattern, `def test_` count in file):

| File | Direct tests | Fixtures/helpers | `def test_` in file |
|---|---|---|---|
| e2e/test_delta_router_wiring.py | 0 | `_aggregator` | 7 |
| e2e/test_diagnostic_engine.py | 8 | | 8 |
| e2e/test_pipeline_round_trip.py | 6 | | 6 |
| e2e/test_real_routing.py | 6 | | 6 |
| unit/test_abstain_emit.py | 4 | | 8 |
| unit/test_abstain_family_margin.py | 1 | | 2 |
| unit/test_abstain_margin_002.py | 1 | | 3 |
| unit/test_differential_surfacing.py | 1 | | 2 |
| unit/test_ecu_hardware_checker.py | 0 | `_ecu_hw_router` | 5 |
| unit/test_fault_atlas_router.py | 1 | `router`, `_bank_fuse_router`, `_ecu_fuse_router`, `_o2_offset_router`, `_misfire_loc_router`, `_maf_lin_router`, `_nostart_router` | 99 |
| unit/test_fault_atlas_router_registry_select.py | 2 | | 4 |
| unit/test_fault_atlas_router_v2.py | 2 | | 4 |
| unit/test_fuel_system_gate.py | 0 | `_fuelsys_router` | 4 |
| unit/test_ltft_cell_classification.py | 0 | `_ltft_cell_router` | 4 |
| unit/test_symptom_prior.py | 3 | `router` | 14 |
| unit/test_t_aud_77_rich_trim_gates.py | 0 | `rows` | 1 |
| unit/test_t_aud_79_trim_gates_g5c.py | 0 | `rows` | 1 |
| unit/test_t_aud_83_map_gates_g7.py | 0 | `rows` | 1 |
| unit/test_t_coma_20_v1_without_dtc.py | 1 | | 1 |
| unit/test_tag_discriminator.py | 0 | `router` | 14 |
| unit/test_ve_evidence_gate.py | 0 | `_ve_router` | 4 |

Total of the files' `def test_` counts: 7+8+6+6+8+2+3+2+5+99+4+4+4+4+14+1+1+1+1+14+4 = 198 test functions live in the 21 files. The AST sum of the same files is 198 (arithmetic of the column above).

Scale: `rg -c "def test_" labs/comlab/tests | awk -F: '{s+=$NF} END{print s, NR}'` printed `472 66`. The AST count over `labs/comlab/tests` found 76 `.py` files and 472 `test_*` defs.
Note: the rg count covers 66 files with tests, and the AST count covers 76 .py files, because it includes helper/`__init__` files.
Per-lab counts: COMLab 21 files / 36 direct tests (198 tests in the same files). Other labs and apps: 0 files.

Related source evidence: `apps/wired/v7_tasks/reports/V7_CODE_NS_DECISION_2026-06-30.md:104`: "Engine v1-path tests | `tests/e2e/test_real_routing.py`, `test_diagnostic_engine.py`, `test_pipeline_round_trip.py` (all `use_v2_reg..." (truncated by `cut`).

## 6. Does v2 read the KG for enrichment?

Reads of `config/kg/*.json` go through `FaultAtlasKG`: `labs/comlab/comlab/core/fault_atlas_kg.py:3`: "Loads all 6 ``comlab/config/kg/*.json`` files once at process start". The directory holds 13 family json files plus `_kg_schema.json` (`ls labs/comlab/comlab/config/kg`).

Router:
- `self._kg.resolve` appears at :1124-1707 (inside `execute_triage_loop`, v1-only) and at :2233, :2305, :2339 (v1 tail of `route`). `grep -n "_kg\." ` gave NO hit between :1977 and :2210, which is the v2 block.
- The v2 block does not call `self._kg`. v2 enrichment comes from the shim: `labs/comlab/registry/integration_shim.py:56-57`: "``ui_diagnostic_string = description``; ``confidence = clamped_score``; perception/KG enrichment fields = passthrough defaults."
- `rg -n -i "FaultAtlasKG|\bkg\b" labs/comlab/registry/integration_shim.py` gave only the comment lines 56-57 and :151 (`_NO_FAULT_HEADLINE ... # wiki: matches v1 L810 (KG-overridable, default form)`). The shim does not load `config/kg`.

Aggregator (the pipeline wrapper around the router; applies to both paths):
- `labs/comlab/comlab/core/lab_pipeline_aggregator.py:128  self._kg = FaultAtlasKG(kg_dir if kg_dir is not None else _DEFAULT_KG_DIR)` (always loaded) and passed as `self._kg,` at :135 to the router.
- `_stage_c_enrich` at :146-175 (`node = self._kg.resolve(fault_code)`) is called at :602 `enrichment = self._stage_c_enrich(fc)`. :602 is in the "fault_code override path (test hook)", with `build_differential_siblings` at :607.
- Line 554 `router_output = self._router.route(sanitized)` is the normal path. A further `self._kg.resolve(fc)` is at :606.
- Not traced: whether the normal path at :554 onward also calls Stage C on the router output. Only the lines above were read.

Prior audit text: `audit/reports/R1_D2_20261017.md:49` says `fault_atlas_router.py:1951 - "if self._use_v2_registry:" (returns at :2166 before the v1 triage, KG and analytics steps)`. Its line numbers differ from the current tree (:1977 and :2210).

## Cowork findings and ruling (T-AUD-142, 2026-12-06)

- **The KG is not live on the default path either.** v2 output `fault_enrichment.mechanical_failure_mode` is the v2
  rule's `fault_name` and `ui_remediation_steps` is a fixed "See diagnostic verdict for next steps."
  (`labs/comlab/registry/integration_shim.py:1360-1361`). The aggregator's Stage C KG lookup
  (`lab_pipeline_aggregator.py:601-606`) runs only on the `fault_code` override path (a test hook); the normal path
  returns `router_output.fault_enrichment` (`:594`). v2 IDs (`CF-001`, `RM-001`) do not resolve in the KG
  (`FaultAtlasKG().resolve("CF-001")` -> KeyError; `"ERR-CF-004"` resolves).
- **Consequence:** fixes to `comlab/config/global_fault_registry.json` and `comlab/config/kg/*.json` (e.g. T-AUD-71,
  T-AUD-116, T-AUD-141) correct repo content but change no live verdict or live text. The v7 corpus (v2) showed
  changed 0 of 314 for each, as it must.
- **Ruling (routing for open and future rows):** a row whose only target is the v1 registry, the KG, or v1-only router
  code is ranked below rows that change the v2 path (`labs/comlab/registry/`), OBDLab, GASLab, DTCLab or VINLab.
  Lost alternative: keep fixing v1/KG content at equal rank (repo hygiene with no measured outcome, engineering rule 5).
- **Not decided here:** retiring v1 (about 1611 of 2416 router lines, 21 test files / 198 tests, the KG and v1 registry,
  composition.py's 9 v1-only fields). It removes a fallback switch (`USE_V2_REGISTRY=0`) and is a product decision for
  the operator. Raised in the handoff, not queued.
