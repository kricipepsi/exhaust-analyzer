# OBDLab G1: split plan (T-AUD-1349)

Base: `5e3c6ee3`. All cuts were made in copies under `C:/4DApp/recheck/scratch/t1349/trees/`; no tracked file changed.

**Result.** G1 splits into 8 ordered rows. After all 8, on a copy: OBDLab 492 passed (from 675), wired 401 passed (from 403), v7 125/270 with
0 of 586 records moved. Production loses about 800 lines. Seven loader inputs, Gates 5 and 6, and the `freeze_frame_pids` field stay.

Three facts change the plan of `g1.diff`:
1. **The gate count is a trap.** `sensor_signal_translator.py` compares `len(gates_passed) == 3`. Delete a Physics gate without the count and every
   trim gate becomes `SEMANTIC_ERROR`: 62 of 586 v7 records move and accuracy falls to 110/270 (`a_VSSnc`, `a_PG4nc`).
2. **`freeze_frame_pids` is not a free cut.** The loader sends it, and the payload field is its only type check. Without the field, `[1]` goes from a
   refusal to a green NF-001 (`a_FF`). `g1.diff` cuts it; this plan keeps it.
3. **One anti-regression gate loses its basis with the VE engine** (question Q1). It needs a ruling before row 2.

Tools, all in `C:/4DApp/recheck/scratch/t1349/`: `units.py <tree> <UNIT>...` (production cuts), `rows.py <k>` (rows 1..k with the test migration),
`measure.py <tree> [quick|full|light|compat]`, `loader_probe.py`, `cmp.py`, `readers.py`. Trees `r1` to `r8` hold each finished row, so a diff of
`trees/r<k-1>` and `trees/r<k>` is the row's change.

## 1. Units

`O/` = `labs/obdlab/obdlab/`. A unit's name is its method in `units.py`. "Reader" is a production caller that reads the output; "sender" is one that sets the input.

| unit | what goes | files and functions | reader or sender |
|---|---|---|---|
| LIN | `w_theo`, `sensor_error_delta`, `LinearityAccumulator` | `O/core/maf_linearity.py` (file); `O/core/sensor_signal_translator.py::LinearityAccumulator`, `::translate` (the `accumulator` argument, the two-point block); `O/__init__.py`; `O/core/__init__.py`; `O/schemas/payload.py` | none |
| VE | `ve_pct`, `ve_validity`, `maf_status`, `map_status`, 3 enums, `AirMeteringStrategyError` | `O/core/ve_engine.py` (file); `translate` step [4] and `sanitized["induction_type"]`; `O/schemas/vocabulary.py::VEValidity`, `::NodeMAFStatus`, `::NodeMAPStatus`; `O/core/exceptions.py`; both `__init__.py`; `payload.py` | none |
| DNA | `engine_displacement_liters`, `air_metering_strategy`, `induction_type`, 2 enums | `O/schemas/dna_view.py`; `O/schemas/__init__.py`; `apps/wired/wired/composition.py::_build_obd_dna_view` | sent by composition; read only by LIN and VE |
| LPD | `lambda_perception_delta`, input `commanded_equivalence_ratio` | `translate` (the delta block); `payload.py` | no reader, no sender. COMLab and the UI read COMLab's own field of the same name |
| BANK | `total_trim_correction_delta_b2`, `per_bank_trim_delta` | `O/core/trim_vector_aggregator.py::aggregate`; `translate`; `payload.py` | none. The bank-2 null and finite checks stay |
| O2F | `o2_failure_mode`, `O2FailureMode`, the wideband offset branch | `O/core/o2_normalizer.py::normalize`, `::_narrowband_to_lambda`, `::_wideband_passthrough`, `::_wideband_nb_sim_to_lambda`; `vocabulary.py`; `translate`; `payload.py` | none. `fl_tasks/capture_upstream_evidence.py:149` asks the COMLab mirror for it, which has no such field already |
| LOAD, IAT, TPS, MIS, CELL | output fields `calculated_engine_load_pct`, `intake_air_temp_c`, `throttle_pos_pct`, `per_cylinder_misfire_counts`, `ltft_cell_vector` | `payload.py`; `translate` (keyword) | none. The inputs stay (section 2) |
| MAP | output field `manifold_vacuum_kpa` | the same | **one tool**: `audit_tasks/testcsv_v7/check_case.py:61` reads the field's bounds |
| FF | output field `freeze_frame_pids` | the same | no reader, but **kept** (section 2) |
| UNITS | conversions `_f`, `_psi`, `_inhg`, `_lbmin` | `O/core/pid_ingestion_validator.py::_apply_unit_conversions`, `_UNIT_CONVERSIONS`, 2 constants | no sender |
| VSS | Physics_Gate_1, input `vss` | `O/core/semantic_consistency_checker.py::_physics_gate_1`; the count in `translate` | no sender |
| PG4 | Physics_Gate_4 | `::_physics_gate_4`, `_TRIM_MIN`, `_TRIM_MAX`; the count in `translate` | repeats the validator bounds: `shrtft1=150` is refused before and after |
| G8 | trim Gate 8, `SEMANTIC_ERROR`, `gates_passed`, 2 `sanitized` keys | `O/core/analytics_preconditions.py::evaluate`; `semantic_consistency_checker.py::evaluate`; `translate`; `vocabulary.py` | cannot fire: a failed Physics gate raises first |
| DFCO | trim Gate 7, `DFCO_ACTIVE`, input `dfco_active` | `analytics_preconditions.py::evaluate`; `vocabulary.py`; `o2_normalizer.py` (gone after O2F) | no sender |

Readers. Production has one `translate()` call, `composition.py:739`:
```
$ python readers.py
fields 32 read 14 ['control_module_voltage_v', 'coolant_temp_c', 'engine_warmed', 'fuel_system_status', 'longft1', 'longft2', 'mass_airflow_gps',
 'normalized_obd_lambda', 'o2_normalization_mode', 'rpm_state_bucket', 'shrtft1', 'shrtft2', 'total_trim_correction_delta', 'trim_analytics_gate']
unread ['engine_rpm', 'calculated_engine_load_pct', 'manifold_vacuum_kpa', 'total_trim_correction_delta_b2', 'per_bank_trim_delta',
 'lambda_perception_delta', 've_pct', 've_validity', 'maf_status', 'map_status', 'o2_failure_mode', 'freeze_frame_pids', 'intake_air_temp_c',
 'throttle_pos_pct', 'per_cylinder_misfire_counts', 'ltft_cell_vector', 'w_theo', 'sensor_error_delta']

$ grep -rnE "SensorSignalTranslator|OBDLivePayload|_run_obdlab\(" --include=*.py apps labs scripts app.py | grep -vE "^labs/obdlab/|/tests/"
apps/wired/audit_tasks/testcsv_v7/check_case.py:54-62   _field_bounds(OBDLivePayload, ...), line 61 "manifold_vacuum_kpa"
apps/wired/fl_tasks/capture_upstream_evidence.py:148    _run_obdlab(...)
apps/wired/v7/load_corpus.py:394                        _run_obdlab(...)
apps/wired/wired/composition.py:57, 243, 736, 739       (comment lines left out)
```

Senders (number of lines with the quoted key, `grep -c '"<key>"'`):
```
vss, dfco_active, commanded_equivalence_ratio, coolant_temp_f, intake_air_temp_f, manifold_vacuum_inhg, manifold_vacuum_psi, mass_airflow_lbmin:
                              load_corpus 0   ui_payload 0   app 0   composition 0
throttle_pos_pct              load_corpus 1   ui_payload 1 (freeze frame only)   composition 1 (freeze frame only)
intake_air_temp_c             load_corpus 1   ui_payload 1 (freeze frame only)   composition 1 (freeze frame only)
drive_cycles_since_clear      load_corpus 1   ui_payload 0   composition 0
manifold_vacuum_kpa           load_corpus 2   ui_payload 0   composition 0
per_cylinder_misfire_counts   load_corpus 2   ui_payload 0   composition 0
ltft_cell_vector              load_corpus 2   ui_payload 0   composition 0
freeze_frame_pids             load_corpus 1   ui_payload 0   composition 0
```

**Dependencies.** LIN goes before VE, and both go before DNA. VE alone leaves a call to a deleted class:
```
$ ruff check --select F trees/a_VEalone/labs/obdlab/obdlab
core\sensor_signal_translator.py:205:25: F821 Undefined name `VEEngine`
```
The other units are independent, apart from the gate count shared by VSS, PG4 and G8.

## 2. Kept

Reason for every line: `load_corpus.py` accepts the input, and without the code a refusal or an abstain changes. v7 cannot show this, because the columns
are empty or nearly empty (filled rows of 314: drive cycles 0, throttle 0, intake temperature 0, misfire 0, cells 0, freeze frame 0, manifold pressure 4, load 82).
The probe is CASE-009, a healthy car, through the real loader and `diagnose()`, one cell changed. Basic and full mode gave the same change; basic is shown.
```
$ python loader_probe.py trees/<copy> logs/<copy>/probe.json ; python cmp.py
[a_FF] freeze_frame_pids_json=[1]|BASIC: EXC ValidationError: 1 validation error for OBDLivePayload -> NF-001 0.93 OPTIMAL_HEALTH
[a_UNITS] raw manifold_vacuum_inhg=40|BASIC: EXC PIDValidationError: manifold_vacuum_inhg=40 converts to non-positi -> NF-001 0.93 OPTIMAL_HEALTH
[a_VSS] raw vss=50 rpm=300|BASIC: EXC SemanticConsistencyError: Physics_Gate_1: vehicle moving (VSS=50 k -> NF-001 0.93 OPTIMAL_HEALTH
[a_DFCO] raw dfco_active=True|BASIC: OPTIMAL_HEALTH~ 0.0 NOT_ASSESSED -> NF-001 0.93 OPTIMAL_HEALTH
[k_GATE5] drive_cycles_since_clear=0|BASIC: OPTIMAL_HEALTH~ 0.0 NOT_ASSESSED -> NF-001 0.93 OPTIMAL_HEALTH
[k_WOT] throttle_pos_pct=95|BASIC: OPTIMAL_HEALTH~ 0.0 NOT_ASSESSED -> NF-001 0.93 OPTIMAL_HEALTH
[k_TPSB] throttle_pos_pct=150|BASIC: EXC PIDValidationError: throttle_pos_pct=150.0 outside bounds [0.0, 10 -> OPTIMAL_HEALTH~ 0.0 NOT_ASSESSED
[k_IATB] intake_air_temp_c=200|BASIC: EXC PIDValidationError: intake_air_temp_c=200.0 outside bounds [-40.0, -> NF-001 0.93 OPTIMAL_HEALTH
[k_MAPB] manifold_vacuum_kpa=300|BASIC: EXC PIDValidationError: manifold_vacuum_kpa=300.0 outside bounds [0.0, -> NF-001 0.93 OPTIMAL_HEALTH
[k_MISV] per_cylinder_misfire_counts_json={"0": 5}|BASIC: EXC PIDValidationError: per_cylinder_misfire_counts: cylinder index mu -> NF-001 0.93 OPTIMAL_HEALTH
[k_CELLV] ltft_cell_vector_json={"1": 150.0}|BASIC: EXC PIDValidationError: ltft_cell_vector: LTFT for cell 1 must be betw -> NF-001 0.93 OPTIMAL_HEALTH
```
- **Gate 5** (`drive_cycles_since_clear`) and `CODES_RECENTLY_CLEARED`: `analytics_preconditions.py::evaluate`. Without it, 0 drive cycles turns green (`k_GATE5`).
- **Gate 6** (`throttle_pos_pct`) and `WOT_ACTIVE`: without it, 95 % throttle turns green (`k_WOT`).
- **Bounds rows** `manifold_vacuum_kpa`, `intake_air_temp_c`, `throttle_pos_pct` in `physical_sensor_bounds.json`: without the first two, an impossible value turns green.
  Without the third, 150 % throttle goes from a refusal to an abstain, because Gate 6 catches it.
- **`_validate_per_cylinder_misfire_counts`** and **`_validate_ltft_cell_vector`** in `pid_ingestion_validator.py`: without them a bad entry turns green.
- **`freeze_frame_pids`** output field: its `dict` type is the only check of that input (`a_FF`).
- **`calculated_engine_load_pct`** and **`mass_airflow_gps`** inputs: `state_bucketing.py::compute_bucket` reads the first, COMLab the second. `g1.diff` keeps both.

After row 6 the kept inputs are validated and then not passed on. That is the ruling's intent: the check stays, the unread copy goes.

## 3. Per unit, measured on a copy at HEAD

`python units.py <copy> <cut>`, then `python measure.py <copy> quick` and `python measure.py <copy> full` (`light` for the copies with wired NOT RUN).
The table is the output of `python table.py`. Only the shared fixtures (`tests/conftest.py`, `tests/fixtures/descriptor.py`) were migrated here. Without that step
one deleted name stops the whole suite at collection, which is how 368 broken tests looked like one block.

| copy | cut | obdlab | wired | v7 accuracy | v7 records moved |
|---|---|---|---|---|---|
| `base` | none | 675 passed | 340 passed | 125/270 | 0 of 586 |
| `u0` | none (slim copy) | 675 passed | 403 passed | 125/270 | 0 of 586 |
| `a_LIN` | LIN | 2 errors; with stand-ins: 13 failed, 662 passed | 403 passed | 125/270 | 0 of 586 |
| `a_LIN_VE` | LIN VE | 16 errors; with stand-ins: 89 failed, 557 passed, 29 errors | 403 passed | 125/270 | 0 of 586 |
| `a_LIN_VE_DNA` | LIN VE DNA | 23 errors; with stand-ins: 92 failed, 554 passed, 29 errors | 7 errors | 125/270 | 0 of 586 |
| `a_LPD` | LPD | 10 failed, 665 passed | 403 passed | 125/270 | 0 of 586 |
| `a_BANK` | BANK | 9 failed, 666 passed | 403 passed | 125/270 | 0 of 586 |
| `a_O2F` | O2F | 10 errors; with stand-ins: 77 failed, 598 passed | 403 passed | 125/270 | 0 of 586 |
| `a_LOAD` | LOAD | 12 failed, 663 passed | 403 passed | 125/270 | 0 of 586 |
| `a_MAP` | MAP | 7 failed, 668 passed | 403 passed | 125/270 | 0 of 586 |
| `a_IAT` | IAT | 7 failed, 668 passed | 403 passed | 125/270 | 0 of 586 |
| `a_TPS` | TPS | 7 failed, 668 passed | 403 passed | 125/270 | 0 of 586 |
| `a_FF` | FF | 3 failed, 672 passed | 403 passed | 125/270 | 0 of 586 |
| `a_MIS` | MIS | 2 failed, 673 passed | 403 passed | 125/270 | 0 of 586 |
| `a_CELL` | CELL | 2 failed, 673 passed | 403 passed | 125/270 | 0 of 586 |
| `a_UNITS` | UNITS | 59 failed, 616 passed | 403 passed | 125/270 | 0 of 586 |
| `a_VSS` | VSS | 8 failed, 667 passed | 403 passed | 125/270 | 0 of 586 |
| `a_VSSnc` | VSS_NOCOUNT | 42 failed, 633 passed | NOT RUN | 110/270 | 62 of 586 |
| `a_PG4` | PG4 | 5 failed, 670 passed | 403 passed | 125/270 | 0 of 586 |
| `a_PG4nc` | PG4_NOCOUNT | 39 failed, 636 passed | NOT RUN | 110/270 | 62 of 586 |
| `a_G8` | G8 | 13 failed, 662 passed | 403 passed | 125/270 | 0 of 586 |
| `a_DFCO` | DFCO | 4 failed, 671 passed | 403 passed | 125/270 | 0 of 586 |
| `k_MISV` | K_MISV | 24 failed, 651 passed | NOT RUN | 125/270 | 0 of 586 |
| `k_CELLV` | K_CELLV | 17 failed, 658 passed | NOT RUN | 125/270 | 0 of 586 |
| `k_MAPB` | K_MAPB | 18 failed, 657 passed | NOT RUN | 125/270 | 0 of 586 |
| `k_IATB` | K_IATB | 17 failed, 658 passed | NOT RUN | 125/270 | 0 of 586 |
| `k_TPSB` | K_TPSB | 17 failed, 658 passed | NOT RUN | 125/270 | 0 of 586 |
| `k_WOT` | K_WOT | 5 failed, 670 passed | 403 passed | 125/270 | 0 of 586 |
| `k_GATE5` | K_GATE5 | 3 failed, 672 passed | 403 passed | 125/270 | 0 of 586 |

- "errors" are files that stop at collection because they import a deleted name. "With stand-ins" repeats the run with `ob_compat.py`, so that each test reports.
- `base` ran only `apps/wired/tests` (340); every other copy also ran `v7/tests` (+63 = 403).
- `a_LIN_VE_DNA`: all 7 wired errors are one import, `InductionType` in `tests/test_composition.py:7`; six files import from that file.
- `a_*nc` cuts the gate but leaves `== 3`. `k_*` cuts a kept input, to show what the keep buys.
- wired is NOT RUN for `a_VSSnc`, `a_PG4nc`, `k_MISV`, `k_CELLV`, `k_MAPB`, `k_IATB` and `k_TPSB`: none is proposed, and the time went to the rows.
- v7 cases that move: only in `a_VSSnc` and `a_PG4nc`, 62 records each (for example `era2_016`, `era2_019`, both modes).
- Loader probe unchanged for `a_LIN`, `a_LIN_VE`, `a_LIN_VE_DNA`, `a_LPD`, `a_BANK`, `a_O2F`, `a_LOAD`, `a_MAP`, `a_IAT`, `a_TPS`, `a_MIS`, `a_CELL`, `a_PG4`, `a_G8`. It uses narrowband cars only, so it does not exercise the wideband part of LPD and O2F.

Failing tests per unit (`xN` = parametrised cases; paths from `labs/obdlab/tests/`):

- **`a_LIN` (LIN)**: `unit/test_maf_linearity.py::test_calculate_w_theo`; `unit/test_maf_linearity.py::test_calculate_sensor_error_delta_clean`; `unit/test_maf_linearity.py::test_calculate_sensor_error_delta_dirty`; `unit/test_maf_linearity.py::test_translator_two_point_guard`; `unit/test_maf_linearity.py::test_translator_none_on_missing_dna`; `unit/test_maf_linearity.py::test_translator_none_on_alternative_strategy`; `unit/test_maf_linearity.py::test_emitter_discipline`; `unit/test_maf_linearity.py::test_translator_stateless_isolation`; `unit/test_payload.py::test_canonical_construction_round_trip`; `unit/test_t_aud_674_d14_maf_zero_w_theo.py::test_zero_w_theo_abstains` x3; `unit/test_t_aud_674_d14_maf_zero_w_theo.py::test_positive_w_theo_computes`
- **`a_LIN_VE` (LIN VE)**: `integration/test_pipeline_smoke.py::test_smoke_cold_engine_none_dna`; `pid_logset/test_pid_logset_wiring_gate.py::test_pid_logset_case` x41; `pid_logset/test_pid_logset_wiring_gate.py::test_coverage_matrix_and_aggregate_rate`; `regression/test_obdlab_regression.py::TestOBDLabRegression::test_regression_case` x6; `test_t_aud_674_d6.py::test_zero_displacement_abstains` x3; `test_t_aud_96_ve_skew.py::test_ve_skew_cutoff_is_85`; `unit/test_maf_linearity.py::test_calculate_w_theo`; `unit/test_maf_linearity.py::test_calculate_sensor_error_delta_clean`; `unit/test_maf_linearity.py::test_calculate_sensor_error_delta_dirty`; `unit/test_maf_linearity.py::test_translator_two_point_guard`; `unit/test_maf_linearity.py::test_translator_none_on_missing_dna`; `unit/test_maf_linearity.py::test_translator_none_on_alternative_strategy`; `unit/test_maf_linearity.py::test_emitter_discipline`; `unit/test_maf_linearity.py::test_translator_stateless_isolation`; `unit/test_payload.py::test_canonical_construction_round_trip`; `unit/test_payload.py::test_ve_validity_unknown_when_analytics_frozen`; `unit/test_sensor_signal_translator.py::test_warm_idle_high_dna`; `unit/test_sensor_signal_translator.py::test_null_dna_still_emits_payload`; `unit/test_sensor_signal_translator.py::test_cold_engine_bucket_override`; `unit/test_sensor_signal_translator.py::test_iat_tps_inputs_and_ground_trace`; `unit/test_t_aud_674_d14_maf_zero_w_theo.py::test_zero_w_theo_abstains` x3; `unit/test_t_aud_674_d14_maf_zero_w_theo.py::test_positive_w_theo_computes`; `unit/test_t_aud_674_d5_ve_validity_args.py::test_idle_collapse_fires_from_bucket_argument`; `unit/test_t_aud_674_d5_ve_validity_args.py::test_sensor_skew_fires_for_naturally_aspirated`; `unit/test_t_aud_674_d5_ve_validity_args.py::test_sensor_skew_not_for_turbo`; `unit/test_t_aud_674_d7_ve_no_iat.py::test_no_iat_abstains` x3; `unit/test_t_aud_674_d7_ve_no_iat.py::test_with_iat_computes` x3; `unit/test_t_aud_690_ve_inputs.py::test_r1_iat_zero_uses_zero_c_not_25c`; `unit/test_t_aud_690_ve_inputs.py::test_r2_zero_map_or_maf_at_running_rpm_is_unknown`; `unit/test_t_aud_690_ve_inputs.py::test_r3_out_of_bound_ve_returns_unknown_and_warns`; `unit/test_t_aud_690_ve_inputs.py::test_r4_maf_contamination_stress_idle_only`; `unit/test_ve_engine.py::test_expected_ve_known_entries`; `unit/test_ve_engine.py::test_module_constants`; `unit/test_ve_strategy_error.py::test_new_unknown_strategy_is_obdlab_error`; `unit/test_ve_strategy_error.py::test_new_error_has_its_own_class`; `unit/test_ve_strategy_error.py::test_pin_no_dna_view_still_computes`; `unit/test_ve_engine.py::test_dual_branch_typical`; `unit/test_ve_engine.py::test_map_only_branch_typical`; `unit/test_ve_engine.py::test_maf_only_branch_typical`; `unit/test_ve_engine.py::test_dual_high_rpm`; `unit/test_ve_engine.py::test_dual_low_rpm_idle`; `unit/test_ve_engine.py::test_dual_cold_iat`; `unit/test_ve_engine.py::test_dual_hot_iat`; `unit/test_ve_engine.py::test_dual_small_displacement`; `unit/test_ve_engine.py::test_map_only_low_rpm`; `unit/test_ve_engine.py::test_map_only_missing_map`; `unit/test_ve_engine.py::test_maf_only_missing_maf`; `unit/test_ve_engine.py::test_maf_only_zero_rpm`; `unit/test_ve_engine.py::test_dual_missing_map_returns_unknown`; `unit/test_ve_engine.py::test_dual_missing_displacement_returns_unknown`; `unit/test_ve_engine.py::test_no_dna_defaults_to_dual_unknown`; `unit/test_ve_engine.py::test_ve_idle_collapse_positive`; `unit/test_ve_engine.py::test_ve_idle_collapse_negative_map_below_threshold`; `unit/test_ve_engine.py::test_ve_idle_collapse_negative_wrong_bucket`; `unit/test_ve_engine.py::test_maf_contamination_positive`; `unit/test_ve_engine.py::test_maf_contamination_negative_tft_below_threshold`; `unit/test_ve_engine.py::test_maf_contamination_negative_wrong_bucket`; `unit/test_ve_engine.py::test_maf_contamination_regulatory_high_idle`; `unit/test_ve_engine.py::test_ve_sensor_skew_positive`; `unit/test_ve_engine.py::test_ve_sensor_skew_negative_turbo`; `unit/test_ve_engine.py::test_ve_sensor_skew_negative_wrong_bucket`; `unit/test_ve_engine.py::test_validity_valid_when_no_faults_triggered`; `unit/test_ve_engine.py::test_validity_unknown_ve_none`; `unit/test_ve_engine.py::test_expected_ve_missing_entry_returns_none`; `unit/test_ve_engine.py::test_all_three_branches_implemented`
- **`a_LIN_VE_DNA` (LIN VE DNA)**: `integration/test_pipeline_smoke.py::test_smoke_cold_engine_none_dna`; `pid_logset/test_pid_logset_wiring_gate.py::test_pid_logset_case` x41; `pid_logset/test_pid_logset_wiring_gate.py::test_coverage_matrix_and_aggregate_rate`; `regression/test_obdlab_regression.py::TestOBDLabRegression::test_regression_case` x6; `test_t_aud_674_d6.py::test_zero_displacement_abstains` x3; `test_t_aud_96_ve_skew.py::test_ve_skew_cutoff_is_85`; `unit/test_dna_view.py::test_obd_lab_dna_view_fields`; `unit/test_dna_view.py::test_model_validate_round_trip_high_confidence`; `unit/test_dna_view.py::test_model_validate_defaults_on_minimal`; `unit/test_maf_linearity.py::test_calculate_w_theo`; `unit/test_maf_linearity.py::test_calculate_sensor_error_delta_clean`; `unit/test_maf_linearity.py::test_calculate_sensor_error_delta_dirty`; `unit/test_maf_linearity.py::test_translator_two_point_guard`; `unit/test_maf_linearity.py::test_translator_none_on_missing_dna`; `unit/test_maf_linearity.py::test_translator_none_on_alternative_strategy`; `unit/test_maf_linearity.py::test_emitter_discipline`; `unit/test_maf_linearity.py::test_translator_stateless_isolation`; `unit/test_payload.py::test_canonical_construction_round_trip`; `unit/test_payload.py::test_ve_validity_unknown_when_analytics_frozen`; `unit/test_sensor_signal_translator.py::test_warm_idle_high_dna`; `unit/test_sensor_signal_translator.py::test_null_dna_still_emits_payload`; `unit/test_sensor_signal_translator.py::test_cold_engine_bucket_override`; `unit/test_sensor_signal_translator.py::test_iat_tps_inputs_and_ground_trace`; `unit/test_t_aud_674_d14_maf_zero_w_theo.py::test_zero_w_theo_abstains` x3; `unit/test_t_aud_674_d14_maf_zero_w_theo.py::test_positive_w_theo_computes`; `unit/test_t_aud_674_d5_ve_validity_args.py::test_idle_collapse_fires_from_bucket_argument`; `unit/test_t_aud_674_d5_ve_validity_args.py::test_sensor_skew_fires_for_naturally_aspirated`; `unit/test_t_aud_674_d5_ve_validity_args.py::test_sensor_skew_not_for_turbo`; `unit/test_t_aud_674_d7_ve_no_iat.py::test_no_iat_abstains` x3; `unit/test_t_aud_674_d7_ve_no_iat.py::test_with_iat_computes` x3; `unit/test_t_aud_690_ve_inputs.py::test_r1_iat_zero_uses_zero_c_not_25c`; `unit/test_t_aud_690_ve_inputs.py::test_r2_zero_map_or_maf_at_running_rpm_is_unknown`; `unit/test_t_aud_690_ve_inputs.py::test_r3_out_of_bound_ve_returns_unknown_and_warns`; `unit/test_t_aud_690_ve_inputs.py::test_r4_maf_contamination_stress_idle_only`; `unit/test_ve_engine.py::test_expected_ve_known_entries`; `unit/test_ve_engine.py::test_module_constants`; `unit/test_ve_strategy_error.py::test_new_unknown_strategy_is_obdlab_error`; `unit/test_ve_strategy_error.py::test_new_error_has_its_own_class`; `unit/test_ve_strategy_error.py::test_pin_no_dna_view_still_computes`; `unit/test_ve_engine.py::test_dual_branch_typical`; `unit/test_ve_engine.py::test_map_only_branch_typical`; `unit/test_ve_engine.py::test_maf_only_branch_typical`; `unit/test_ve_engine.py::test_dual_high_rpm`; `unit/test_ve_engine.py::test_dual_low_rpm_idle`; `unit/test_ve_engine.py::test_dual_cold_iat`; `unit/test_ve_engine.py::test_dual_hot_iat`; `unit/test_ve_engine.py::test_dual_small_displacement`; `unit/test_ve_engine.py::test_map_only_low_rpm`; `unit/test_ve_engine.py::test_map_only_missing_map`; `unit/test_ve_engine.py::test_maf_only_missing_maf`; `unit/test_ve_engine.py::test_maf_only_zero_rpm`; `unit/test_ve_engine.py::test_dual_missing_map_returns_unknown`; `unit/test_ve_engine.py::test_dual_missing_displacement_returns_unknown`; `unit/test_ve_engine.py::test_no_dna_defaults_to_dual_unknown`; `unit/test_ve_engine.py::test_ve_idle_collapse_positive`; `unit/test_ve_engine.py::test_ve_idle_collapse_negative_map_below_threshold`; `unit/test_ve_engine.py::test_ve_idle_collapse_negative_wrong_bucket`; `unit/test_ve_engine.py::test_maf_contamination_positive`; `unit/test_ve_engine.py::test_maf_contamination_negative_tft_below_threshold`; `unit/test_ve_engine.py::test_maf_contamination_negative_wrong_bucket`; `unit/test_ve_engine.py::test_maf_contamination_regulatory_high_idle`; `unit/test_ve_engine.py::test_ve_sensor_skew_positive`; `unit/test_ve_engine.py::test_ve_sensor_skew_negative_turbo`; `unit/test_ve_engine.py::test_ve_sensor_skew_negative_wrong_bucket`; `unit/test_ve_engine.py::test_validity_valid_when_no_faults_triggered`; `unit/test_ve_engine.py::test_validity_unknown_ve_none`; `unit/test_ve_engine.py::test_expected_ve_missing_entry_returns_none`; `unit/test_ve_engine.py::test_all_three_branches_implemented`
- **`a_LPD` (LPD)**: `generative/test_boundary.py::test_boundary_channel_move_rate`; `test_t_aud_674_d12.py::test_commanded_equivalence_ratio_rejects_bool_and_non_finite` x3; `unit/test_ecu_perception_delta.py::test_narrowband_delta_none`; `unit/test_ecu_perception_delta.py::test_wideband_missing_commanded_delta_none`; `unit/test_ecu_perception_delta.py::test_wideband_with_commanded_delta`; `unit/test_ecu_perception_delta.py::test_commanded_non_numeric_raises`; `unit/test_payload.py::test_canonical_construction_round_trip`; `unit/test_sensor_signal_translator.py::test_frozen_payload_has_no_lambda`
- **`a_BANK` (BANK)**: `integration/test_pipeline_smoke.py::test_smoke_2_bank_v_engine`; `test_t_aud_674_d16.py::test_int_bank2_trims_give_float`; `unit/test_bank_asym.py::test_single_bank_trim_delta_is_none`; `unit/test_bank_asym.py::test_v_engine_trim_delta_is_float`; `unit/test_payload.py::test_canonical_construction_round_trip`; `unit/test_sensor_signal_translator.py::test_2_bank_payload`; `unit/test_trim_vector_aggregator.py::test_one_bank_aggregation`; `unit/test_trim_vector_aggregator.py::test_two_bank_aggregation`; `unit/test_trim_vector_aggregator.py::test_bank2_none_ignored_when_banks_1`
- **`a_O2F` (O2F)**: `generative/test_boundary.py::test_boundary_channel_move_rate`; `pid_logset/test_pid_logset_wiring_gate.py::test_pid_logset_case` x4; `pid_logset/test_pid_logset_wiring_gate.py::test_coverage_matrix_and_aggregate_rate`; `regression/test_obdlab_regression.py::TestOBDLabRegression::test_regression_case` x2; `test_t_aud_674_d4.py::test_canonical_fuel_system_status_cl_gives_offset_candidate`; `test_t_aud_674_d4.py::test_legacy_fuel_sys_status_cl_still_gives_offset_candidate`; `test_t_aud_674_d4.py::test_canonical_fuel_system_status_ol_gives_no_fault`; `unit/test_o2_normalizer.py::test_narrowband_zone_midpoints` x3; `unit/test_o2_normalizer.py::test_narrowband_zone_boundaries` x10; `unit/test_o2_normalizer.py::test_narrowband_out_of_range_degrade` x4; `unit/test_o2_normalizer.py::test_wideband_passthrough` x3; `unit/test_o2_normalizer.py::test_wideband_boundaries_pass` x2; `unit/test_o2_normalizer.py::test_dna_none_defaults_to_narrowband`; `unit/test_o2_normalizer.py::test_wb_nb_sim_zone_midpoints` x3; `unit/test_o2_normalizer.py::test_wb_nb_sim_zone_boundaries` x8; `unit/test_o2_normalizer.py::test_wb_nb_sim_mode_is_not_narrowband`; `unit/test_o2_normalizer.py::test_wb_nb_sim_out_of_range_degrade` x2; `unit/test_o2_normalizer.py::test_channel_fault_low_voltage_gives_stuck_lean`; `unit/test_o2_normalizer.py::test_channel_fault_high_voltage_gives_stuck_rich`; `unit/test_o2_normalizer.py::test_healthy_narrowband_gives_no_fault`; `unit/test_o2_normalizer.py::test_wideband_offset_candidate_trigger`; `unit/test_o2_normalizer.py::test_wideband_offset_in_band_gives_no_fault`; `unit/test_o2_normalizer.py::test_wideband_offset_transient_cold_gives_no_fault`; `unit/test_o2_normalizer.py::test_wideband_offset_transient_open_loop_gives_no_fault`; `unit/test_o2_normalizer.py::test_wideband_offset_transient_wot_gives_no_fault`; `unit/test_o2_normalizer.py::test_wideband_offset_transient_dfco_gives_no_fault`; `unit/test_o2_normalizer.py::test_emitter_discipline_offset`; `unit/test_payload.py::test_canonical_construction_round_trip`; `unit/test_payload.py::test_o2_failure_mode_defaults_to_no_fault`; `unit/test_payload.py::test_o2_failure_mode_stuck_lean_round_trip`; `unit/test_sensor_signal_translator.py::test_warm_idle_high_dna`; `unit/test_sensor_signal_translator.py::test_null_dna_still_emits_payload`; `unit/test_sensor_signal_translator.py::test_cold_engine_bucket_override`; `unit/test_sensor_signal_translator.py::test_wideband_offset_via_translator`; `unit/test_t_aud_674_d3_nb_volt_bounds.py::test_in_pid_range_keeps_stuck_clamps` x8; `unit/test_t_aud_674_d3_nb_volt_bounds.py::test_zone_reading_unchanged` x2; `unit/test_t_aud_689_gate_contract.py::test_r1_wideband_offset_uses_throttle_pos_pct`; `unit/test_t_aud_692_units.py::test_r1_wideband_out_of_range_raises`
- **`a_LOAD` (LOAD)**: `regression/test_obdlab_regression.py::TestOBDLabRegression::test_regression_case` x4; `unit/test_payload.py::test_canonical_construction_round_trip`; `unit/test_payload.py::test_calculated_engine_load_pct_at_boundary`; `unit/test_payload.py::test_calculated_engine_load_negative_rejected`; `unit/test_payload.py::test_calculated_engine_load_above_100_rejected`; `unit/test_sensor_signal_translator.py::test_warm_idle_high_dna`; `unit/test_t_aud_836_absent_pids_none.py::test_absent_pid_gives_none`; `unit/test_t_aud_836_absent_pids_none.py::test_all_four_absent_give_none`; `unit/test_t_aud_836_absent_pids_none.py::test_present_values_carry_through`
- **`a_MAP` (MAP)**: `regression/test_obdlab_regression.py::TestOBDLabRegression::test_regression_case` x3; `unit/test_payload.py::test_canonical_construction_round_trip`; `unit/test_payload.py::test_manifold_vacuum_null_accepted`; `unit/test_payload.py::test_manifold_vacuum_negative_rejected`; `unit/test_sensor_signal_translator.py::test_warm_idle_high_dna`
- **`a_IAT` (IAT)**: `unit/test_payload.py::test_canonical_construction_round_trip`; `unit/test_payload.py::test_iat_and_tps_at_boundaries`; `unit/test_payload.py::test_iat_out_of_bounds_rejected`; `unit/test_sensor_signal_translator.py::test_iat_tps_inputs_and_ground_trace`; `unit/test_t_aud_836_absent_pids_none.py::test_absent_pid_gives_none`; `unit/test_t_aud_836_absent_pids_none.py::test_all_four_absent_give_none`; `unit/test_t_aud_836_absent_pids_none.py::test_present_values_carry_through`
- **`a_TPS` (TPS)**: `unit/test_payload.py::test_canonical_construction_round_trip`; `unit/test_payload.py::test_iat_and_tps_at_boundaries`; `unit/test_payload.py::test_tps_out_of_bounds_rejected`; `unit/test_sensor_signal_translator.py::test_iat_tps_inputs_and_ground_trace`; `unit/test_t_aud_836_absent_pids_none.py::test_absent_pid_gives_none`; `unit/test_t_aud_836_absent_pids_none.py::test_all_four_absent_give_none`; `unit/test_t_aud_836_absent_pids_none.py::test_present_values_carry_through`
- **`a_FF` (FF)**: `unit/test_payload.py::test_canonical_construction_round_trip`; `unit/test_payload.py::test_freeze_frame_pids_defaults_to_empty_dict`; `unit/test_sensor_signal_translator.py::test_warm_idle_high_dna`
- **`a_MIS` (MIS)**: `unit/test_payload.py::test_canonical_construction_round_trip`; `unit/test_sensor_signal_translator.py::test_per_cylinder_misfire_counts_inputs`
- **`a_CELL` (CELL)**: `unit/test_payload.py::test_canonical_construction_round_trip`; `unit/test_sensor_signal_translator.py::test_ltft_cell_vector_inputs`
- **`a_UNITS` (UNITS)**: `test_t_aud_674_d9.py::test_coolant_none_canonical_converts_fahrenheit`; `test_t_aud_674_d9.py::test_coolant_none_canonical_after_alternate_converts`; `test_t_aud_674_d9.py::test_map_none_canonical_converts_inhg`; `test_t_aud_674_d9.py::test_map_none_canonical_after_alternate_converts`; `unit/test_pid_ingestion_validator.py::test_convert_fahrenheit_to_celsius`; `unit/test_pid_ingestion_validator.py::test_convert_psi_to_kpa`; `unit/test_pid_ingestion_validator.py::test_convert_inhg_to_kpa`; `unit/test_pid_ingestion_validator.py::test_convert_lbmin_to_gps`; `unit/test_pid_ingestion_validator.py::test_canonical_takes_precedence_over_alternate`; `unit/test_pid_ingestion_validator.py::test_alternate_unit_rejects_non_numeric` x44; `unit/test_pid_ingestion_validator.py::test_alternate_unit_none_is_absent` x4; `unit/test_t_aud_692_units.py::test_r2_manifold_vacuum_inhg_gauge_to_absolute_map`; `unit/test_t_aud_692_units.py::test_r2_manifold_vacuum_inhg_non_positive_map_raises`
- **`a_VSS` (VSS)**: `pid_logset/test_pid_logset_wiring_gate.py::test_pid_logset_case`; `unit/test_semantic_consistency_checker.py::test_gate1_pass_normal_idle`; `unit/test_semantic_consistency_checker.py::test_gate1_fail_vehicle_moving_engine_stalled`; `unit/test_semantic_consistency_checker.py::test_gate1_pass_missing_vss`; `unit/test_semantic_consistency_checker.py::test_all_gates_pass_healthy_engine`; `unit/test_semantic_consistency_checker.py::test_first_failing_gate_stops_processing`; `unit/test_semantic_consistency_checker.py::test_thermal_gate_before_physics_gates`; `unit/test_t_aud_891_trim_suspect.py::test_warm_ol_fault_has_no_trim_analytics_suspect_key`
- **`a_VSSnc` (VSS_NOCOUNT)**: `pid_logset/test_pid_logset_wiring_gate.py::test_pid_logset_case` x34; `unit/test_semantic_consistency_checker.py::test_gate1_pass_normal_idle`; `unit/test_semantic_consistency_checker.py::test_gate1_fail_vehicle_moving_engine_stalled`; `unit/test_semantic_consistency_checker.py::test_gate1_pass_missing_vss`; `unit/test_semantic_consistency_checker.py::test_all_gates_pass_healthy_engine`; `unit/test_semantic_consistency_checker.py::test_first_failing_gate_stops_processing`; `unit/test_semantic_consistency_checker.py::test_thermal_gate_before_physics_gates`; `unit/test_sensor_signal_translator.py::test_warm_idle_high_dna`; `unit/test_t_aud_891_trim_suspect.py::test_warm_ol_fault_has_no_trim_analytics_suspect_key`
- **`a_PG4` (PG4)**: `unit/test_semantic_consistency_checker.py::test_gate4_pass_normal_trims`; `unit/test_semantic_consistency_checker.py::test_gate4_fail_shrtft1_below_min`; `unit/test_semantic_consistency_checker.py::test_gate4_fail_longft1_above_max`; `unit/test_semantic_consistency_checker.py::test_all_gates_pass_healthy_engine`; `unit/test_t_aud_891_trim_suspect.py::test_warm_ol_fault_has_no_trim_analytics_suspect_key`
- **`a_PG4nc` (PG4_NOCOUNT)**: `pid_logset/test_pid_logset_wiring_gate.py::test_pid_logset_case` x33; `unit/test_semantic_consistency_checker.py::test_gate4_pass_normal_trims`; `unit/test_semantic_consistency_checker.py::test_gate4_fail_shrtft1_below_min`; `unit/test_semantic_consistency_checker.py::test_gate4_fail_longft1_above_max`; `unit/test_semantic_consistency_checker.py::test_all_gates_pass_healthy_engine`; `unit/test_sensor_signal_translator.py::test_warm_idle_high_dna`; `unit/test_t_aud_891_trim_suspect.py::test_warm_ol_fault_has_no_trim_analytics_suspect_key`
- **`a_G8` (G8)**: `unit/test_analytics_preconditions.py::test_gate8_semantic_pass`; `unit/test_analytics_preconditions.py::test_gate8_semantic_fails`; `unit/test_analytics_preconditions.py::test_all_gates_pass_returns_valid`; `unit/test_analytics_preconditions.py::test_first_failing_gate_wins`; `unit/test_semantic_consistency_checker.py::test_gate1_pass_normal_idle`; `unit/test_semantic_consistency_checker.py::test_gate1_pass_missing_vss`; `unit/test_semantic_consistency_checker.py::test_gate2_pass_warm_closed_loop`; `unit/test_semantic_consistency_checker.py::test_gate2_pass_cold_open_loop`; `unit/test_semantic_consistency_checker.py::test_gate4_pass_normal_trims`; `unit/test_semantic_consistency_checker.py::test_all_gates_pass_healthy_engine`; `unit/test_semantic_consistency_checker.py::test_thermal_gate_before_physics_gates`; `unit/test_t_aud_891_trim_suspect.py::test_warm_ol_fault_has_no_trim_analytics_suspect_key`; `unit/test_vocabulary.py::test_wiki_drift_guard`
- **`a_DFCO` (DFCO)**: `pid_logset/test_pid_logset_wiring_gate.py::test_pid_logset_case`; `unit/test_analytics_preconditions.py::test_gate7_dfco_fails`; `unit/test_o2_normalizer.py::test_wideband_offset_transient_dfco_gives_no_fault`; `unit/test_vocabulary.py::test_wiki_drift_guard`
- **`k_MISV` (K_MISV)**: `test_t_aud_674_d10.py::test_fractional_misfire_key_rejected`; `test_t_aud_674_d10.py::test_fractional_misfire_count_rejected`; `test_t_aud_674_d10.py::test_guard_whole_floats_accepted`; `unit/test_payload.py::test_canonical_construction_round_trip`; `unit/test_pid_ingestion_validator.py::test_misfire_counts_default_none`; `unit/test_pid_ingestion_validator.py::test_misfire_counts_valid_string_conversion`; `unit/test_pid_ingestion_validator.py::test_misfire_counts_invalid_type`; `unit/test_pid_ingestion_validator.py::test_misfire_counts_invalid_cylinder_index`; `unit/test_pid_ingestion_validator.py::test_misfire_counts_invalid_misfire_value`; `unit/test_pid_ingestion_validator.py::test_misfire_counts_non_numeric_keys`; `unit/test_pid_ingestion_validator.py::test_misfire_counts_non_numeric_values`; `unit/test_pid_ingestion_validator.py::test_misfire_counts_rejects_non_finite_or_bool` x5; `unit/test_pid_ingestion_validator.py::test_entry_key_rejects_bool_or_inf` x4; `unit/test_pid_ingestion_validator.py::test_entry_rejects_numpy_bool` x2; `unit/test_pid_ingestion_validator.py::test_ltft_and_misfire_finite_values_unchanged`; `unit/test_sensor_signal_translator.py::test_per_cylinder_misfire_counts_inputs`
- **`k_CELLV` (K_CELLV)**: `test_t_aud_674_d10.py::test_fractional_ltft_cell_rejected`; `test_t_aud_674_d10.py::test_guard_whole_floats_accepted`; `unit/test_payload.py::test_canonical_construction_round_trip`; `unit/test_pid_ingestion_validator.py::test_ltft_cell_vector_rejects_non_finite_or_bool` x6; `unit/test_pid_ingestion_validator.py::test_entry_key_rejects_bool_or_inf` x4; `unit/test_pid_ingestion_validator.py::test_entry_rejects_numpy_bool` x2; `unit/test_pid_ingestion_validator.py::test_ltft_and_misfire_finite_values_unchanged`; `unit/test_sensor_signal_translator.py::test_ltft_cell_vector_inputs`
- **`k_MAPB` (K_MAPB)**: `pid_logset/test_pid_logset_wiring_gate.py::test_pid_logset_case`; `regression/test_obdlab_regression.py::TestOBDLabRegression::test_regression_case` x3; `unit/test_payload.py::test_canonical_construction_round_trip`; `unit/test_payload.py::test_manifold_vacuum_null_accepted`; `unit/test_payload.py::test_manifold_vacuum_negative_rejected`; `unit/test_pid_ingestion_validator.py::test_bound_below_min`; `unit/test_pid_ingestion_validator.py::test_bound_above_max`; `unit/test_pid_ingestion_validator.py::test_bound_rejects_non_finite_or_bool` x5; `unit/test_sensor_bounds.py::test_bounds_field_count`; `unit/test_sensor_bounds.py::test_bound_row_matches_wiki`; `unit/test_sensor_bounds.py::test_no_extra_fields`; `unit/test_sensor_signal_translator.py::test_warm_idle_high_dna`
- **`k_IATB` (K_IATB)**: `unit/test_payload.py::test_canonical_construction_round_trip`; `unit/test_payload.py::test_iat_and_tps_at_boundaries`; `unit/test_payload.py::test_iat_out_of_bounds_rejected`; `unit/test_pid_ingestion_validator.py::test_bound_below_min`; `unit/test_pid_ingestion_validator.py::test_bound_above_max`; `unit/test_pid_ingestion_validator.py::test_bound_rejects_non_finite_or_bool` x5; `unit/test_sensor_bounds.py::test_bounds_field_count`; `unit/test_sensor_bounds.py::test_bound_row_matches_wiki`; `unit/test_sensor_bounds.py::test_no_extra_fields`; `unit/test_sensor_signal_translator.py::test_iat_tps_inputs_and_ground_trace`; `unit/test_t_aud_836_absent_pids_none.py::test_absent_pid_gives_none`; `unit/test_t_aud_836_absent_pids_none.py::test_all_four_absent_give_none`; `unit/test_t_aud_836_absent_pids_none.py::test_present_values_carry_through`
- **`k_TPSB` (K_TPSB)**: `unit/test_payload.py::test_canonical_construction_round_trip`; `unit/test_payload.py::test_iat_and_tps_at_boundaries`; `unit/test_payload.py::test_tps_out_of_bounds_rejected`; `unit/test_pid_ingestion_validator.py::test_bound_below_min`; `unit/test_pid_ingestion_validator.py::test_bound_above_max`; `unit/test_pid_ingestion_validator.py::test_bound_rejects_non_finite_or_bool` x5; `unit/test_sensor_bounds.py::test_bounds_field_count`; `unit/test_sensor_bounds.py::test_bound_row_matches_wiki`; `unit/test_sensor_bounds.py::test_no_extra_fields`; `unit/test_sensor_signal_translator.py::test_iat_tps_inputs_and_ground_trace`; `unit/test_t_aud_836_absent_pids_none.py::test_absent_pid_gives_none`; `unit/test_t_aud_836_absent_pids_none.py::test_all_four_absent_give_none`; `unit/test_t_aud_836_absent_pids_none.py::test_present_values_carry_through`
- **`k_WOT` (K_WOT)**: `pid_logset/test_pid_logset_wiring_gate.py::test_pid_logset_case`; `unit/test_analytics_preconditions.py::test_gate6_wot_fails`; `unit/test_analytics_preconditions.py::test_gate6_wot_boundary`; `unit/test_t_aud_689_gate_contract.py::test_r1_wot_uses_throttle_pos_pct`; `unit/test_vocabulary.py::test_wiki_drift_guard`
- **`k_GATE5` (K_GATE5)**: `pid_logset/test_pid_logset_wiring_gate.py::test_pid_logset_case`; `unit/test_analytics_preconditions.py::test_gate5_codes_cleared_fails`; `unit/test_vocabulary.py::test_wiki_drift_guard`

## 4. Proposed rows

Do them in this order. Each pass line was run on a copy that holds this row and all rows before it (`python rows.py <k>`, `python measure.py r<k> quick`,
`python measure.py r<k> full`). `ruff check --select F,I` passes on the production files of every row.

| row | units | OBDLab pass line | wired pass line | v7 | v7 records moved | expected |
|---|---|---|---|---|---|---|
| 1 | LIN | `663 passed` (-12) | `403 passed` | `125/270` | 0 of 586 | 15 min |
| 2 | VE | `608 passed` (-55) | `403 passed` | `125/270` | 0 of 586 | 25 min |
| 3 | DNA | `604 passed` (-4) | `401 passed` | `125/270` | 0 of 586 | 15 min |
| 4 | LPD, BANK | `594 passed` (-10) | `401 passed` | `125/270` | 0 of 586 | 15 min |
| 5 | O2F | `576 passed` (-18) | `401 passed` | `125/270` | 0 of 586 | 20 min |
| 6 | LOAD, MAP, IAT, TPS, MIS, CELL | `565 passed` (-11) | `401 passed` | `125/270` | 0 of 586 | 20 min |
| 7 | UNITS | `504 passed` (-61) | `401 passed` | `125/270` | 0 of 586 | 10 min |
| 8 | VSS, PG4, G8, DFCO | `492 passed` (-12) | `401 passed` | `125/270` | 0 of 586 | 20 min |

The minutes are estimates for one implementer session. Their basis is T-AUD-1317, a similar deletion with 49 tests and a register resync, measured at 12.3 min. They are below the
20-40 min you asked for. Neighbouring rows can be merged, and the merged row takes the pass line of the later one. Rows 1+2 and 6+7 fit best.

**Every row also needs the register resync.** `claims_rest.csv` cites 121 lines of `obdlab/` by line number, so each row turns the same two tests red:
```
$ pytest test_t_aud_654_register_sweep.py      (full export of BASE, OBDLab code of r1 ... r8 in turn; gaslab failures left out)
base: 4 failed, 45 passed   (all gaslab: at BASE, T-AUD-1323 had not resynced its register)
r1 to r8, each: + test_code_register_check[rest], test_code_register_coverage[rest]   -> 6 failed, 43 passed
```
Add to each row's files: `apps/wired/audit_tasks/codeaudit/` (`candidates_rest.csv`, `claims_rest.csv`, `crosscheck_obdlab.csv`) and the facts register. The step is
`resync_register.py --register rest-code --base <sha> --apply --drop-gone`. It is NOT RUN here, because it needs a git revision and the copies are not clones.

### Files to touch

**Row 1 (LIN).** Production, in `labs/obdlab/obdlab/`: `__init__.py`, `core/__init__.py`, `core/maf_linearity.py` (delete), `core/sensor_signal_translator.py`, `schemas/payload.py`.
Tests, in `labs/obdlab/tests/`: `conftest.py`, `unit/test_maf_linearity.py` (delete), `unit/test_payload.py`, `unit/test_t_aud_674_d14_maf_zero_w_theo.py` (delete).

**Row 2 (VE).** Production, in `labs/obdlab/obdlab/`: `core/__init__.py`, `core/exceptions.py`, `core/sensor_signal_translator.py`, `core/ve_engine.py` (delete), `schemas/__init__.py`, `schemas/payload.py`, `schemas/vocabulary.py`.
Tests, in `labs/obdlab/tests/`: `conftest.py`, `fixtures/descriptor.py`, `integration/test_pipeline_smoke.py`, `pid_logset/logset.json`, `pid_logset/test_pid_logset_wiring_gate.py`, `regression/fixtures/case_01_stabilised_idle_healthy.json`, `regression/fixtures/case_02_lean_vacuum_leak.json`, `regression/fixtures/case_03_cold_engine_frozen.json`, `regression/fixtures/case_05_maf_only_backcalc.json`, `regression/fixtures/case_06_partial_dna_confidence.json`, `regression/fixtures/case_07_omitted_bank_default.json`, `test_t_aud_674_d6.py` (delete), `test_t_aud_96_ve_skew.py` (delete), `unit/test_payload.py`, `unit/test_sensor_signal_translator.py`, `unit/test_t_aud_674_d5_ve_validity_args.py` (delete), `unit/test_t_aud_674_d7_ve_no_iat.py` (delete), `unit/test_t_aud_690_ve_inputs.py` (delete), `unit/test_ve_engine.py` (delete), `unit/test_ve_strategy_error.py` (delete), `unit/test_vocabulary.py`.

**Row 3 (DNA).** Production, in `labs/obdlab/obdlab/`: `schemas/__init__.py`, `schemas/dna_view.py`. In `apps/wired/`: `wired/composition.py`, `tests/test_composition.py`.
Tests, in `labs/obdlab/tests/`: `conftest.py`, `fixtures/descriptor.py`, `integration/test_pipeline_smoke.py`, `pid_logset/test_pid_logset_wiring_gate.py`, `test_t_aud_674_d12.py`, `test_t_aud_674_d4.py`, `unit/test_dna_view.py`, `unit/test_ecu_perception_delta.py`, `unit/test_o2_normalizer.py`, `unit/test_sensor_signal_translator.py`, `unit/test_t_aud_689_gate_contract.py`, `unit/test_t_aud_692_units.py`.

**Row 4 (LPD, BANK).** Production, in `labs/obdlab/obdlab/`: `core/sensor_signal_translator.py`, `core/trim_vector_aggregator.py`, `schemas/payload.py`.
Tests, in `labs/obdlab/tests/`: `conftest.py`, `fixtures/descriptor.py`, `generative/test_boundary.py`, `generative/test_combinatorial.py`, `integration/test_pipeline_smoke.py`, `test_t_aud_674_d12.py` (delete), `test_t_aud_674_d16.py`, `unit/test_bank_asym.py`, `unit/test_ecu_perception_delta.py` (delete), `unit/test_payload.py`, `unit/test_sensor_signal_translator.py`, `unit/test_trim_vector_aggregator.py`.

**Row 5 (O2F).** Production, in `labs/obdlab/obdlab/`: `core/o2_normalizer.py`, `core/sensor_signal_translator.py`, `schemas/__init__.py`, `schemas/payload.py`, `schemas/vocabulary.py`.
Tests, in `labs/obdlab/tests/`: `conftest.py`, `fixtures/descriptor.py`, `generative/test_boundary.py`, `generative/test_combinatorial.py`, `pid_logset/test_pid_logset_wiring_gate.py`, `regression/fixtures/case_01_stabilised_idle_healthy.json`, `regression/fixtures/case_07_omitted_bank_default.json`, `test_t_aud_674_d4.py` (delete), `unit/test_o2_normalizer.py`, `unit/test_payload.py`, `unit/test_sensor_signal_translator.py`, `unit/test_t_aud_674_d3_nb_volt_bounds.py`, `unit/test_t_aud_689_gate_contract.py`, `unit/test_t_aud_692_units.py`, `unit/test_vocabulary.py`.

**Row 6 (LOAD, MAP, IAT, TPS, MIS, CELL).** Production, in `labs/obdlab/obdlab/`: `core/sensor_signal_translator.py`, `schemas/payload.py`.
Tests, in `labs/obdlab/tests/`: `regression/fixtures/case_01_stabilised_idle_healthy.json`, `regression/fixtures/case_03_cold_engine_frozen.json`, `regression/fixtures/case_04_stress_idle_clinical.json`, `regression/fixtures/case_05_maf_only_backcalc.json`, `regression/fixtures/case_07_omitted_bank_default.json`, `unit/test_payload.py`, `unit/test_sensor_signal_translator.py`, `unit/test_t_aud_836_absent_pids_none.py`.

**Row 7 (UNITS).** Production, in `labs/obdlab/obdlab/`: `core/pid_ingestion_validator.py`.
Tests, in `labs/obdlab/tests/`: `test_t_aud_674_d9.py` (delete), `unit/test_pid_ingestion_validator.py`, `unit/test_t_aud_692_units.py`.

**Row 8 (VSS, PG4, G8, DFCO).** Production, in `labs/obdlab/obdlab/`: `core/analytics_preconditions.py`, `core/semantic_consistency_checker.py`, `core/sensor_signal_translator.py`, `schemas/vocabulary.py`.
Tests, in `labs/obdlab/tests/`: `pid_logset/logset.json`, `pid_logset/test_pid_logset_wiring_gate.py`, `unit/test_analytics_preconditions.py`, `unit/test_semantic_consistency_checker.py`, `unit/test_t_aud_891_trim_suspect.py`, `unit/test_vocabulary.py`.

Row 6 also needs `apps/wired/audit_tasks/testcsv_v7/check_case.py` (line 61). With MAP cut, that tool stops at import:
```
$ pytest test_check_case.py     (copy a_MAP)                     ERROR test_check_case.py - KeyError: 'manifold_vacuum_kpa'
$ the same, line 61 = "map": (0.0, 255.0)                        1 failed, 30 passed
$ the same on base                                               1 failed, 30 passed   (test_g_range_2500_fail, already red at BASE)
```

### Tests to delete or re-pin

The log of `rows.py 8`, which made the pass lines above. "Delete" means that the test's only subject is deleted code. "Re-pin" means that the test stays and loses a dead assertion or argument.
```
--- row 1: LIN
delete file unit/test_maf_linearity.py (8 test functions)
delete file unit/test_t_aud_674_d14_maf_zero_w_theo.py (2 test functions)
re-pin unit/test_payload.py: keys w_theo, sensor_error_delta
--- row 2: VE
delete file unit/test_ve_engine.py (31 test functions)
delete file unit/test_ve_strategy_error.py (3 test functions)
delete file unit/test_t_aud_674_d5_ve_validity_args.py (3 test functions)
delete file unit/test_t_aud_674_d7_ve_no_iat.py (2 test functions)
delete file test_t_aud_674_d6.py (1 test functions)
delete file unit/test_t_aud_690_ve_inputs.py (4 test functions)
delete file test_t_aud_96_ve_skew.py (1 test functions)
re-pin unit/test_payload.py: keys ve_pct, ve_validity, maf_status, map_status
delete in unit/test_payload.py: test_ve_validity_unknown_when_analytics_frozen
re-pin unit/test_sensor_signal_translator.py: 9 line(s) /^    (assert payload\.(ve_validity|ve_pct|maf_status|map_sta/
re-pin integration/test_pipeline_smoke.py: 2 line(s) /^    assert payload\.(ve_validity|ve_pct) .*\n/
re-pin unit/test_vocabulary.py: 3 line(s) /^    \((VEValidity|NodeMAFStatus|NodeMAPStatus),.*\n/
re-pin pid_logset/test_pid_logset_wiring_gate.py: default shape = frozen (lambda None, trim 0.0), as conftest.is_default_shape (OPEN QUESTION)
re-pin regression/fixtures/case_01_stabilised_idle_healthy.json: expected keys ve_validity, ve_pct, map_status, maf_status
re-pin regression/fixtures/case_02_lean_vacuum_leak.json: expected keys ve_validity, ve_pct, map_status, maf_status
re-pin regression/fixtures/case_03_cold_engine_frozen.json: expected keys ve_validity, ve_pct, map_status, maf_status
re-pin regression/fixtures/case_05_maf_only_backcalc.json: expected keys ve_validity, ve_pct, map_status, maf_status
re-pin regression/fixtures/case_06_partial_dna_confidence.json: expected keys ve_validity, ve_pct, map_status, maf_status
re-pin regression/fixtures/case_07_omitted_bank_default.json: expected keys ve_validity, ve_pct, map_status, maf_status
re-pin pid_logset/logset.json: expected keys ve_validity, ve_pct, map_status, maf_status
--- row 3: DNA
re-pin test_t_aud_674_d12.py: DNA view arguments and imports
re-pin test_t_aud_674_d4.py: DNA view arguments and imports
re-pin integration/test_pipeline_smoke.py: DNA view arguments and imports
re-pin unit/test_dna_view.py: DNA view arguments and imports
re-pin unit/test_ecu_perception_delta.py: DNA view arguments and imports
re-pin unit/test_o2_normalizer.py: DNA view arguments and imports
re-pin unit/test_sensor_signal_translator.py: DNA view arguments and imports
re-pin unit/test_t_aud_689_gate_contract.py: DNA view arguments and imports
re-pin unit/test_t_aud_692_units.py: DNA view arguments and imports
delete in test_composition.py: test_supercharged_projects_as_turbocharged, test_turbocharged_projects_unchanged
--- row 4: LPD BANK
delete file test_t_aud_674_d12.py (1 test functions)
delete file unit/test_ecu_perception_delta.py (5 test functions)
re-pin unit/test_payload.py: keys lambda_perception_delta, total_trim_correction_delta_b2, per_bank_trim_delta
re-pin unit/test_sensor_signal_translator.py: 2 line(s) /^    assert payload\.(lambda_perception_delta|total_trim_cor/
re-pin unit/test_sensor_signal_translator.py: 1 line(s) /^        commanded_equivalence_ratio=1\.0,\n/
re-pin integration/test_pipeline_smoke.py: 1 line(s) /^    assert payload\.total_trim_correction_delta_b2 .*\n/
re-pin generative/test_boundary.py: 2 line(s) /^    "lambda_delta_(rich|lean)": .*\n/
re-pin generative/test_combinatorial.py: 2 line(s) /^    "lambda_delta_(rich|lean)": .*\n/
delete in unit/test_bank_asym.py: test_single_bank_trim_delta_is_none, test_v_engine_trim_delta_is_float
re-pin test_t_aud_674_d16.py::test_int_bank2_trims_give_float, unit/test_trim_vector_aggregator.py (3 tests): return shape
--- row 5: O2F
delete in unit/test_o2_normalizer.py: test_channel_fault_low_voltage_gives_stuck_lean, test_channel_fault_high_voltage_gives_stuck_rich, test_healthy_narrowband_gives_no_fault, test_wideband_offset_candidate_trigger, test_wideband_offset_in_band_gives_no_fault, test_wideband_offset_transient_cold_gives_no_fault, test_wideband_offset_transient_open_loop_gives_no_fault, test_wideband_offset_transient_wot_gives_no_fault, test_wideband_offset_transient_dfco_gives_no_fault, test_emitter_discipline_offset
re-pin unit/test_o2_normalizer.py: return shape
delete file test_t_aud_674_d4.py (3 test functions)
re-pin unit/test_t_aud_674_d3_nb_volt_bounds.py: (lambda, mode)
delete in unit/test_t_aud_689_gate_contract.py: test_r1_wideband_offset_uses_throttle_pos_pct
re-pin unit/test_payload.py: keys o2_failure_mode
delete in unit/test_payload.py: test_o2_failure_mode_defaults_to_no_fault, test_o2_failure_mode_stuck_lean_round_trip
re-pin unit/test_sensor_signal_translator.py: 6 line(s) /^    (assert payload\.o2_failure_mode .*|# O2 failure.*)\n/
delete in unit/test_sensor_signal_translator.py: test_wideband_offset_via_translator
re-pin unit/test_vocabulary.py: 1 line(s) /^    \(O2FailureMode,.*\n/
re-pin pid_logset/test_pid_logset_wiring_gate.py: O2_CHANNEL_FAULT mode in place of o2_failure_mode
re-pin regression/fixtures/case_01_stabilised_idle_healthy.json: expected keys o2_failure_mode
re-pin regression/fixtures/case_07_omitted_bank_default.json: expected keys o2_failure_mode
re-pin generative/test_boundary.py: 2 line(s) /^    "o2_stuck_(rich|lean)": .*\n/
re-pin generative/test_combinatorial.py: 2 line(s) /^    "o2_stuck_(rich|lean)": .*\n/
--- row 6: LOAD MAP IAT TPS MIS CELL
re-pin unit/test_payload.py: keys calculated_engine_load_pct, manifold_vacuum_kpa, intake_air_temp_c, throttle_pos_pct, per_cylinder_misfire_counts, ltft_cell_vector
delete in unit/test_payload.py: test_calculated_engine_load_pct_at_boundary, test_calculated_engine_load_negative_rejected, test_calculated_engine_load_above_100_rejected, test_manifold_vacuum_null_accepted, test_manifold_vacuum_negative_rejected, test_iat_and_tps_at_boundaries, test_iat_out_of_bounds_rejected, test_tps_out_of_bounds_rejected
re-pin unit/test_sensor_signal_translator.py: output assertions of the 6 fields (the rejection assertions stay)
re-pin unit/test_t_aud_836_absent_pids_none.py: control_module_voltage_v only
re-pin regression/fixtures/case_01_stabilised_idle_healthy.json: expected keys of the 6 fields
re-pin regression/fixtures/case_03_cold_engine_frozen.json: expected keys of the 6 fields
re-pin regression/fixtures/case_04_stress_idle_clinical.json: expected keys of the 6 fields
re-pin regression/fixtures/case_05_maf_only_backcalc.json: expected keys of the 6 fields
re-pin regression/fixtures/case_07_omitted_bank_default.json: expected keys of the 6 fields
--- row 7: UNITS
delete in unit/test_pid_ingestion_validator.py: test_convert_fahrenheit_to_celsius, test_convert_psi_to_kpa, test_convert_inhg_to_kpa, test_convert_lbmin_to_gps, test_canonical_takes_precedence_over_alternate, test_alternate_unit_rejects_non_numeric, test_alternate_unit_none_is_absent
delete file test_t_aud_674_d9.py (6 test functions)
delete in unit/test_t_aud_692_units.py: test_r2_manifold_vacuum_inhg_gauge_to_absolute_map, test_r2_manifold_vacuum_inhg_non_positive_map_raises
--- row 8: VSS PG4 G8 DFCO
delete in unit/test_analytics_preconditions.py: test_gate7_not_dfco_pass, test_gate7_dfco_fails, test_gate8_semantic_pass, test_gate8_semantic_fails
delete in unit/test_semantic_consistency_checker.py: test_gate1_pass_normal_idle, test_gate1_fail_vehicle_moving_engine_stalled, test_gate1_pass_missing_vss, test_gate4_pass_normal_trims, test_gate4_fail_shrtft1_below_min, test_gate4_fail_longft1_above_max, test_first_failing_gate_stops_processing
re-pin gate tests: semantic_gates_passed argument, gates_passed assertions, logset case 36 deleted, case 30 expects VALID (dfco_active is ignored), vocabulary list
```
Loader probe after row 8. Every changed line is a key that no caller sends:
```
raw vss=50 rpm=300|BASIC: EXC SemanticConsistencyError: Physics_Gate_1: vehicle moving (VSS=50 k -> NF-001 0.93 OPTIMAL_HEALTH
raw dfco_active=True|BASIC: OPTIMAL_HEALTH~ 0.0 NOT_ASSESSED -> NF-001 0.93 OPTIMAL_HEALTH
raw manifold_vacuum_inhg=40|BASIC: EXC PIDValidationError: manifold_vacuum_inhg=40 converts to non-positi -> NF-001 0.93 OPTIMAL_HEALTH
```

### Notes for the task files

- **Row 4:** `g1.diff` deletes the `_safe_float` calls on bank 2. Keep them: `test_t_aud_674_d16.py::test_bank2_bool_or_nan_raises` pins that check.
- **Row 5** edits `o2_normalizer.py`, which G2 (T-AUD-1309) also edits. **Row 8** edits `analytics_preconditions.py`, which G5 (T-AUD-1310) also edits. Do not run them side by side.
- **Row 8** must delete the two Physics gates, `gates_passed` and the count in one commit. Edit `logset.json` as text: `rows.py` re-dumped it, so the copy shows about 2000 changed lines for 2 cases.

## 5. Open questions

**Q1, before row 2: what does the logset's 5 % "default shape" gate measure without VE?**
`test_pid_logset_wiring_gate.py::test_coverage_matrix_and_aggregate_rate` fails if 5 % of the logset cases look default. Today only VE makes most of the healthy cases look non-default.
```
r2, VE conditions removed, nothing else changed:    Default shape count: 27 / 41 (65.85%)   AssertionError: Default shape rate too high
```
- **Recommended, and used for the pass lines:** default = frozen (`normalized_obd_lambda is None` and trim 0.0), as `tests/conftest.py::is_default_shape` already defines it. Result: 2 of 41 (4.88 %).
  The margin is thin: one case fewer in the logset gives 2 of 40, which fails. Row 8 therefore keeps case 30 and re-pins it to `VALID`.
- Alternative: delete the gate, because the per-case assertions already check each output.
- This is a change of an assertion, so it is Cowork's ruling. Cases 17, 19 and 38 (VE collapse and skew) also lose their only fault signal; they stay as plain healthy frames.

**Q2, before row 1: do the wiki and the docs follow in the same row, in one later row, or not at all?** The tests do not force it: the drift guards check that code names are in the wiki, not the reverse.
```
$ grep -rn <name> labs/obdlab/{wiki,docs} | wc -l      wiki / docs
VEValidity 2 / 17    ve_pct 0 / 17    w_theo 0 / 13    lambda_perception_delta 0 / 13    per_bank_trim_delta 0 / 12
o2_failure_mode 0 / 10    DFCO 2 / 11    SEMANTIC_ERROR 2 / 6    Physics_Gate_1 1 / 5
```
Recommendation: one documentation row after row 8. The wiki and docs registers are line-keyed too, so eight small edits would mean eight more resyncs.

**Q3, before row 6: is a second home for the MAP range acceptable in `check_case.py`?** The literal `(0.0, 255.0)` was measured. The alternative is to read `physical_sensor_bounds.json`, which stays the owner of the range.
Recommendation: read the JSON.

**Q4: should `engine_rpm` go too?** Composition does not read that output field either, but `g1.diff` keeps it and `check_case.py:54` reads its bounds. It is not in any row.

**Q5: `test_check_case.py::test_g_range_2500_fail` is red at BASE** and no OBDLab cut changes it. It expects HC 25000 ppm to be refused; the commit of T-AUD-1307 (`a142c5a1`) raised the cap to 30000. It needs its own fix.

**HEAD moved during the survey.** T-AUD-1322 landed (`1197e1c8`) after BASE `5e3c6ee3`. It changes `composition.py` and gas code, and no line of `labs/obdlab`. The v7 and wired
numbers above are for BASE: re-measure the base pins when you author each row, and keep the *difference* (0 records moved, the OBDLab counts, wired -2 at row 3) as the pass line.
