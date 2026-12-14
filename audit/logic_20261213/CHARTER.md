# Whole-Program Logic Audit Charter (T-AUD-670)

- **Tip SHA:** `a75d5ca2` (`git rev-parse --short=8 HEAD`)
- **Date:** 2026-12-14
- **Rebuild traces:** `PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe -X utf8 audit/logic_20261213/trace_e2e.py build`
- **Verify traces and charter:** `PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe -X utf8 audit/logic_20261213/trace_e2e.py check`
- **Volatile keys dropped in traces:** `session_id`, `submitted_at`, `timestamp`

| Pinned ID | Case ID | Corpus verdict (`row_to_raw_inputs` -> `diagnose`) | UI-form verdict (`build_diagnose_payload` -> `diagnose`) | Trace file |
|---|---|---|---|---|
| P1 | `era3_014` | `NF-001` (`no_fault`, `0.93`) | `NF-001` (`no_fault`, `0.93`) | `audit/logic_20261213/traces/era3_014.json` |
| P2 | `era1_005` | `LC-001` (`lean_condition`, `1.0`) | `LC-001` (`lean_condition`, `1.0`) — sibling rank shifted (see `## Trace deviations`) | `audit/logic_20261213/traces/era1_005.json` |
| P3 | `era1_002` | `MF-001` (`misfire`, `1.0`) | `MF-001` (`misfire`, `1.0`) | `audit/logic_20261213/traces/era1_002.json` |

---

## Data-flow map

**Inclusion rule (R5):** Tables below include only fields that at least one downstream stage (`S2..S8`) actually reads. Each field was verified by tracing its write in `Sn` to a live read in `Sm` (`m > n`) across `apps/ui/ui_payload.py`, `apps/wired/wired/composition.py`, the lab entry points, `labs/comlab/comlab/core/lab_pipeline_aggregator.py`, `labs/comlab/comlab/core/fault_atlas_router.py`, `labs/comlab/registry/integration_shim.py`, and `apps/ui/app.py`, and cross-checked against the three captured JSON traces. Lab-internal or unmirrored fields (such as `GasLabPayload.high_idle_co2/o2/nox`, `gas_inputs["lambda_2500"]`, and `OBDLivePayload.ve_pct/maf_status/map_status/o2_failure_mode/w_theo/sensor_error_delta`) are excluded because no later stage reads them.

### S1 — `build_diagnose_payload` (widgets -> `raw_inputs`)

| field | read or written | unit | None handling | file::function |
|---|---|---|---|---|
| `vin` | read (`widgets["vin"]`), written (`raw_inputs["vin"]`) | 17-char string | Blank/None becomes `"UNKNOWNVIN0000000"` | `apps/ui/ui_payload.py::build_diagnose_payload` |
| `triage.{tier_1,tier_2,occurs_during,engine_state,load_state,csv_primary_symptom}` | read (`triage_*`, `dna_module`), written (`raw_inputs["triage"]`) | enum strings | Omitted entirely if `dna_module` is false; unmapped/None subkeys omitted; `load_state` forced to `"idle"`; `csv_primary_symptom` synthesized for 2 tier pairs | `apps/ui/ui_payload.py::build_diagnose_payload` |
| `overrides.{upstream_o2_type,de_cat,number_of_banks}` | read (`override_*`, `active_*`, `pid13_*`), written (`raw_inputs["overrides"]`) | enum / bool / count | Omitted when empty; basic mode emits `upstream_o2_type="NARROWBAND"` when `active_upstream_o2_type=="NARROWBAND"` | `apps/ui/ui_payload.py::build_diagnose_payload` |
| `gas.{hc,nox,hc_high,nox_high}` | read (`gas_*`), written (`raw_inputs["gas"]`) | ppm (int) | None/blank omitted from `raw_inputs["gas"]` | `apps/ui/ui_payload.py::build_diagnose_payload` |
| `gas.{co,co2,o2,co_high,co2_high,o2_high}` | read (`gas_*`), written (`raw_inputs["gas"]`) | % vol (float) | None/blank omitted from `raw_inputs["gas"]` | `apps/ui/ui_payload.py::build_diagnose_payload` |
| `gas.lambda_measured` | read (`gas_lambda_measured`), written (`raw_inputs["gas"]`) | dimensionless λ | None/blank omitted | `apps/ui/ui_payload.py::build_diagnose_payload` |
| `gas.{engine_state,block_test_passed}` | read (`gas_engine_state`, `gas_block_test_passed`), written (`raw_inputs["gas"]`) | enum / bool | Omitted when falsy (`block_test_passed` omitted when False) | `apps/ui/ui_payload.py::build_diagnose_payload` |
| `gas.{pre_post_cat_hc_delta_ppm,pre_post_cat_co_delta_pct}` | read (`widgets[...]`), written (`raw_inputs["gas"]`) | ppm / % vol | None/blank omitted | `apps/ui/ui_payload.py::build_diagnose_payload` |
| `obd.{engine_rpm,coolant_temp_c,shrtft1,longft1,shrtft2,longft2,mass_airflow_gps,calculated_engine_load_pct}` | read (`obd_*`), written (`raw_inputs["obd"]`) | RPM / °C / % / g/s / % | None/blank omitted except `shrtft2`/`longft2` set to explicit `None` when `number_of_banks != 2`; entire `obd` omitted if no live value typed | `apps/ui/ui_payload.py::build_diagnose_payload` |
| `obd.{pid_oxygen_sensor_volts,pid_wideband_equivalence_ratio}` | read (`obd_upstream_o2_val`, `active_upstream_o2_type`), written (`raw_inputs["obd"]`) | V or dimensionless λ | Omitted if `active_upstream_o2_type == "NONE"` or value blank; `WIDEBAND_AFR` divided by `14.7` and rounded to 4 dp | `apps/ui/ui_payload.py::build_diagnose_payload` |
| `obd.{fuel_sys_status,number_of_banks}` | read (`obd_fuel_sys_status`, `active_number_of_banks`), written (`raw_inputs["obd"]`) | enum / count (1 or 2) | `number_of_banks` defaults to `1`; `fuel_sys_status` omitted if falsy | `apps/ui/ui_payload.py::build_diagnose_payload` |
| `obd.<C2..C9 workshop channels>` (`stft_idle_pct`..`warmup_cycles_since_clear`, `downstream_o2_v`) | read (`widgets[field]`), written (`raw_inputs["obd"]`) | %, g/s, kPa, V, λ, count | None/blank omitted; all numeric passthroughs cast via `float(val)` (including integer counters) | `apps/ui/ui_payload.py::build_diagnose_payload` |
| `obd.miles_since_clear` | read (`km_since_clear`), written (`raw_inputs["obd"]["miles_since_clear"]`) | miles (converted from km via `/1.609344`, rounded) | None/blank omitted; emitted as `float` | `apps/ui/ui_payload.py::build_diagnose_payload` |
| `obd.{bidirectional_fuel_response_ok_bool,readiness_supported_complete_bool,clear_counters_unsupported_bool}` | read (selectboxes / 7 `readiness_*` / checkbox), written (`raw_inputs["obd"]`) | bool | `"—"` / unticked omitted; `derive_readiness_supported_complete` returns `None` if any monitor is `"—"` or none `"Complete"` (unless any `"Not complete"` -> `False`) | `apps/ui/ui_payload.py::build_diagnose_payload` |
| `dtc.{active_mil,mil_flashing,codes_cleared,raw_dtcs,raw_mode06,raw_freeze_frame}` | read (`dtc_*`, `mode06_monitors`, `ff_*`), written (`raw_inputs["dtc"]`) | bool / code lists / % / PID dict | `dtc` omitted unless `raw_dtcs`, `active_mil`, `mil_flashing`, or `raw_mode06` is truthy; invalid DTC/MID tokens dropped silently here (`validate_widgets` flags them) | `apps/ui/ui_payload.py::build_diagnose_payload` |

### S2 — VIN and DNA (`decode_vin` / `build_vehicle_dna` / `_build_fallback_vin_dna` + `_derive_horizon` + overrides -> `vin_dna`, `symptom_dna`, `metadata`)

| field | read or written | unit | None handling | file::function |
|---|---|---|---|---|
| `vin`, `triage`, `overrides` | read | string / dicts | Missing `triage` keys trigger `decode_vin` (no symptom); `VINDecodeError` triggers `_build_fallback_vin_dna` + `_symptom_without_vin` | `apps/wired/wired/composition.py::_diagnose` |
| `vin_dna.vin`, `vin_dna.confidence` | written | 17-char string / `VinConfidence` | Fallback sets `"UNKNOWNVIN0000000"` and `"NONE"`; non-17-char VIN replaced by `_FALLBACK_VIN` in `_build_metadata` | `apps/wired/wired/composition.py::_build_metadata` |
| `vin_dna.resolved_horizon` | written | `Horizon` enum string | Computed by `_derive_horizon(euro_emission_category)` only if key absent from `vin_dna`; `None`/Euro 5+ maps to `HORIZON_MODERN` | `apps/wired/wired/composition.py::_derive_horizon` |
| `vin_dna.emissions.{upstream_o2_type,has_catalyst,egr_equipped,downstream_trim_role}` | read & mutated by `overrides` | enum / bool | `overrides.upstream_o2_type` overwrites `upstream_o2_type`; `overrides.de_cat` forces `has_catalyst=False`; missing `emissions` initialized to `{}` | `apps/wired/wired/composition.py::_diagnose` |
| `vin_dna.{number_of_banks,cylinder_count,engine_displacement_liters,fuel_delivery_type,induction_type,air_metering_strategy,euro_emission_category,model_year,make,model,rated_rpm,idle_rpm_low,idle_rpm_high,stress_idle_rpm_target,target_lambda_v112,co_low_idle,co_high_idle}` | written (mutated for `number_of_banks` override) | counts / L / enums / RPM / λ / % | `number_of_banks` override applied only for `int` in `{1, 2}` (non-bool); `_build_metadata` sets `engine_displacement_liters=None` and `cylinder_count_decoded=None` when `confidence == "NONE"` or out of range, while `cylinder_count` defaults via `or 4` | `apps/wired/wired/composition.py::_build_metadata` |
| `symptom_dna` (+ `_csv_primary_symptom`) | written | structured symptom dict | Empty `{}` if triage absent/invalid; `triage["csv_primary_symptom"]` copied to `symptom_dna["_csv_primary_symptom"]` when truthy | `apps/wired/wired/composition.py::_diagnose` |
| `metadata` (`SessionMetadata`) | written | Pydantic model | Carries `vin_dna_string`, `resolved_horizon`, `cylinder_count`, `cylinder_count_decoded`, `engine_displacement_liters`, `fuel_delivery_type`, `vin_confidence`, `schema_version="1.0"` | `apps/wired/wired/composition.py::_build_metadata` |
| `user_input_echo_audit` (`UserInputEchoAudit`) | written | Pydantic model | Built verbatim from `raw_inputs` before S2 decode; empty gas/obd/dtc groups omitted | `apps/wired/wired/composition.py::_build_echo_audit` |

### S3 — Input gates (`_incomplete_input`, `_out_of_range_input`)

| field | read or written | unit | None handling | file::function |
|---|---|---|---|---|
| `gas_inputs.{hc,co,co2,o2,nox}` | read | ppm / % vol | Any None/blank returns `("GAS_INPUT_INCOMPLETE", msg)` unless `triage.engine_state == "will_not_start"` AND all 5 are missing | `apps/wired/wired/composition.py::_incomplete_input` |
| `obd_inputs.{shrtft1,longft1,engine_rpm,coolant_temp_c,pid_oxygen_sensor_volts|pid_wideband_equivalence_ratio,shrtft2,longft2}` | read (when `obd_inputs is not None`) | % / RPM / °C / V or λ | O2 key chosen from `_build_obd_dna_view(vin_dna).upstream_o2_type`; bank-2 trims required iff `number_of_banks == 2`; any None/blank returns `("OBD_INPUT_INCOMPLETE", msg)` | `apps/wired/wired/composition.py::_incomplete_input` |
| `dtc_inputs.raw_freeze_frame.<12 mandatory PIDs>` | read (when `dtc_inputs is not None`) | mixed (%, RPM, °C, kPa, km/h, °BTDC, g/s, enum) | Any None/blank returns `("FREEZE_FRAME_INCOMPLETE", msg)` | `apps/wired/wired/composition.py::_incomplete_input` |
| `obd_inputs.<32 keys in _OBD_RAW_RANGES>` + `pid_wideband_equivalence_ratio` | read (when `obd_inputs is not None`) | mixed (see `_OBD_RAW_RANGES` + λ `[0.7, 1.3]`) | None/blank passes (`None`); bool, non-numeric, non-finite, non-integer (for int keys), or out-of-range returns `("OBD_INPUT_OUT_OF_RANGE", msg)` | `apps/wired/wired/composition.py::_out_of_range_input` |
| gate outcome (`tuple[str, str] \| None`) | written | abort code + message or `None` | Non-None short-circuits S4..S7 via `LabPipelineAggregator.abort_incomplete(...)` | `apps/wired/wired/composition.py::_diagnose` |

### S4 — GASLab (`_run_gaslab`)

| field | read or written | unit | None handling | file::function |
|---|---|---|---|---|
| `gas_inputs.{hc,co,co2,o2,nox}` | read | ppm (int) / % vol (float) | Required (guaranteed non-None by S3 unless `_gasless_non_starter`, which skips S4) | `apps/wired/wired/composition.py::_run_gaslab` |
| `gas_inputs.{hc_high,co_high,co2_high,o2_high,nox_high}` | read | ppm / % vol | All 5 must be non-None to build `reading_high`; partial high-idle set silently ignored (`reading_high=None`) | `apps/wired/wired/composition.py::_run_gaslab` |
| `gas_inputs.{lambda_measured,engine_state,block_test_passed,fuel_trim,coc_*}` | read | λ / enum / bool / % | `engine_state` defaults to `"STABILIZED_IDLE"` (forced `CRANKING` when `cranking=True`); `block_test_passed` defaults `False`; `lambda_measured`/`fuel_trim`/`coc_*` pass `None` | `apps/wired/wired/composition.py::_run_gaslab` |
| `vin_dna` -> `GasLabDnaView` | read | projected DNA dataclass | Missing `engine_displacement_liters` defaults `2.0`, `cylinder_count` `4`, `number_of_banks` `1`, `euro_emission_category` `"UNKNOWN"`, `has_catalyst` `True`; `TURBOCHARGED`/`SUPERCHARGED` -> `"forced"` | `apps/wired/wired/composition.py::_build_gas_dna_view` |
| `COMGasLabPayload.{chemical_state,gas_co,gas_hc,gas_co2,gas_o2,gas_nox,lambda_chem,sample_validity}` | written | enum / % / ppm / λ / enum | Never None when S4 runs; `lambda_chem` clamped to `[0.5, 2.5]` | `labs/gaslab/gaslab/process.py::process` |
| `COMGasLabPayload.{lambda_measured,high_idle_hc,high_idle_co,high_idle_lambda,pre_post_cat_hc_delta_ppm,pre_post_cat_co_delta_pct}` | written | λ / ppm / % / λ / ppm / % | `None` when corresponding optional input absent; `high_idle_lambda` computed by Brettschneider and clamped `[0.5, 2.5]` | `apps/wired/wired/composition.py::_run_gaslab` |

### S5 — OBDLab (`_run_obdlab`)

| field | read or written | unit | None handling | file::function |
|---|---|---|---|---|
| `obd_inputs` (+ `active_dtcs` backfilled by `_with_user_dtcs`) | read | mixed OBD PIDs + C2..C9 raw channels | S5 skipped (`obd_output=None`) when `obd_inputs is None`; `_with_user_dtcs` merges `dtc.raw_dtcs` if `obd.active_dtcs` absent/empty | `apps/wired/wired/composition.py::_run_obdlab` |
| `vin_dna` -> `ObdLabDnaView` | read | projected DNA model | `SUPERCHARGED` -> `TURBOCHARGED`; `WIDEBAND_AFR`/`WIDEBAND_LAMBDA` -> `WIDEBAND_LINEAR`; `NARROWBAND`/`NONE` -> `NARROWBAND_0_TO_1V`; displacement `0.0` -> `None` | `apps/wired/wired/composition.py::_build_obd_dna_view` |
| `COMOBDLiveDataPayload.{engine_warmed,total_trim_correction_delta,rpm_state_bucket,trim_analytics_gate}` | written | bool / % / enum / enum | Never None when S5 runs; thermal gate (`ECT < 75 °C`) freezes `total_trim_correction_delta=0.0` and sets `rpm_state_bucket=COLD_OPEN_LOOP_INVALID` | `labs/obdlab/obdlab/core/sensor_signal_translator.py::SensorSignalTranslator.translate` |
| `COMOBDLiveDataPayload.{control_module_voltage_v,shrtft1,longft1,shrtft2,longft2,mass_airflow_gps,coolant_temp_c,normalized_obd_lambda,fuel_system_status,freeze_frame_pids}` | written | V / % / g/s / °C / λ / enum / model | `shrtft2`/`longft2` forced `None` when `number_of_banks != 2`; `normalized_obd_lambda` is `None` when thermal gate freezes analytics; `control_module_voltage_v` defaults to `14.0` V when absent | `labs/obdlab/obdlab/core/sensor_signal_translator.py::SensorSignalTranslator.translate` |
| `COMOBDLiveDataPayload.<32 raw C2..C9 numeric channels + 3 booleans>` | written (bypassing OBDLab) | %, ratio, g/s, kPa, V, λ, count, bool | Parsed via `_raw_obd_value` (`None` when absent/blank); 3 booleans copied directly via `obd_inputs.get(...)` | `apps/wired/wired/composition.py::_run_obdlab` |

### S6 — DTCLab (`_run_dtclab`)

| field | read or written | unit | None handling | file::function |
|---|---|---|---|---|
| `dtc_inputs.{raw_dtcs,raw_freeze_frame,raw_mode06,codes_cleared,active_mil,mil_flashing}` | read | code lists / PID dict / margin % / bools | S6 skipped (`dtc_output=None`) when `dtc_inputs is None`; missing sub-dicts default `{}`; booleans default `False` | `apps/wired/wired/composition.py::_run_dtclab` |
| `vin_dna` -> `DtcLabDnaView \| None` | read | projected DNA model | Returns `None` (treated as `confidence == NONE`) if any of `has_catalyst`, `egr_equipped`, `model_year`, `air_metering_strategy`, `resolved_horizon` is missing/unmapped | `apps/wired/wired/composition.py::_build_dtc_dna_view` |
| `COMDTCLabPayload.{active_mil,mil_flashing,confirmed_dtcs,pending_dtcs,permanent_dtcs,routing_tags,mode_06_monitors,historical_fault_context,freeze_frame}` | written | bools / code lists / tag enums / monitor map / enum / model | Empty lists/dicts when absent; `freeze_frame` always present with 12 mandatory PIDs, 7 optional (`None` if omitted), and 7 derived boolean flags | `labs/dtclab/dtclab/core/data_fusion_sanitizer.py::DataFusionSanitizer.sanitize` |

### S7 — COMLab (`LabPipelineAggregator.process`)

| field | read or written | unit | None handling | file::function |
|---|---|---|---|---|
| `OrchestratorInboundRequest.{metadata,gas_lab_output,obd_live_data,dtc_lab_output,symptom_dna,downstream_trim_role,has_catalyst,user_input_echo_audit}` | read | Pydantic mirror models | `gas_lab_output=None` allowed only when `symptom_dna.environmental_conditions.engine_state == "will_not_start"`; `obd_live_data`/`dtc_lab_output` may be `None`; missing `user_input_echo_audit` gets empty sentinel | `labs/comlab/comlab/core/lab_pipeline_aggregator.py::LabPipelineAggregator.process` |
| `execution_meta.{resolved_horizon,degradation_mode,processing_confidence_rating,vin_confidence,lab_routing_directive}` | written | enums + directive flags/reasons | Unknown `resolved_horizon` falls back to `HORIZON_MODERN`; `obd_live_data is None` or suppressed gas/OBD sets `GAS_DOMINANT`; `INVALID` gas adds `GAS_SAMPLE_INVALID` and forces `LOW_CERTAINTY` | `labs/comlab/comlab/core/lab_pipeline_aggregator.py::LabPipelineAggregator.process` |
| `diagnostic_verdict.{is_fault_detected,fault_code,fault_name,fault_family,display_headline,confidence_score,actionable_remediation,differential_siblings,abstained,abstain_reason}` | written | bool / strings / `[0,1]` / sibling list (max 5) | `abstain_reason` is `None` unless `abstained=True`; sibling `confidence_score` may be `None` for `editor_curated` entries | `labs/comlab/comlab/core/fault_atlas_router.py::FaultAtlasRouter.route` |
| `performance_analytics.{kinetic_power_loss_pct,catalyst_efficiency_index_pct,lambda_perception_delta,o2_sensor_bias_verdict,severity_level}` | written | % / % / signed Δλ / enum / enum | `catalyst_efficiency_index_pct` and `o2_sensor_bias_verdict` may be `None`; `lambda_perception_delta` is `0.0` when `gas_lab_output is None` or perception λ unavailable | `labs/comlab/comlab/core/lab_pipeline_aggregator.py::LabPipelineAggregator.process` |
| `fault_enrichment.{component_group,impacted_subsystems,mechanical_failure_mode,ui_remediation_steps,editor_severity_hint}` | written | strings / string list (1..8) / enum | `editor_severity_hint` optional (`None`); `ui_remediation_steps` always has 1..8 entries | `labs/comlab/comlab/core/fault_atlas_router.py::FaultAtlasRouter.route` |
| `user_input_echo_audit` | written (pass-through) | `UserInputEchoAudit` | Carried verbatim from request, or empty `groups=[]` sentinel if `None` | `labs/comlab/comlab/core/lab_pipeline_aggregator.py::LabPipelineAggregator._echo_pass_through` |

### S8 — UI read helpers (`apps/ui/ui_payload.py` consumed by `apps/ui/app.py`)

| field | read or written | unit | None handling | file::function |
|---|---|---|---|---|
| `verdict.{fault_code,actionable_remediation}` -> `abort_banner` | read -> written (str) | banner copy | Called in `app.py` only when `execution_meta.degradation_mode == "FATAL_INCOMPLETE"` | `apps/ui/ui_payload.py::abort_banner` |
| `analytics.severity_level` -> `severity_banner` | read -> written `(kind, text)` | Streamlit method name + copy | Raises `KeyError` on unknown literal; called only when not `FATAL_INCOMPLETE` | `apps/ui/ui_payload.py::severity_banner` |
| `meta.lab_routing_directive` -> `routing_notices` | read -> written `list[str]` | UI info strings | `reasons=None` treated as empty tuple; emits notices for true suppression flags then gas-sample reasons | `apps/ui/ui_payload.py::routing_notices` |
| `meta.vin_confidence` -> `basic_mode_notice` | read -> written `str \| None` | UI info string | Returns `None` for `"HIGH"`, formatted notice for `"PARTIAL"` / `"NONE"` | `apps/ui/ui_payload.py::basic_mode_notice` |
| `meta.resolved_horizon` -> `horizon_meaning` | read -> written `str` | era description | Raises `KeyError` on unknown horizon string | `apps/ui/ui_payload.py::horizon_meaning` |
| `verdict.{fault_family,differential_siblings}` -> `distinct_family_siblings` | read -> written `list[DifferentialSiblingOut]` | up to 2 runner-ups | Preserves COMLab order; skips winner's family and duplicate families; never pads | `apps/ui/ui_payload.py::distinct_family_siblings` |
| `res.user_input_echo_audit` -> `input_echo_rows` | read -> written `list[tuple[str, list[tuple[str, str]]]]` | screen label + `(field, str)` rows | `None` or empty `groups` returns `[]`; `None` field value renders as `"—"` | `apps/ui/ui_payload.py::input_echo_rows` |

---

## Boundary invariants

| boundary | invariant | enforced by |
|---|---|---|
| B1 | `raw_inputs["vin"]` is always a stripped uppercase string, defaulting to `"UNKNOWNVIN0000000"` when blank. | `apps/ui/ui_payload.py::build_diagnose_payload` |
| B1 | Untouched numeric and text widgets are omitted from `raw_inputs` (never filled with `0` or fabricated defaults) except single-bank `shrtft2`/`longft2` (`None`) and `number_of_banks` (`1`). | `apps/ui/ui_payload.py::build_diagnose_payload` |
| B1 | `raw_inputs["obd"]` is emitted only when at least one non-metadata live OBD value is entered, and `raw_inputs["dtc"]` only when codes, MIL, or Mode $06 rows exist. | `apps/ui/ui_payload.py::build_diagnose_payload` |
| B1 | `raw_inputs["triage"]` is preserved whenever the technician selects a symptom regardless of whether `dna_module` is ticked. | NOT ENFORCED |
| B1 | Whole-number C9 OBD counters (`stored_dtc_count`, `pending_dtc_count`, `permanent_dtc_count`, `warmup_cycles_since_clear`, `miles_since_clear`) are emitted as `int`, not `float`. | NOT ENFORCED |
| B2 | `vin_dna["resolved_horizon"]` is always one of `HORIZON_LEGACY`, `HORIZON_ADAPTIVE`, or `HORIZON_MODERN` before any lab or `SessionMetadata` reads it. | `apps/wired/wired/composition.py::_diagnose` |
| B2 | Technician `overrides` (`upstream_o2_type`, `de_cat`, `number_of_banks` in `{1, 2}`) are applied to `vin_dna` before S3 gates and S4..S6 lab views are constructed. | `apps/wired/wired/composition.py::_diagnose` |
| B2 | `SessionMetadata.engine_displacement_liters` and `cylinder_count_decoded` are `None` whenever `vin_dna["confidence"] == "NONE"` or values fall outside `(0, 10]` L / `[2, 12]` cylinders. | `apps/wired/wired/composition.py::_build_metadata` |
| B2 | `DtcLabDnaView` is `None` (degrading DTCLab to `confidence == NONE`) whenever `has_catalyst`, `egr_equipped`, `model_year`, `air_metering_strategy`, or `resolved_horizon` is unknown or unmapped. | `apps/wired/wired/composition.py::_build_dtc_dna_view` |
| B2 | Every lab sees consistent `vin_confidence` and `resolved_horizon` for a VIN (no silent downgrade to `HORIZON_LEGACY` for an out-of-era modern VIN with `model_year=None`). | NOT ENFORCED |
| B3 | Passing `_incomplete_input` guarantees all 5 low-idle gases (`hc`, `co`, `co2`, `o2`, `nox`) are non-None unless `triage.engine_state == "will_not_start"` with all 5 absent. | `apps/wired/wired/composition.py::_incomplete_input` |
| B3 | Passing `_incomplete_input` when `obd_inputs is not None` guarantees `shrtft1`, `longft1`, `engine_rpm`, `coolant_temp_c`, the O2 key matching the active sensor type, and bank-2 trims (if `number_of_banks == 2`) are non-None. | `apps/wired/wired/composition.py::_incomplete_input` |
| B3 | Passing `_incomplete_input` when `dtc_inputs is not None` guarantees all 12 mandatory Mode $02 freeze-frame PIDs are non-None and non-blank. | `apps/wired/wired/composition.py::_incomplete_input` |
| B3 | Passing `_out_of_range_input` guarantees all 32 numeric channels in `_OBD_RAW_RANGES` and `pid_wideband_equivalence_ratio` (`[0.7, 1.3]`) are either `None`/blank or finite numbers of the expected type within bounds. | `apps/wired/wired/composition.py::_out_of_range_input` |
| B3 | Low-idle/high-idle gas values, `pre_post_cat_*_delta_*`, and the 3 boolean C3/C9 OBD flags are range- and type-checked before lab invocation so bad inputs return `FATAL_INCOMPLETE` instead of raising exceptions. | NOT ENFORCED |
| B4 | `lambda_chem` is dimensionless, within `[0.5, 2.5]`, and never `None` whenever `gas_lab_output` is present. | `labs/gaslab/gaslab/process.py::process` |
| B4 | Gas concentrations stay within physical analyser bounds (`gas_co` `0..15` %, `gas_hc` `0..20000` ppm, `gas_co2` `0..22` %, `gas_o2` `0..22` %, `gas_nox` `0..5000` ppm) and `sample_validity` is a `SampleValidity` member. | `labs/comlab/comlab/schemas/ingestion.py::GasLabPayload` |
| B4 | High-idle fields (`high_idle_hc`, `high_idle_co`, `high_idle_lambda`) are all populated only when all 5 high-idle gas readings were supplied; otherwise all three are `None`. | `apps/wired/wired/composition.py::_run_gaslab` |
| B4 | `gas_lab_output` may be `None` on `OrchestratorInboundRequest` only when `symptom_dna.environmental_conditions.engine_state == "will_not_start"`. | `labs/comlab/comlab/schemas/ingestion.py::OrchestratorInboundRequest._gas_required_unless_non_starter` |
| B5 | `total_trim_correction_delta` is in `[-200.0, 198.44]` %, `shrtft1`/`longft1`/`shrtft2`/`longft2` are in `[-100.0, 99.22]` %, and `normalized_obd_lambda` is in `[0.7, 1.3]` or `None`. | `labs/comlab/comlab/schemas/ingestion.py::OBDLiveDataPayload` |
| B5 | When `engine_warmed` is `False` (`ECT < 75 °C`), `rpm_state_bucket` is `COLD_OPEN_LOOP_INVALID`, `normalized_obd_lambda` is `None`, and `total_trim_correction_delta` is frozen at `0.0`. | `labs/obdlab/obdlab/core/sensor_signal_translator.py::SensorSignalTranslator.translate` |
| B5 | For single-bank engines (`number_of_banks != 2`), `shrtft2` and `longft2` are always `None`. | `labs/obdlab/obdlab/core/sensor_signal_translator.py::SensorSignalTranslator.translate` |
| B5 | Unmeasured `control_module_voltage_v` stays `None` rather than defaulting to a nominal `14.0` V. | NOT ENFORCED |
| B6 | Every code in `confirmed_dtcs`, `pending_dtcs`, and `permanent_dtcs` matches `^[BCPU][0-3][0-9A-F]{3}$`, and every `mode_06_monitors` key matches `^MID_[0-9A-F]{2}_TID_[0-9A-F]{2}$`. | `labs/comlab/comlab/schemas/ingestion.py::DTCLabPayload._validate_dtc_list` |
| B6 | `freeze_frame` always carries all 12 mandatory Mode $02 PIDs plus the 7 derived boolean symptom flags (`ff_*`), and `historical_fault_context` is a `HistoricalFaultContext` member. | `labs/comlab/comlab/schemas/ingestion.py::FreezeFrameRecord` |
| B6 | `dtc_lab_output.confirmed_dtcs` count is consistent with `obd_live_data.stored_dtc_count` when both are provided. | NOT ENFORCED |
| B7 | `diagnostic_verdict.confidence_score` is in `[0.0, 1.0]`, `differential_siblings` has length `<= 5`, `fault_family` is one of the 16 canonical `FaultFamilyLit` values, and `fault_enrichment.ui_remediation_steps` has `1..8` entries. | `labs/comlab/comlab/schemas/response.py::DiagnosticVerdict` |
| B7 | `distinct_family_siblings` returns at most 2 runner-ups whose `fault_family` differs from the winner and from each other, in COMLab's ranked order without padding. | `apps/ui/ui_payload.py::distinct_family_siblings` |
| B7 | An aborted session (`degradation_mode == "FATAL_INCOMPLETE"`) renders `abort_banner(verdict)` as an error banner and never falls through to `severity_banner("OPTIMAL_HEALTH")`. | `apps/ui/app.py` (top-level verdict render block, lines 956-960) |
| B7 | Every `execution_meta.resolved_horizon`, `performance_analytics.severity_level`, and `execution_meta.vin_confidence` emitted by COMLab is accepted by `horizon_meaning`, `severity_banner`, and `basic_mode_notice` without raising `KeyError`. | `labs/comlab/comlab/schemas/response.py::OrchestratorFinalUIOutput` |

---

## Trace deviations

Primary verdicts on the UI path (`build_diagnose_payload` -> `diagnose`) match P1..P3 (`era3_014` -> `NF-001` `0.93`, `era1_005` -> `LC-001` `1.0`, `era1_002` -> `MF-001` `1.0`), but the following payload and sibling differences exist between `apps/wired/v7/load_corpus.py::row_to_raw_inputs` and `apps/ui/ui_payload.py::build_diagnose_payload`:

| case | field | corpus value (`row_to_raw_inputs`) | UI value (`build_diagnose_payload`) | impact / note |
|---|---|---|---|---|
| `era1_005` | `triage.csv_primary_symptom` | absent | `"running_rough"` | `_csv_primary_symptom` synthesizes `"running_rough"` from `(rough_idle_shudder, constant_vibration_shudder)`. Boosts `MF-001` (`0.951 -> 1.0`) and `MF-002` (`0.950 -> 1.0`) in S7: winner stays `LC-001` (`1.0`), but `differential_siblings` shifts from `[EL-001 0.951, MF-001 0.951, ...]` to `[MF-001 1.0, MF-002 1.0, EL-001 0.951, ...]`. |
| `era3_014` | `triage.csv_primary_symptom` | absent | `"running_rough"` | Synthesized identically to `era1_005`; no misfire candidates boosted (`NF-001` `0.93` unchanged). |
| `era3_014`, `era1_005`, `era1_002` | `gas.coc_target_lambda_v112` | `1.001` (`era3_014`), `0.997` (`era1_005`, `era1_002`) | absent (no UI widget) | CoC targets are reference-only per `4DLab_UI_FieldMap.md` §2; S4 `GasLabPayload` output is identical on all 3 cases. |
| `era3_014`, `era1_005`, `era1_002` | `gas.coc_co_low_idle`, `gas.coc_co_high_idle` | `0.0`, `0.0` | absent (no UI widget) | No UI widget; S4 output identical on all 3 cases. |
| `era3_014`, `era1_005`, `era1_002` | `gas.lambda_2500` | `1.0` (`era3_014`), `1.15` (`era1_005`), `1.12` (`era1_002`) | absent (no UI widget) | `FieldMap.md` §6 lists a high-idle measured-λ widget, but `app.py` and `ui_payload.py` omit it, and `_run_gaslab` never reads `gas_inputs["lambda_2500"]` (GASLab recomputes `high_idle_lambda` from `reading_high`). |
| `era3_014`, `era1_005`, `era1_002` | `obd.active_dtcs` | `["P0507"]`, `["P0171"]`, `["P0300"]` | absent in S1 (no OBD DTC widget) | Backfilled by `wired.composition::_with_user_dtcs` from `dtc.raw_dtcs` before S5 OBDLab runs; S5 receives identical `active_dtcs`. |
| `era3_014`, `era1_005`, `era1_002` | `overrides.upstream_o2_type` | `overrides` absent | `{"upstream_o2_type": "NARROWBAND"}` | Both VINs decode at `PARTIAL` confidence, so UI runs in basic mode and emits a narrowband override; matches decoded `NARROWBAND`, so no downstream delta. |
| `era3_014` | `obd.miles_since_clear` | `737` (`int`, miles) | `737.0` (`float`, converted from `km_since_clear=1186`) | UI collects Mode $01 PID $31 in km and rounds `km / 1.609344`; `_raw_obd_value` coerces whole float back to `int` `737` at S5. |
| `era3_014` | `obd.{stored_dtc_count,pending_dtc_count,permanent_dtc_count,warmup_cycles_since_clear}` | `0`, `0`, `0`, `13` (`int`) | `0.0`, `0.0`, `0.0`, `13.0` (`float`) | `build_diagnose_payload` casts all C2..C9 passthroughs with `float()`; `_raw_obd_value` coerces whole floats back to `int` at S5. |
| `era3_014`, `era1_005`, `era1_002` | `obd.shrtft2`, `obd.longft2` | absent | `null`, `null` | UI emits explicit `None` placeholders for 1-bank engines; OBDLab emits `None` in both paths. |
| `era3_014`, `era1_005`, `era1_002` | `gas.block_test_passed` / `dtc.codes_cleared` | `false` / absent | absent / `false` | `_run_gaslab` and `_run_dtclab` both default absent booleans to `False`; no behavioural difference. |

---

## Defect classes

The seven defect classes audited across T-AUD-671..678 and how to find each in this codebase:

1. **Wrong branch or operator:** Compare every `if`/`elif` threshold and comparison operator (`<` vs `<=`, `and` vs `or`, negated flags, sign inversions) against the lab wiki formulas and boundary tables, especially where two competing families or rules overlap.
2. **Unit or scale mismatch:** Trace physical quantities across every boundary (km vs miles in `km_since_clear`, AFR vs λ in `WIDEBAND_AFR`, `%` vs ratio in trims/loads/CO/O2, kPa gauge vs absolute, ppm vs `%` in HC/NOx, °C vs °F) and check every conversion constant and range table for agreement.
3. **None or missing input treated as a value:** Search for `or 0`, `or 0.0`, `or 4`, `or 2.0`, `.get(k, <literal>)`, truthiness checks (`if val:`) that confuse `0`/`False` with `None`, and fields defaulted inside a lab (such as `control_module_voltage_v = 14.0`) that bypass abstention or fire healthy/faulty gates.
4. **Dead or unreachable path:** Check for fields computed by an upstream lab and dropped at `composition.py` (unmirrored fields), rule branches shadowed by an earlier `if`/`elif` or higher-priority rule, config flags permanently `False` in production (`enable_fatal_gates`, `enable_vpwr_gate`, `enable_delta_v2`), and UI widgets omitted or gated off.
5. **Contract drift between producer and consumer:** Diff enum members, literal sets, field names, Pydantic bounds, and optionality between each producer (`ui_payload.py`, lab schemas, `vinlab`/`dnalab`/`symptomlab`) and its downstream mirror (`composition.py`, `comlab/schemas/`, `registry/shim/payload_mirrors.py`, `app.py`).
6. **Silent fallback that invents success:** Inspect every `except` block, fallback builder (`_build_fallback_vin_dna`, `HORIZON_MODERN` default, `NARROWBAND_0_TO_1V` default, `severity_level="OPTIMAL_HEALTH"` in `abort_incomplete`), and partial-input drop (e.g., partial high-idle gas ignored, invalid DTC tokens silently dropped in `build_diagnose_payload`) for paths that convert missing/bad data into a confident verdict.
7. **Order and tie-break effects:** Audit rule evaluation order, priority waterfalls, post-scoring boosts (`symptom_prior`, `tag_discriminator`, `delta_engine`), margin abstention checks, and sort keys (`sorted(..., key=...)`) when multiple candidates tie (e.g., `LC-001` vs boosted `MF-001` both at `1.0` in `era1_005`).

---

## Reading list

Production line counts measured on `a75d5ca2` (2026-12-14, tests/docs/wiki/graph/archive excluded) with:

```powershell
C:/4DApp/.venv/Scripts/python.exe -X utf8 -c "from pathlib import Path; excl={'tests','__pycache__','archive','docs','wiki','graph'}; cnt=lambda ps,ext='.py': (lambda fs: (len(fs), sum(len(f.read_text(encoding='utf-8',errors='replace').splitlines()) for f in fs)))([f for p in ps for f in ([Path(p)] if Path(p).is_file() else sorted(Path(p).rglob(f'*{ext}'))) if f.is_file() and not (set(f.parts)&excl) and not f.name.startswith('test_')]); areas=[('T-AUD-671',['labs/comlab/comlab'],'.py'),('T-AUD-672 (py)',['labs/comlab/registry'],'.py'),('T-AUD-672 (rules)',['labs/comlab/registry/rules'],'.json'),('T-AUD-673',['labs/gaslab/gaslab'],'.py'),('T-AUD-674',['labs/obdlab/obdlab'],'.py'),('T-AUD-675',['labs/dtclab/dtclab'],'.py'),('T-AUD-676 (wired)',['apps/wired/wired'],'.py'),('T-AUD-676 (contracts)',['labs/gaslab/gaslab/contracts.py','labs/gaslab/gaslab/dna_view.py','labs/obdlab/obdlab/schemas','labs/dtclab/dtclab/schemas','labs/comlab/comlab/schemas','labs/vinlab/vinlab/models.py','labs/dnalab/dnalab/models.py','labs/symptomlab/symptomlab/models.py'],'.py'),('T-AUD-677 (live)',['apps/ui/app.py','apps/ui/ui_payload.py'],'.py'),('T-AUD-677 (all)',['apps/ui'],'.py'),('T-AUD-678',['labs/vinlab/vinlab','labs/dnalab/dnalab','labs/symptomlab/symptomlab'],'.py')]; print('\n'.join(f'{k}: {n} files, {l} lines' for k,ps,e in areas for n,l in [cnt(ps,e)]))"
```

| Row | Area | Paths | Production lines (measured today) | Owned boundaries | Leads from T-AUD-670 traces (R6) |
|---|---|---|---|---|---|
| `T-AUD-671` | COMLab core | `labs/comlab/comlab/` (16 `.py` files) | 4,232 lines | B4, B5, B6, B7 | `era1_005` UI trace boosts `MF-001`/`MF-002` to `1.0` tying winner `LC-001` (`1.0`) without triggering margin abstention; `abort_incomplete` emits `severity_level="OPTIMAL_HEALTH"`; `enable_fatal_gates`, `enable_vpwr_gate`, `enable_delta_v2` all default `False`. |
| `T-AUD-672` | COMLab registry | `labs/comlab/registry/` (8 `.py` files) + `labs/comlab/registry/rules/*.json` (16 rule JSON files) | 3,574 `.py` lines + 4,089 rule JSON lines | B4, B5, B6 | `era3_014` carries confirmed DTC `P0507` + `active_mil=True` alongside `obd.stored_dtc_count=0` and still resolves `NF-001` (`0.93`) — audit C9 `HealthConfirmationState` precedence over `dtc_lab_output.confirmed_dtcs` and `active_mil`. |
| `T-AUD-673` | GASLab | `labs/gaslab/gaslab/` (12 `.py` files) | 2,147 lines | B2, B4 | Healthy `era3_014` (`co=0.3, co2=13.5, hc=180, o2=0.6, nox=45, λ=1.013`) and lean `era1_005` both classify as `chemical_state="VVT_FAILURE"`, while lean-λ misfire `era1_002` (`λ=1.112, o2=3.2`) classifies as `RICH_MISFIRE`; verify `rule_engine.py` waterfall order and thresholds. |
| `T-AUD-674` | OBDLab | `labs/obdlab/obdlab/` (16 `.py` files) | 2,171 lines | B2, B5 | `SensorSignalTranslator.translate` silently defaults absent `control_module_voltage_v` to `14.0` V (`sensor_signal_translator.py:258`), inventing a healthy rail voltage for COMLab's VPWR gate; also defaults `calculated_engine_load_pct=0.0`, `intake_air_temp_c=25.0`, `throttle_pos_pct=0.0`. |
| `T-AUD-675` | DTCLab | `labs/dtclab/dtclab/` (16 `.py` files) | 1,674 lines | B2, B6 | Verify `dna_view=None` fallback behaviour (hit on `era3_014` because `model_year=None` causes `_build_dtc_dna_view` to return `None`) and `routing_tags` / `historical_fault_context` edge cases. |
| `T-AUD-676` | Wired composition & lab contracts | `apps/wired/wired/` (4 `.py` files) + lab contract/schema modules (`gaslab/{contracts,dna_view}.py`, `obdlab/schemas/`, `dtclab/schemas/`, `comlab/schemas/`, `{vinlab,dnalab,symptomlab}/models.py`; 19 `.py` files) | 998 lines (`apps/wired/wired/`) + 3,090 lines (lab contracts) | B1, B2, B3, B4, B5, B6 | S3 `_out_of_range_input` checks only `_OBD_RAW_RANGES` + wideband λ — low/high gas values, `pre_post_cat_*_delta_*`, and 3 C3/C9 OBD booleans bypass S3 and can raise raw exceptions in S4/S5; `_build_gas_dna_view` defaults missing displacement/cylinders to `2.0`/`4` even when `confidence == "NONE"`; `_build_dtc_dna_view` drops DNA to `None` on `era3_014` while GASLab/OBDLab keep `PARTIAL`. |
| `T-AUD-677` | UI | `apps/ui/app.py`, `apps/ui/ui_payload.py` (plus `apps/ui/_sample_app_reference.py` reference file) | 2,574 live lines (3,769 total `.py` in `apps/ui/`) | B1, B7 | `build_diagnose_payload` gates `triage` on `if widgets.get("dna_module"):` (`ui_payload.py:1060`), dropping symptom triage in basic/no-DNA runs; C9 int counters emitted as `float`; `_csv_primary_symptom` injects `"running_rough"` even when corpus left it blank (`era1_005` sibling shift); `gas_lambda_2500` widget documented in `FieldMap.md` §6 is absent in `app.py`/`ui_payload.py`. |
| `T-AUD-678` | VINLab, DNALab, SymptomLab | `labs/vinlab/vinlab/`, `labs/dnalab/dnalab/`, `labs/symptomlab/symptomlab/` (17 `.py` files) | 2,412 lines | B2 | `era3_014` VIN `WDD1770441J098476` (2018 Mercedes-Benz, Euro 6) decodes with `confidence="PARTIAL"`, `model_year=None`, `euro_emission_category=None`, `engine_displacement_liters=2.0`, AND `resolved_horizon="HORIZON_LEGACY"` — audit `vinlab/overlay/horizon.py` and `decoder.py` default horizon/displacement when year/Euro is unknown. |
