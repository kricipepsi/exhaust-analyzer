# v1 test retirement slices (Windows Cowork, 2026-12-06)

From the survey of T-AUD-147 (176 COMLab tests that reach the v1 router; 22 files). One section per row.
`class`: V1_ONLY = the subject is v1-only code (DELETE); SHARED = the subject may survive on v2 (the row's plan rules
DELETE or CONVERT); MIXED = v1/v2 parity (DELETE). Find each test by its name: line numbers move as rows delete tests.
The `line` column is the line at survey time (branch `fix/T-AUD-145`, 8bbe1316).

## T-AUD-147 — 23 tests (V1_ONLY 16, SHARED 6, MIXED 1)

| file | line | test | class | how it reaches v1 | asserts |
|---|---|---|---|---|---|
| tests/e2e/test_delta_router_wiring.py | 255 | `test_delta_single_point_regression` | V1_ONLY | helper _aggregator (e2e/test_delta_router_wiring.py:108) | Flag-on remains byte-identical when no second frame exists. |
| tests/e2e/test_delta_router_wiring.py | 266 | `test_delta_two_point_activation` | V1_ONLY | helper _aggregator (e2e/test_delta_router_wiring.py:108) | Trusted two-point evidence promotes the matching runner-up family. |
| tests/e2e/test_delta_router_wiring.py | 300 | `test_delta_parity_v1_and_v2` | MIXED | helper _aggregator (e2e/test_delta_router_wiring.py:108) | Both rank paths apply the same trusted two-point family promotion. |
| tests/e2e/test_diagnostic_engine.py | 65 | `test_e2e_exhaust_leak_manifold_gasket` | V1_ONLY | direct: use_v2_registry=False in body | EXHAUST_AIR_LEAK + P0171 + long_term_ft1=15 → ERR-EL-001 (exhaust_leak). |
| tests/e2e/test_diagnostic_engine.py | 79 | `test_e2e_catalyst_efficiency_below_threshold` | V1_ONLY | direct: use_v2_registry=False in body | CATALYST_OVERWHELMED + P0420 + o2_b1s2_v=0.7 → ERR-CF-001 (catalyst_failure). |
| tests/e2e/test_diagnostic_engine.py | 93 | `test_e2e_ignition_fault_coil_driver` | V1_ONLY | direct: use_v2_registry=False in body | IGNITION_MISFIRE + P0351 + short_term_ft1=20 → ERR-IF-001 (ignition_fault). |
| tests/e2e/test_diagnostic_engine.py | 117 | `test_e2e_rich_mixture_hpfp_seal_leak` | V1_ONLY | direct: use_v2_registry=False in body | GDI_HPFP_INTERNAL_SEAL_LEAK + P0172 + long_term_ft1=-25 → no fault. |
| tests/e2e/test_diagnostic_engine.py | 133 | `test_e2e_misfire_coil_insulation_arc` | V1_ONLY | direct: use_v2_registry=False in body | IGNITION_MISFIRE + P0302 + short_term_ft1=20 → ERR-E2-I104. |
| tests/e2e/test_diagnostic_engine.py | 151 | `test_e2e_lean_condition_egr_stuck_open` | V1_ONLY | direct: use_v2_registry=False in body | INCOMPLETE_OXIDATION + P0401 + vacuum in [30,50] → ERR-E1-M032. |
| tests/e2e/test_diagnostic_engine.py | 173 | `test_e2e_mechanical_wear_head_gasket` | V1_ONLY | direct: use_v2_registry=False in body | INCOMPLETE_COMBUSTION + P0300 → ERR-MW-001 (mechanical_wear). |
| tests/e2e/test_diagnostic_engine.py | 191 | `test_e2e_cam_timing_chain_stretch` | V1_ONLY | direct: use_v2_registry=False in body | CAM_TIMING_RETARDED_MAP + P0016 + manifold_pressure_kpa=60 → ERR-CT-001 (cam_timing). |
| tests/e2e/test_pipeline_round_trip.py | 59 | `test_pipeline_real_routing_diagnoses_fault` | V1_ONLY | direct: use_v2_registry=False in body | NORMAL_OPERATION + negative LTFT → router diagnoses ERR-CF-005 (catalyst masking). |
| tests/e2e/test_pipeline_round_trip.py | 89 | `test_pipeline_real_routing_no_fault_optimal_health` | V1_ONLY | direct: use_v2_registry=False in body | STOICHIOMETRIC_BURN matches no registry rule → OPTIMAL_HEALTH verdict. |
| tests/e2e/test_pipeline_round_trip.py | 101 | `test_pipeline_real_routing_echo_audit` | SHARED | direct: use_v2_registry=False in body | Normal path: echo audit is carried through when no user_input_echo_audit. |
| tests/e2e/test_pipeline_round_trip.py | 118 | `test_pipeline_override_fault_enrichment_populated` | SHARED | direct: use_v2_registry=False in body | fault_code=ERR-RM-001 → enrichment populated from KG. |
| tests/e2e/test_pipeline_round_trip.py | 136 | `test_pipeline_override_differential_siblings` | SHARED | direct: use_v2_registry=False in body | fault_code=ERR-RM-001 → editor-curated differential siblings present. |
| tests/e2e/test_pipeline_round_trip.py | 153 | `test_pipeline_override_degraded_unknown_fault` | SHARED | direct: use_v2_registry=False in body | fault_code=ERR-UNKNOWN-999 → degraded FaultEnrichment. |
| tests/e2e/test_real_routing.py | 64 | `test_sensor_fault_o2_fixed_voltage_via_routing_tag` | V1_ONLY | direct: use_v2_registry=False in body | ERR-SF-002 fires via O2_HISTORY routing tag + P0134 circuit DTC. |
| tests/e2e/test_real_routing.py | 90 | `test_sensor_fault_o2_lazy_via_perception_biased_high` | V1_ONLY | direct: use_v2_registry=False in body | ERR-SF-001 fires on an OBD-lean perception (bias verdict O2_SENSOR_BIASED_LOW since T-COMA |
| tests/e2e/test_real_routing.py | 119 | `test_sensor_fault_o2_lazy_via_perception_biased_low` | V1_ONLY | direct: use_v2_registry=False in body | ERR-SF-001 fires on an OBD-rich perception (bias verdict O2_SENSOR_BIASED_HIGH since T-COM |
| tests/e2e/test_real_routing.py | 146 | `test_vpwr_default_off_full_pipeline_matches_baseline` | SHARED | direct: use_v2_registry=False in body | The default aggregator ignores low VPWR and preserves pipeline output. |
| tests/e2e/test_real_routing.py | 169 | `test_vpwr_enabled_full_pipeline_suppresses_sensor_bias` | SHARED | direct: use_v2_registry=False in body | The live aggregator path passes low VPWR into the enabled detector gate. |
| tests/e2e/test_real_routing.py | 190 | `test_sensor_fault_o2_fixed_voltage_beats_lazy_when_dtc_present` | V1_ONLY | direct: use_v2_registry=False in body | ERR-SF-002 wins over ERR-SF-001 when both routing_tag AND |

## T-AUD-151 — 32 tests (V1_ONLY 29, SHARED 3, MIXED 0)

| file | line | test | class | how it reaches v1 | asserts |
|---|---|---|---|---|---|
| tests/unit/test_abstain_emit.py | 45 | `test_v1_abstain_floor` | V1_ONLY | direct: use_v2_registry=False in body; calls execute_triage_loop | V1 path: winner_score < 0.80 abstains with 'floor'. |
| tests/unit/test_abstain_emit.py | 66 | `test_v1_abstain_margin` | V1_ONLY | direct: use_v2_registry=False in body; calls execute_triage_loop | V1 path: winner_score - top2_score <= ABSTAIN_MARGIN (0.02, T-V3-3D) abstains with 'margin |
| tests/unit/test_abstain_emit.py | 93 | `test_v1_no_abstain` | V1_ONLY | direct: use_v2_registry=False in body; calls execute_triage_loop | V1 path: winner_score >= 0.80 and margin > ABSTAIN_MARGIN (0.02) does not abstain. |
| tests/unit/test_abstain_emit.py | 116 | `test_v1_healthy_no_abstain` | V1_ONLY | direct: use_v2_registry=False in body; calls execute_triage_loop | V1 path: no fault detected does not abstain. |
| tests/unit/test_abstain_family_margin.py | 100 | `test_v1_family_aware_margin` | V1_ONLY | direct: use_v2_registry=False in body; calls execute_triage_loop | V1 path: margin is computed against the first runner-up with a different family. |
| tests/unit/test_abstain_margin_002.py | 23 | `test_v1_family_aware_margin_002_boundary` | V1_ONLY | direct: use_v2_registry=False in body; calls execute_triage_loop | V1 path abstains at a different-family margin <= 0.02 and not above it. |
| tests/unit/test_differential_surfacing.py | 49 | `test_merge_siblings_populates_fault_family` | V1_ONLY | direct: use_v2_registry=False in body; calls _merge_differential_siblings | Runtime and editor-curated siblings carry KG-resolved fault families. |
| tests/unit/test_ecu_hardware_checker.py | 150 | `test_ecu_hw_inert_when_off` | V1_ONLY | helper _ecu_hw_router (unit/test_ecu_hardware_checker.py:56) | Flag-off and signature-not-met requests preserve baseline output. |
| tests/unit/test_ecu_hardware_checker.py | 173 | `test_ecu_hw_promotes_ecu_fault` | V1_ONLY | helper _ecu_hw_router (unit/test_ecu_hardware_checker.py:56); calls execute_triage_loop | The coherent lie promotes an ECU-fault row and emits evidence. |
| tests/unit/test_ecu_hardware_checker.py | 196 | `test_ecu_hw_rejects_bank_asymmetry` | V1_ONLY | helper _ecu_hw_router (unit/test_ecu_hardware_checker.py:56); calls execute_triage_loop | Bank-asymmetric railed trim remains BANK-FUSE territory. |
| tests/unit/test_fault_atlas_router_registry_select.py | 33 | `test_use_v2_registry_false_selects_v1_path` | V1_ONLY | direct: use_v2_registry=False in body | Explicit use_v2_registry=False sets the v1 (legacy) flag. |
| tests/unit/test_fault_atlas_router_registry_select.py | 51 | `test_env_var_does_not_override_explicit` | V1_ONLY | direct: USE_V2_REGISTRY in body | Explicit arg wins over any USE_V2_REGISTRY env value. |
| tests/unit/test_fault_atlas_router_v2.py | 102 | `test_v1_when_explicit_false` | V1_ONLY | direct: use_v2_registry=False in body | ``use_v2_registry=False`` → router stays on v1 path. |
| tests/unit/test_fault_atlas_router_v2.py | 166 | `test_explicit_false_selects_v1` | V1_ONLY | direct: use_v2_registry=False in body | Explicit ``use_v2_registry=False`` selects legacy. |
| tests/unit/test_fuel_system_gate.py | 84 | `test_fuelsys_inert_when_off` | V1_ONLY | helper _fuelsys_router (unit/test_fuel_system_gate.py:51) | Flag-off open loop and flag-on closed loop are byte-identical. |
| tests/unit/test_fuel_system_gate.py | 105 | `test_fuelsys_absent_is_inert` | V1_ONLY | helper _fuelsys_router (unit/test_fuel_system_gate.py:51) | An absent OBD-live fuel-system status preserves baseline output. |
| tests/unit/test_fuel_system_gate.py | 131 | `test_fuelsys_open_loop_demotes_trim` | V1_ONLY | helper _fuelsys_router (unit/test_fuel_system_gate.py:51); calls execute_triage_loop | Open loop demotes lean/rich evidence below the winner threshold. |
| tests/unit/test_ltft_cell_classification.py | 95 | `test_ltft_cell_pattern_classification` | V1_ONLY | calls _ltft_cell_pattern | Verify _ltft_cell_pattern handles vectors correctly. |
| tests/unit/test_ltft_cell_classification.py | 113 | `test_ltft_cell_inert_when_off` | V1_ONLY | helper _ltft_cell_router (unit/test_ltft_cell_classification.py:23) | Flag-off, absent-field, and within-spec inputs are byte-identical. |
| tests/unit/test_ltft_cell_classification.py | 144 | `test_ltft_cell_localised_routes_region` | V1_ONLY | helper _ltft_cell_router (unit/test_ltft_cell_classification.py:23); calls execute_triage_loop | LOCALISED load-cell evidence boosts lean_condition and fires span. |
| tests/unit/test_ltft_cell_classification.py | 178 | `test_ltft_cell_global_routes_supply` | V1_ONLY | helper _ltft_cell_router (unit/test_ltft_cell_classification.py:23); calls execute_triage_loop | GLOBAL load-cell evidence boosts both lean_condition and sensor_fault. |
| tests/unit/test_router_spans.py | 265 | `test_router_emits_5_phase_hierarchy` | V1_ONLY | calls execute_triage_loop | Running execute_triage_loop under tracing emits 5 child spans in order. |
| tests/unit/test_router_spans.py | 334 | `test_rank_emits_rule_scored_events` | V1_ONLY | calls execute_triage_loop | The rank span carries one rule_scored event per scored candidate. |
| tests/unit/test_router_spans.py | 370 | `test_prune_emits_rule_pruned_events` | V1_ONLY | calls execute_triage_loop | The prune span carries rule_pruned events for rules dropped before scoring. |
| tests/unit/test_router_spans.py | 405 | `test_threshold_miss_tag` | V1_ONLY | calls execute_triage_loop | When winner score < MIN_CONFIDENCE_THRESHOLD, rank span tags threshold_miss. |
| tests/unit/test_t_aud_77_rich_trim_gates.py | 49 | `test_rich_trim_gate` | SHARED | fixture rows (unit/test_t_aud_77_rich_trim_gates.py:17); helper _admits (unit/test_t_aud_77_rich_trim_gates.py:24) | assert _admits(rows[fault_id], ltft) is admitted |
| tests/unit/test_t_aud_79_trim_gates_g5c.py | 60 | `test_g5c_trim_gate` | SHARED | fixture rows (unit/test_t_aud_79_trim_gates_g5c.py:17); helper _admits (unit/test_t_aud_79_trim_gates_g5c.py:27) | assert _admits(rows[(fault_id, state[fault_id])], pid, value) is admitted |
| tests/unit/test_t_aud_83_map_gates_g7.py | 45 | `test_g7_map_gate` | SHARED | fixture rows (unit/test_t_aud_83_map_gates_g7.py:19); calls evaluate_operator | assert FaultAtlasRouter.evaluate_operator(c.operator, map_kpa, c.value) is admitted |
| tests/unit/test_t_coma_20_v1_without_dtc.py | 37 | `test_v1_path_without_dtc_output_gives_a_verdict` | V1_ONLY | direct: use_v2_registry=False in body | assert out.diagnostic_verdict.fault_code |
| tests/unit/test_ve_evidence_gate.py | 82 | `test_ve_gate_inert_when_off_or_unavailable` | V1_ONLY | helper _ve_router (unit/test_ve_evidence_gate.py:59) | Flag-off, trusted/unknown VE, and absent architecture are byte-identical. |
| tests/unit/test_ve_evidence_gate.py | 114 | `test_ve_dual_promotes_lean` | V1_ONLY | helper _ve_router (unit/test_ve_evidence_gate.py:59); calls execute_triage_loop | Dual-sensor idle-collapse evidence promotes the vacuum-leak member. |
| tests/unit/test_ve_evidence_gate.py | 143 | `test_ve_single_sensor_is_circular` | V1_ONLY | helper _ve_router (unit/test_ve_evidence_gate.py:59); calls execute_triage_loop | Single-sensor VE faults emit rationality evidence without a lean lift. |

## T-AUD-152 — 27 tests (V1_ONLY 21, SHARED 6, MIXED 0)

| file | line | test | class | how it reaches v1 | asserts |
|---|---|---|---|---|---|
| tests/unit/test_symptom_prior.py | 153 | `test_prior_lifts_misfire_family` | V1_ONLY | fixture router (unit/test_symptom_prior.py:48); calls execute_triage_loop | ERR-MF-002 (misfire) gets +0.10 score boost with running_rough. |
| tests/unit/test_symptom_prior.py | 194 | `test_prior_does_not_affect_non_target_family` | V1_ONLY | fixture router (unit/test_symptom_prior.py:48); calls execute_triage_loop | Prior does not boost non-misfire families even when symptom is present. |
| tests/unit/test_symptom_prior.py | 221 | `test_prior_respects_score_cap` | V1_ONLY | fixture router (unit/test_symptom_prior.py:48); calls execute_triage_loop | Prior boost is capped at 1.0 — cannot exceed absolute maximum. |
| tests/unit/test_symptom_prior.py | 241 | `test_prior_bounded_on_non_misfire_scenario` | V1_ONLY | fixture router (unit/test_symptom_prior.py:48); calls execute_triage_loop | Prior does not create false positives in NORMAL_OPERATION scenario. |
| tests/unit/test_symptom_prior.py | 278 | `test_blank_symptom_neutral` | V1_ONLY | fixture router (unit/test_symptom_prior.py:48); calls execute_triage_loop | Empty symptom_dna produces same result as missing _csv_primary_symptom. |
| tests/unit/test_symptom_prior.py | 310 | `test_unknown_symptom_neutral` | V1_ONLY | fixture router (unit/test_symptom_prior.py:48); calls execute_triage_loop | Unknown csv_primary_symptom value produces no prior boost. |
| tests/unit/test_symptom_prior.py | 335 | `test_none_symptom_neutral` | V1_ONLY | fixture router (unit/test_symptom_prior.py:48); calls execute_triage_loop | csv_primary_symptom='none' produces no prior boost (not in prior table). |
| tests/unit/test_symptom_prior.py | 356 | `test_prior_table_loaded` | SHARED | fixture router (unit/test_symptom_prior.py:48) | Prior table is loaded from symptom_prior.yaml. |
| tests/unit/test_symptom_prior.py | 364 | `test_hard_start_cold_prior` | SHARED | fixture router (unit/test_symptom_prior.py:48) | hard_start_cold → rich_mixture prior is loaded and correct. |
| tests/unit/test_symptom_prior.py | 369 | `test_non_starter_prior` | SHARED | fixture router (unit/test_symptom_prior.py:48) | non_starter → non_starter prior is loaded and correct. |
| tests/unit/test_symptom_prior.py | 379 | `test_ctxmod_inert_when_off` | V1_ONLY | direct: use_v2_registry=False in body; calls execute_triage_loop | A payload with environmental_conditions.load_state set, flag off -> identical output to ba |
| tests/unit/test_symptom_prior.py | 423 | `test_ctxmod_modulates_prior` | V1_ONLY | direct: use_v2_registry=False in body; calls execute_triage_loop | Same symptom under two load_state values, flag on -> different (bounded) symptom-prior wei |
| tests/unit/test_symptom_prior.py | 463 | `test_ctxmod_caps_at_065` | V1_ONLY | direct: use_v2_registry=False in body; calls execute_triage_loop | A load_state that would push the prior past 0.65 -> weight clamped to 0.65. |
| tests/unit/test_tag_discriminator.py | 156 | `test_catalyst_history_lifts_catalyst_family` | V1_ONLY | fixture router (unit/test_tag_discriminator.py:50); calls execute_triage_loop | CATALYST_HISTORY tag boosts catalyst_failure rules. |
| tests/unit/test_tag_discriminator.py | 194 | `test_lean_history_lifts_lean_family` | V1_ONLY | fixture router (unit/test_tag_discriminator.py:50); calls execute_triage_loop | LEAN_HISTORY tag boosts lean_condition rules. |
| tests/unit/test_tag_discriminator.py | 213 | `test_misfire_history_lifts_misfire_family` | V1_ONLY | fixture router (unit/test_tag_discriminator.py:50); calls execute_triage_loop | MISFIRE_HISTORY tag boosts misfire rules. |
| tests/unit/test_tag_discriminator.py | 254 | `test_bounded_discriminator_does_not_override_strong_contradiction` | V1_ONLY | fixture router (unit/test_tag_discriminator.py:50); calls execute_triage_loop | Discriminator cannot single-handedly beat a strongly-scored contradicting winner. |
| tests/unit/test_tag_discriminator.py | 274 | `test_discriminator_respects_score_cap` | V1_ONLY | fixture router (unit/test_tag_discriminator.py:50); calls execute_triage_loop | Discriminator boost is capped at 1.0 — cannot exceed absolute maximum. |
| tests/unit/test_tag_discriminator.py | 293 | `test_empty_routing_tags_neutral` | V1_ONLY | fixture router (unit/test_tag_discriminator.py:50); calls execute_triage_loop | Empty routing_tags list produces same result as pre-change. |
| tests/unit/test_tag_discriminator.py | 308 | `test_unmapped_tag_neutral` | V1_ONLY | fixture router (unit/test_tag_discriminator.py:50); calls execute_triage_loop | A tag not in the discriminator table produces no lift. |
| tests/unit/test_tag_discriminator.py | 346 | `test_tag_not_in_table_neutral` | V1_ONLY | fixture router (unit/test_tag_discriminator.py:50); calls execute_triage_loop | Tag present in routing_tags but absent from discriminator table → neutral. |
| tests/unit/test_tag_discriminator.py | 388 | `test_discriminator_table_loaded` | SHARED | fixture router (unit/test_tag_discriminator.py:50) | Discriminator table is loaded from tag_discriminator.yaml. |
| tests/unit/test_tag_discriminator.py | 400 | `test_all_mapped_families_are_valid` | SHARED | fixture router (unit/test_tag_discriminator.py:50) | Every family in discriminator table maps to a valid FaultFamily value. |
| tests/unit/test_tag_discriminator.py | 413 | `test_all_mapped_tags_are_valid_dtc_routing_tags` | SHARED | fixture router (unit/test_tag_discriminator.py:50) | Every key in discriminator table is a valid DTCRoutingTag literal. |
| tests/unit/test_tag_discriminator.py | 428 | `test_multiple_tags_independent_lifts` | V1_ONLY | fixture router (unit/test_tag_discriminator.py:50); calls execute_triage_loop | Multiple routing_tags each independently boost their mapped families. |
| tests/unit/test_tag_discriminator.py | 448 | `test_poa_history_lifts_mechanical_wear` | V1_ONLY | fixture router (unit/test_tag_discriminator.py:50); calls execute_triage_loop | POA_HISTORY tag boosts mechanical_wear family. |
| tests/unit/test_tag_discriminator.py | 461 | `test_ecu_internal_history_lifts_ecu_fault` | V1_ONLY | fixture router (unit/test_tag_discriminator.py:50); calls execute_triage_loop | ECU_INTERNAL_HISTORY tag boosts ecu_fault family. |

## T-AUD-153 — 31 tests (V1_ONLY 3, SHARED 28, MIXED 0)

| file | line | test | class | how it reaches v1 | asserts |
|---|---|---|---|---|---|
| tests/unit/test_fault_atlas_router.py | 441 | `test_load_registry_populates_rules` | SHARED | fixture router (unit/test_fault_atlas_router.py:70) | Registry loads at least the 3 starter rules + catalyst batches. |
| tests/unit/test_fault_atlas_router.py | 446 | `test_registry_rules_are_parsed` | SHARED | fixture router (unit/test_fault_atlas_router.py:70) | Every loaded rule is a RegistryRow with required fields. |
| tests/unit/test_fault_atlas_router.py | 455 | `test_registry_remediation_map_loaded` | SHARED | fixture router (unit/test_fault_atlas_router.py:70) | Remediation map is loaded from registry JSON. |
| tests/unit/test_fault_atlas_router.py | 460 | `test_generate_remediation_returns_string` | SHARED | fixture router (unit/test_fault_atlas_router.py:70); calls generate_remediation | Known fault_name returns a remediation string. |
| tests/unit/test_fault_atlas_router.py | 466 | `test_generate_remediation_unknown_returns_empty` | SHARED | fixture router (unit/test_fault_atlas_router.py:70); calls generate_remediation | Unknown fault_name returns empty string. |
| tests/unit/test_fault_atlas_router.py | 480 | `TestOperatorEvaluator::test_equals_match` | SHARED | calls evaluate_operator | assert FaultAtlasRouter.evaluate_operator("EQUALS", 5.0, 5.0) |
| tests/unit/test_fault_atlas_router.py | 483 | `TestOperatorEvaluator::test_equals_mismatch` | SHARED | calls evaluate_operator | assert not FaultAtlasRouter.evaluate_operator("EQUALS", 5.0, 3.0) |
| tests/unit/test_fault_atlas_router.py | 486 | `TestOperatorEvaluator::test_in_range_inside` | SHARED | calls evaluate_operator | assert FaultAtlasRouter.evaluate_operator("IN_RANGE", 35.0, [30.0, 50.0]) |
| tests/unit/test_fault_atlas_router.py | 489 | `TestOperatorEvaluator::test_in_range_below` | SHARED | calls evaluate_operator | assert not FaultAtlasRouter.evaluate_operator("IN_RANGE", 20.0, [30.0, 50.0]) |
| tests/unit/test_fault_atlas_router.py | 492 | `TestOperatorEvaluator::test_in_range_above` | SHARED | calls evaluate_operator | assert not FaultAtlasRouter.evaluate_operator("IN_RANGE", 60.0, [30.0, 50.0]) |
| tests/unit/test_fault_atlas_router.py | 495 | `TestOperatorEvaluator::test_in_range_boundary` | SHARED | calls evaluate_operator | assert FaultAtlasRouter.evaluate_operator("IN_RANGE", 30.0, [30.0, 50.0]) |
| tests/unit/test_fault_atlas_router.py | 499 | `TestOperatorEvaluator::test_greater_than_true` | SHARED | calls evaluate_operator | assert FaultAtlasRouter.evaluate_operator("GREATER_THAN", 20.0, 15.0) |
| tests/unit/test_fault_atlas_router.py | 502 | `TestOperatorEvaluator::test_greater_than_false` | SHARED | calls evaluate_operator | assert not FaultAtlasRouter.evaluate_operator("GREATER_THAN", 10.0, 15.0) |
| tests/unit/test_fault_atlas_router.py | 505 | `TestOperatorEvaluator::test_greater_than_equal_is_false` | SHARED | calls evaluate_operator | GREATER_THAN is strict — equality does NOT pass. |
| tests/unit/test_fault_atlas_router.py | 509 | `TestOperatorEvaluator::test_less_than_true` | SHARED | calls evaluate_operator | assert FaultAtlasRouter.evaluate_operator("LESS_THAN", 50.0, 75.0) |
| tests/unit/test_fault_atlas_router.py | 512 | `TestOperatorEvaluator::test_less_than_false` | SHARED | calls evaluate_operator | assert not FaultAtlasRouter.evaluate_operator("LESS_THAN", 100.0, 75.0) |
| tests/unit/test_fault_atlas_router.py | 515 | `TestOperatorEvaluator::test_less_than_or_equal_match` | SHARED | calls evaluate_operator | assert FaultAtlasRouter.evaluate_operator("LESS_THAN_OR_EQUAL", -23.0, -23.0) |
| tests/unit/test_fault_atlas_router.py | 518 | `TestOperatorEvaluator::test_less_than_or_equal_below` | SHARED | calls evaluate_operator | assert FaultAtlasRouter.evaluate_operator("LESS_THAN_OR_EQUAL", -30.0, -23.0) |
| tests/unit/test_fault_atlas_router.py | 521 | `TestOperatorEvaluator::test_less_than_or_equal_above` | SHARED | calls evaluate_operator | assert not FaultAtlasRouter.evaluate_operator("LESS_THAN_OR_EQUAL", -10.0, -23.0) |
| tests/unit/test_fault_atlas_router.py | 524 | `TestOperatorEvaluator::test_greater_than_or_equal_match` | SHARED | calls evaluate_operator | assert FaultAtlasRouter.evaluate_operator("GREATER_THAN_OR_EQUAL", 10.0, 10.0) |
| tests/unit/test_fault_atlas_router.py | 527 | `TestOperatorEvaluator::test_greater_than_or_equal_above` | SHARED | calls evaluate_operator | assert FaultAtlasRouter.evaluate_operator("GREATER_THAN_OR_EQUAL", 15.0, 10.0) |
| tests/unit/test_fault_atlas_router.py | 530 | `TestOperatorEvaluator::test_greater_than_or_equal_below` | SHARED | calls evaluate_operator | assert not FaultAtlasRouter.evaluate_operator("GREATER_THAN_OR_EQUAL", 5.0, 10.0) |
| tests/unit/test_fault_atlas_router.py | 533 | `TestOperatorEvaluator::test_deviates_from_target_scalar` | SHARED | calls evaluate_operator | DEVIATES_FROM_TARGET with scalar value uses 10% tolerance. |
| tests/unit/test_fault_atlas_router.py | 539 | `TestOperatorEvaluator::test_deviates_from_target_within_tolerance` | SHARED | calls evaluate_operator | assert not FaultAtlasRouter.evaluate_operator( |
| tests/unit/test_fault_atlas_router.py | 544 | `TestOperatorEvaluator::test_deviates_from_target_explicit_tolerance` | SHARED | calls evaluate_operator | DEVIATES_FROM_TARGET with [target, tolerance] tuple. |
| tests/unit/test_fault_atlas_router.py | 553 | `TestOperatorEvaluator::test_none_runtime_value_returns_false` | SHARED | calls evaluate_operator | Missing PID → cannot satisfy constraint. |
| tests/unit/test_fault_atlas_router.py | 557 | `TestOperatorEvaluator::test_unknown_operator_returns_false` | SHARED | calls evaluate_operator | assert not FaultAtlasRouter.evaluate_operator("BOGUS_OP", 5.0, 5.0) |
| tests/unit/test_fault_atlas_router.py | 560 | `TestOperatorEvaluator::test_list_runtime_value_returns_false` | SHARED | calls evaluate_operator | Non-scalar runtime values cannot be compared. |
| tests/unit/test_fault_atlas_router.py | 570 | `test_prune_removes_wrong_horizon` | V1_ONLY | fixture router (unit/test_fault_atlas_router.py:70); calls _prune_candidates | Rows not targeting the given horizon are dropped. |
| tests/unit/test_fault_atlas_router.py | 583 | `test_prune_keeps_matching_horizon` | V1_ONLY | fixture router (unit/test_fault_atlas_router.py:70); calls _prune_candidates | Rows targeting the given horizon are kept. |
| tests/unit/test_fault_atlas_router.py | 595 | `test_prune_removes_wrong_chemistry` | V1_ONLY | fixture router (unit/test_fault_atlas_router.py:70); calls _prune_candidates | Rows with non-matching gas_lab_state are dropped. |

## T-AUD-154 — 31 tests (V1_ONLY 23, SHARED 8, MIXED 0)

| file | line | test | class | how it reaches v1 | asserts |
|---|---|---|---|---|---|
| tests/unit/test_fault_atlas_router.py | 613 | `test_triage_loop_egr_valve_legacy` | V1_ONLY | fixture router (unit/test_fault_atlas_router.py:70); calls execute_triage_loop | ERR-E1-M032 routes correctly with EGR chemistry + DTC on legacy horizon. |
| tests/unit/test_fault_atlas_router.py | 633 | `test_triage_loop_catalyst_downstream_o2_boundary` | V1_ONLY | fixture router (unit/test_fault_atlas_router.py:70); calls execute_triage_loop | T-AUD-116/141: dead cat (ERR-CF-004, 0.1-0.9 V mirror) below 0.6 V; ERR-CF-001 from 0.6 V |
| tests/unit/test_fault_atlas_router.py | 649 | `test_triage_loop_hpfp_seal_leak_modern` | V1_ONLY | fixture router (unit/test_fault_atlas_router.py:70); calls execute_triage_loop | T-FX-PURGE-2: MODERN-only ERR-E3-F501 stripped — no winner expected. |
| tests/unit/test_fault_atlas_router.py | 662 | `test_triage_loop_coil_arc_misfire` | V1_ONLY | fixture router (unit/test_fault_atlas_router.py:70); calls execute_triage_loop | ERR-E2-I104 routes with IGNITION_MISFIRE + high SHRTFT + P030x. |
| tests/unit/test_fault_atlas_router.py | 676 | `test_triage_loop_catalyst_masking_rich` | V1_ONLY | fixture router (unit/test_fault_atlas_router.py:70); calls execute_triage_loop | ERR-CF-005 (catalyst_masking_rich_engine) routes with NORMAL_OPERATION |
| tests/unit/test_fault_atlas_router.py | 693 | `test_triage_loop_no_match_returns_none_winner` | V1_ONLY | fixture router (unit/test_fault_atlas_router.py:70); calls execute_triage_loop | When no rule fires, winner is None (OPTIMAL_HEALTH path). |
| tests/unit/test_fault_atlas_router.py | 705 | `test_triage_loop_poa_signature_injects_tag` | V1_ONLY | fixture router (unit/test_fault_atlas_router.py:70); calls execute_triage_loop | POA_SIGNATURE chemical_state injects POA_HISTORY routing tag. |
| tests/unit/test_fault_atlas_router.py | 719 | `test_triage_loop_dtc_require_match_blocks_when_no_match` | V1_ONLY | fixture router (unit/test_fault_atlas_router.py:70); calls execute_triage_loop | REQUIRE_MATCH strategy: rule must NOT fire when DTCs don't match. |
| tests/unit/test_fault_atlas_router.py | 736 | `test_triage_loop_exhaust_leak_with_positive_ltft` | V1_ONLY | fixture router (unit/test_fault_atlas_router.py:70); calls execute_triage_loop | ERR-EL-001 routes with EXHAUST_AIR_LEAK + positive LTFT >= 10. |
| tests/unit/test_fault_atlas_router.py | 752 | `test_triage_loop_runner_ups_populated` | V1_ONLY | fixture router (unit/test_fault_atlas_router.py:70); calls execute_triage_loop | When multiple candidates pass, runner-ups are returned. |
| tests/unit/test_fault_atlas_router.py | 770 | `test_bank_fuse_inert_when_off` | V1_ONLY | helper _bank_fuse_router (unit/test_fault_atlas_router.py:250) | Flag-off, absent-field, and symmetric bank inputs are byte-identical. |
| tests/unit/test_fault_atlas_router.py | 797 | `test_bank_fuse_asymmetric_biases_family` | V1_ONLY | helper _bank_fuse_router (unit/test_fault_atlas_router.py:250); calls execute_triage_loop | Asymmetric bank evidence promotes a bank-localized runner-up and emits a span. |
| tests/unit/test_fault_atlas_router.py | 832 | `test_bank_fuse_legacy_caps_confidence` | V1_ONLY | helper _bank_fuse_router (unit/test_fault_atlas_router.py:250); calls _bank_asymmetry_verdict,execute_triage_loop | LEGACY bank evidence is capped below ADAPTIVE/MODERN evidence. |
| tests/unit/test_fault_atlas_router.py | 859 | `test_ecu_fuse_inert_when_off` | V1_ONLY | helper _ecu_fuse_router (unit/test_fault_atlas_router.py:312) | Flag-off and every falsy ECU-fuse guard preserve baseline output. |
| tests/unit/test_fault_atlas_router.py | 924 | `test_ecu_fuse_promotes_ecu_fault` | V1_ONLY | helper _ecu_fuse_router (unit/test_fault_atlas_router.py:312); calls execute_triage_loop | Railed symmetric trim plus divergent lambda promotes ECU-fault evidence. |
| tests/unit/test_fault_atlas_router.py | 957 | `test_ecu_fuse_rejects_real_lean` | V1_ONLY | helper _ecu_fuse_router (unit/test_fault_atlas_router.py:312); calls _ecu_fault_verdict,execute_triage_loop | Perception agreement leaves a real lean/rich candidate untouched. |
| tests/unit/test_fault_atlas_router.py | 976 | `test_ecu_fuse_rejects_asymmetric` | V1_ONLY | helper _ecu_fuse_router (unit/test_fault_atlas_router.py:312); calls _ecu_fault_verdict,execute_triage_loop | Railed but bank-asymmetric trim remains BANK-FUSE territory. |
| tests/unit/test_fault_atlas_router.py | 995 | `test_o2_offset_inert_when_off` | V1_ONLY | helper _o2_offset_router (unit/test_fault_atlas_router.py:374); calls _resolve_o2_sensor_fault | Flag-off, absent OBD, and unavailable helper inputs preserve baseline. |
| tests/unit/test_fault_atlas_router.py | 1030 | `test_o2_offset_promotes_sensor_fault` | V1_ONLY | helper _o2_offset_router (unit/test_fault_atlas_router.py:374); calls execute_triage_loop | Candidate plus stoichiometric gas truth promotes sensor-fault evidence. |
| tests/unit/test_fault_atlas_router.py | 1058 | `test_o2_offset_rejects_real_lean` | V1_ONLY | helper _o2_offset_router (unit/test_fault_atlas_router.py:374); calls _resolve_o2_sensor_fault,execute_triage_loop | Candidate plus genuinely lean gas remains inert. |
| tests/unit/test_fault_atlas_router.py | 1092 | `test_o2_offset_non_candidate_inert` | V1_ONLY | helper _o2_offset_router (unit/test_fault_atlas_router.py:374); calls execute_triage_loop | Non-candidate O2 modes remain byte-identical with the flag enabled. |
| tests/unit/test_fault_atlas_router.py | 1120 | `test_perception_axis_still_live` | SHARED | direct: use_v2_registry=False in body | The standard route still invokes the unchanged perception detector. |
| tests/unit/test_fault_atlas_router.py | 1159 | `test_catalyst_override_triggers_on_p030x_flashing` | SHARED | fixture router (unit/test_fault_atlas_router.py:70); calls execute_triage_loop | mil_flashing + P030x → CRITICAL_IMMEDIATE_STOP. |
| tests/unit/test_fault_atlas_router.py | 1184 | `test_catalyst_override_no_trigger_without_flashing` | SHARED | fixture router (unit/test_fault_atlas_router.py:70); calls execute_triage_loop | P030x without mil_flashing does NOT trigger override. |
| tests/unit/test_fault_atlas_router.py | 1210 | `test_catalyst_override_no_trigger_without_p030x` | SHARED | fixture router (unit/test_fault_atlas_router.py:70); calls execute_triage_loop | mil_flashing without P030x does NOT trigger override. |
| tests/unit/test_fault_atlas_router.py | 1241 | `test_route_returns_orchestrator_output` | SHARED | fixture router (unit/test_fault_atlas_router.py:70) | route() returns a valid OrchestratorFinalUIOutput. |
| tests/unit/test_fault_atlas_router.py | 1256 | `test_route_optimal_health_path` | SHARED | fixture router (unit/test_fault_atlas_router.py:70) | When no rule fires, route() returns OPTIMAL_HEALTH. |
| tests/unit/test_fault_atlas_router.py | 1268 | `test_route_populates_performance_analytics` | SHARED | fixture router (unit/test_fault_atlas_router.py:70) | route() includes Stage D analytics in the output. |
| tests/unit/test_fault_atlas_router.py | 1281 | `test_route_populates_fault_enrichment` | SHARED | fixture router (unit/test_fault_atlas_router.py:70) | route() includes KG enrichment for the winning fault. |
| tests/unit/test_fault_atlas_router.py | 1300 | `test_merge_siblings_caps_at_five` | V1_ONLY | fixture router (unit/test_fault_atlas_router.py:70); calls _merge_differential_siblings | Max 5 siblings regardless of input sizes. |
| tests/unit/test_fault_atlas_router.py | 1317 | `test_merge_siblings_runtime_first` | V1_ONLY | fixture router (unit/test_fault_atlas_router.py:70); calls _merge_differential_siblings | Runtime entries come before editor-curated ones. |

## T-AUD-155 — 32 tests (V1_ONLY 30, SHARED 2, MIXED 0)

| file | line | test | class | how it reaches v1 | asserts |
|---|---|---|---|---|---|
| tests/unit/test_fault_atlas_router.py | 1334 | `test_merge_siblings_deduplicates` | V1_ONLY | fixture router (unit/test_fault_atlas_router.py:70); calls _merge_differential_siblings | Same fault_id in both runtime and editor → runtime wins, no duplicate. |
| tests/unit/test_fault_atlas_router.py | 1413 | `test_resolve_pid_known` | V1_ONLY | fixture router (unit/test_fault_atlas_router.py:70); calls _resolve_pid | OBD-owned PID names resolve from OBDLiveDataPayload mirror fields. |
| tests/unit/test_fault_atlas_router.py | 1428 | `test_resolve_o2_pids_from_obd_freeze_frame_pids` | V1_ONLY | fixture router (unit/test_fault_atlas_router.py:70); calls _resolve_pid | Option A: SF O2 evidence comes from ferried OBD freeze_frame_pids. |
| tests/unit/test_fault_atlas_router.py | 1443 | `test_resolve_pid_falls_back_to_dtc_freeze_frame_when_obd_mirror_missing` | V1_ONLY | fixture router (unit/test_fault_atlas_router.py:70); calls _resolve_pid | Pre-Wired fixtures keep working until OBDLiveDataPayload is forwarded. |
| tests/unit/test_fault_atlas_router.py | 1456 | `test_resolve_pid_manifold_vacuum` | V1_ONLY | fixture router (unit/test_fault_atlas_router.py:70); calls _resolve_pid | manifold_vacuum_kpa = barometric - manifold pressure. |
| tests/unit/test_fault_atlas_router.py | 1466 | `test_resolve_pid_none_when_missing` | V1_ONLY | fixture router (unit/test_fault_atlas_router.py:70); calls _resolve_pid | Missing PID returns None. |
| tests/unit/test_fault_atlas_router.py | 1473 | `test_resolve_pid_unknown_returns_none` | V1_ONLY | fixture router (unit/test_fault_atlas_router.py:70); calls _resolve_pid | Unknown PID name returns None. |
| tests/unit/test_fault_atlas_router.py | 1485 | `test_build_differential_siblings_from_kg_node` | SHARED | fixture router (unit/test_fault_atlas_router.py:70); calls build_differential_siblings | Existing method still works with KG nodes. |
| tests/unit/test_fault_atlas_router.py | 1501 | `test_catalyst_failure_family_routes` | V1_ONLY | fixture router (unit/test_fault_atlas_router.py:70); calls execute_triage_loop | A catalyst_failure scenario routes to a catalyst rule. |
| tests/unit/test_fault_atlas_router.py | 1515 | `test_exhaust_leak_family_routes` | V1_ONLY | fixture router (unit/test_fault_atlas_router.py:70); calls execute_triage_loop | An exhaust_leak scenario routes correctly. |
| tests/unit/test_fault_atlas_router.py | 1529 | `test_ignition_fault_family_routes` | V1_ONLY | fixture router (unit/test_fault_atlas_router.py:70); calls execute_triage_loop | An ignition_fault scenario routes correctly. |
| tests/unit/test_fault_atlas_router.py | 1548 | `test_rich_misfire_routes_to_misfire_family` | V1_ONLY | fixture router (unit/test_fault_atlas_router.py:70); calls execute_triage_loop | RICH_MISFIRE survives Phase-2 pruning and routes to misfire family. |
| tests/unit/test_fault_atlas_router.py | 1568 | `test_vvt_failure_routes_to_cam_timing` | V1_ONLY | fixture router (unit/test_fault_atlas_router.py:70); calls execute_triage_loop | VVT_FAILURE survives Phase-2 pruning and routes to cam_timing family. |
| tests/unit/test_fault_atlas_router.py | 1592 | `test_threshold_miss_suppresses_low_confidence_winner` | V1_ONLY | fixture router (unit/test_fault_atlas_router.py:70); calls execute_triage_loop | Winner scoring < 0.70 is suppressed → no_fault path. |
| tests/unit/test_fault_atlas_router.py | 1617 | `test_threshold_pass_when_score_at_or_above_boundary` | V1_ONLY | fixture router (unit/test_fault_atlas_router.py:70); calls execute_triage_loop | Winner scoring >= 0.70 still routes correctly (regression guard). |
| tests/unit/test_fault_atlas_router.py | 1664 | `TestModernFamiliesAbsentInScope::test_stripped_fault_ids_absent_from_live_router_registry` | SHARED | fixture router (unit/test_fault_atlas_router.py:70) | The live legacy router registry does not contain stripped rules. |
| tests/unit/test_fault_atlas_router.py | 1685 | `TestModernFamiliesAbsentInScope::test_modern_family_not_top1_for_legacy_fixture` | V1_ONLY | fixture router (unit/test_fault_atlas_router.py:70); calls execute_triage_loop | In-scope LEGACY fixture does NOT surface MODERN-only family as top-1. |
| tests/unit/test_fault_atlas_router.py | 1703 | `TestModernFamiliesAbsentInScope::test_modern_family_not_top1_for_adaptive_fixture` | V1_ONLY | fixture router (unit/test_fault_atlas_router.py:70); calls execute_triage_loop | In-scope ADAPTIVE fixture does NOT surface MODERN-only family as top-1. |
| tests/unit/test_fault_atlas_router.py | 1721 | `TestModernFamiliesAbsentInScope::test_legacy_in_scope_routing_unchanged` | V1_ONLY | fixture router (unit/test_fault_atlas_router.py:70); calls execute_triage_loop | In-scope LEGACY fixture still routes correctly after denoise. |
| tests/unit/test_fault_atlas_router.py | 1741 | `TestModernFamiliesAbsentInScope::test_adaptive_in_scope_routing_unchanged` | V1_ONLY | fixture router (unit/test_fault_atlas_router.py:70); calls execute_triage_loop | In-scope ADAPTIVE fixture still routes correctly after denoise. |
| tests/unit/test_fault_atlas_router.py | 1821 | `test_misfire_loc_inert_when_off` | V1_ONLY | helper _misfire_loc_router (unit/test_fault_atlas_router.py:1760) | Misfire localiser has no effect if flag is off or counts are absent/unavailable. |
| tests/unit/test_fault_atlas_router.py | 1855 | `test_misfire_loc_single_cylinder` | V1_ONLY | helper _misfire_loc_router (unit/test_fault_atlas_router.py:1760); calls execute_triage_loop | Dominating cylinder misfire + high positive trim biases toward local faults and away from |
| tests/unit/test_fault_atlas_router.py | 1892 | `test_misfire_loc_global` | V1_ONLY | helper _misfire_loc_router (unit/test_fault_atlas_router.py:1760); calls execute_triage_loop | Global spread misfire + high positive trim biases toward fuelling/starvation branch (lean_ |
| tests/unit/test_fault_atlas_router.py | 2011 | `test_maf_lin_inert_when_off` | V1_ONLY | helper _maf_lin_router (unit/test_fault_atlas_router.py:1928) | MAF linearity ladder is inert if the flag is off or delta is None. |
| tests/unit/test_fault_atlas_router.py | 2043 | `test_maf_lin_drift_routes_lc002` | V1_ONLY | fixture router (unit/test_fault_atlas_router.py:70); helper _maf_lin_router (unit/test_fault_atlas_router.py:1928); calls execute_triage_loop | Calibration drift (5-12%) raises ERR-LC-002 rank and emits trace. |
| tests/unit/test_fault_atlas_router.py | 2074 | `test_maf_lin_component_routes_p0101` | V1_ONLY | helper _maf_lin_router (unit/test_fault_atlas_router.py:1928); calls execute_triage_loop | Component fault (>12%) raises P0101 rank and demotes P0102. 4.0% is inert. |
| tests/unit/test_fault_atlas_router.py | 2248 | `test_nostart_inert_when_off` | V1_ONLY | helper _nostart_router (unit/test_fault_atlas_router.py:2161) | Flag-off and dtc_lab_output-None are byte-identical to baseline. |
| tests/unit/test_fault_atlas_router.py | 2280 | `test_nostart_no_aborted_inert` | V1_ONLY | helper _nostart_router (unit/test_fault_atlas_router.py:2161) | Monitors present but no MONITOR_ABORTED → byte-identical to baseline. |
| tests/unit/test_fault_atlas_router.py | 2312 | `test_nostart_security_lockout` | V1_ONLY | helper _nostart_router (unit/test_fault_atlas_router.py:2161); calls execute_triage_loop | MONITOR_ABORTED + ff_fuel_spark_cut_at_crank=True → ERR-NS-005 promoted. |
| tests/unit/test_fault_atlas_router.py | 2345 | `test_nostart_mechanical` | V1_ONLY | helper _nostart_router (unit/test_fault_atlas_router.py:2161); calls execute_triage_loop | MONITOR_ABORTED + ff_fuel_spark_cut_at_crank=False → mechanical node promoted. |
| tests/unit/test_fault_atlas_router.py | 2380 | `test_nostart_helper_unavailable` | V1_ONLY | calls _no_start_branch | _no_start_branch returns UNAVAILABLE when inputs are absent. |
| tests/unit/test_fault_atlas_router.py | 2387 | `test_nostart_helper_states` | V1_ONLY | calls _no_start_branch | _no_start_branch classifies security vs mechanical correctly. |
