# BDD — COMLab

**Status:** Approved
**Version:** 1.0
**Date:** 2026-06-21
**Authored from:** `_skills/doc/BDD.md` (Gherkin Given/When/Then, declarative, one behaviour per scenario)
**Code baseline:** COMLab v2 as-built (`labs/comlab/comlab/`)

These are **executable specifications** for COMLab's observable behaviour at its
two public boundaries: `core/lab_pipeline_aggregator.LabPipelineAggregator.process()`
(the full pipeline) and `core/fault_atlas_router.FaultAtlasRouter.route()` (Stage
B→E). Each scenario is declarative — it states what the fusion spine does for a
given inbound request, never how. Every feature names the test module(s) that
exercise it, so the scenarios stay honest against `pytest`. Numeric values are
illustrative of the documented bands (see LLD / ADRs); they are not new thresholds.

**Scope reminder (ADR-0004):** petrol 1990–2010, Euro 1–5. Post-2010 Euro 6+
technology (SAI, GPF/DPF, LSPI) is out of scope — there are no scenarios for it
because there are no fields for it.

A shared vocabulary used throughout:

- **A request** = one `OrchestratorInboundRequest` (vehicle DNA + gas/OBD/DTC
  payloads + symptom DNA).
- **The verdict** = the `diagnostic_verdict` block of `OrchestratorFinalUIOutput`
  (fault id/name/family, confidence, remediation, siblings).
- **The directive** = the `LabRoutingDirective` from `symptom_router.route_symptom`.
- **A horizon** = `HORIZON_LEGACY` / `HORIZON_ADAPTIVE` / `HORIZON_MODERN`,
  pre-resolved by DNALab.

---

## 0. Shipped-code deltas (T-AUD-18e)

Parts of this document predate the shipped package. Where the text and this table disagree, the table states the code (measured by T-AUD-11g, re-checked on `fix/T-AUD-18d`). The behaviour decisions are T-AUD-3's; when it changes the code, it updates this table.

| BDD says | Shipped code |
|---|---|
| Feature "Stage-A fatal gates honour suppression" | the scenarios hold with `enable_fatal_gates=True`, the default of `LabPipelineAggregator` and `wired.composition.diagnose()` (T-AUD-885) |
| "All four labs reporting cleanly is full fusion": `processing_confidence_rating is HIGH_ASSURANCE` | the rating is the band of the verdict's own score (wiki 09 CONCEPT_CONF_TIER: ≥ 0.80 HIGH, ≥ 0.50 DEGRADED, else LOW), capped at `DEGRADED_ASSURANCE` under `GAS_DOMINANT` and `LOW_CERTAINTY` for an abstained verdict or an INVALID gas sample (T-COMA-21, T-COMA-17); a clean request is HIGH when its score is ≥ 0.80 |

---

## Feature: Contract validation at the ingestion gate
*Tests: `unit/test_lab_pipeline_aggregator.py` (the two validation tests), `unit/test_t_coma_19_known_horizon.py`, `unit/test_vocabulary_sae_iso_conformance.py`*

```gherkin
Scenario: A well-formed payload is accepted
  Given an inbound request that conforms to OrchestratorInboundRequest
  When the payload is validated
  Then validation passes and the pipeline proceeds to Stage A

Scenario: A malformed DTC string is rejected
  Given a request whose confirmed_dtcs contains "X1234"
  When the payload is validated
  Then validation fails with ERR-CONTRACT-001

Scenario: An air-metering strategy inconsistent with its sensors is rejected
  Given a request with air_metering_strategy DUAL_MAF_MAP_CROSSCHECK
    But has_map_sensor is false
  When the payload is validated
  Then validation fails with ERR-CONTRACT-002

Scenario: A downstream trim role without a downstream sensor is rejected
  Given a request whose downstream_trim_role is SECONDARY_FUEL_TRIM
    But downstream_o2_present is false
  When the payload is validated
  Then validation fails with ERR-CONTRACT-003
```

---

## Feature: Stage-A fatal gates honour suppression
*Tests: `unit/test_fatal_gate_wiring.py`, `unit/test_t_coma_17_gas_sample_reasons.py`, `apps/wired/tests/test_fatal_gate.py`*

```gherkin
Scenario: An invalid gas sample aborts the session
  Given a running-engine request whose gas sample_validity is INVALID
  When the fatal gates run
  Then the session aborts with ERR-ABORT-001
    And the output degradation_mode is FATAL_INCOMPLETE

Scenario: A borderline gas sample is allowed through
  Given a request whose gas sample_validity is BORDERLINE
  When the fatal gates run
  Then the gas-sample gate passes

Scenario: A cold engine aborts the session
  Given a request whose obd_live_data.engine_warmed is false
  When the fatal gates run
  Then the session aborts with ERR-ABORT-002

Scenario: An undecodable VIN goes to basic mode
  Given a request whose vin_confidence is NONE
  When the fatal gates run
  Then the session is not aborted
    And it is diagnosed in basic mode

Scenario: A non-start engine does not abort on missing gas data
  Given a request whose symptom engine_state is will_not_start
    And no valid gas sample is present
  When the fatal gates run
  Then the gas-sample gate is skipped (suppress_gaslab)
    And the session proceeds
```

---

## Feature: Symptom routing suppresses the right lab sections
*Tests: `unit/test_symptom_router.py`*

```gherkin
Scenario: A no-start engine suppresses gas, live PIDs, and monitors
  Given a symptom DNA with engine_state will_not_start
  When the symptom is routed
  Then suppress_gaslab, suppress_obd_live_pids, and suppress_mode06_ui are set
    And reasons include NON_STARTER_NO_EXHAUST

Scenario: A cranking engine suppresses live PIDs only
  Given a symptom DNA with engine_state cranking
  When the symptom is routed
  Then suppress_obd_live_pids is set
    And gas and monitor sections are not suppressed

Scenario: A cold-only complaint activates the cold-start hypothesis
  Given a symptom DNA with occurs_during cold_only
  When the symptom is routed
  Then cold_start_mode is set
    And reasons include COLD_START_HYPOTHESIS

Scenario: Unread symptom fields route nothing
  Given a symptom DNA carrying only tier_1 and free_text_notes
  When the symptom is routed
  Then no suppression flags are set
    And the only reason is UNKNOWN_ENGINE_STATE
```

---

## Feature: Brettschneider chemistry overrules ECU perception
*Tests: `unit/test_perception_contradiction.py`*

```gherkin
Scenario: A biased-lean sensor is surfaced against near-normal chemistry
  Given lambda_chem near 1.00
    And normalized_obd_lambda reading leaner than the era tolerance allows
  When perception contradiction is detected
  Then o2_sensor_bias_verdict is O2_SENSOR_BIASED_LOW
    And lambda_perception_delta carries the signed difference

Scenario: Agreement within tolerance reports no bias
  Given lambda_chem and normalized_obd_lambda within the era tolerance
  When perception contradiction is detected
  Then o2_sensor_bias_verdict is None

Scenario: A no-OBD session falls back to the measured analyser lambda
  Given no normalized_obd_lambda is present
    And the gas payload carries lambda_measured
  When the perception lambda is selected
  Then the measured analyser lambda is used

Scenario: The detector goes inert with no perception lambda at all
  Given neither normalized_obd_lambda nor lambda_measured is present
  When perception contradiction is detected
  Then no bias verdict is produced
```

---

## Feature: Deterministic registry triage with a confidence floor
*Tests: `unit/test_fault_atlas_router.py`, `unit/test_t_aud_718_bdd_orphans.py`, `e2e/test_real_routing.py`*

```gherkin
Scenario: The same request always produces the same verdict
  Given a fixed inbound request
  When the triage loop runs twice
  Then both runs select the same fault_id with the same confidence_score
```

---

## Feature: Catalyst-damage-imminent safety override
*Tests: `unit/test_fault_atlas_router.py`, `e2e/test_error_codes.py`*

```gherkin
Scenario: A flashing MIL forces a critical stop, with or without a misfire code (T-AUD-1148)
  Given dtc_lab_output.mil_flashing is true
    And the car has a catalyst
  When the catalyst-damage override is applied
  Then severity_level is forced to CRITICAL_IMMEDIATE_STOP

Scenario: A solid MIL with the same misfire code does not force a stop
  Given dtc_lab_output.mil_flashing is false
    And confirmed_dtcs contains a P030x misfire code
  When the catalyst-damage override is applied
  Then severity_level is left to the analytics ranking
```

---

## Feature: KG enrichment and registry consistency — RETIRED (deleted in T-AUD-172 and T-AUD-173)
*Tests: none; `unit/test_fault_atlas_kg.py`, `unit/test_kg_schema.py` and `e2e/test_kg_registry_consistency.py` were deleted with the v1 KG. The v2 shim fills `fault_enrichment`.*

```gherkin
Scenario: The winning fault is enriched from its KG node
  Given a winning fault_id present in the KG
  When the verdict is enriched
  Then fault_enrichment carries the component_group, impacted_subsystems,
       mechanical_failure_mode, and 1..8 ui_remediation_steps for that fault
```

---

## Feature: Differential siblings panel
*Tests: `unit/test_fault_atlas_router.py`*

*(Retired in T-AUD-718: v1 KG editor-curated siblings and `_merge_differential_siblings` were deleted in T-AUD-163, T-AUD-170, T-AUD-172 and T-AUD-173; v2 emits runtime-only siblings via `_build_v2_differential_siblings`.)*

---

## Feature: Two-operating-point delta diagnosis
*Tests: `unit/test_delta_engine.py`, `unit/test_t_aud_756_bdd_orphans.py`, `e2e/test_delta_router_wiring.py`*

```gherkin
Scenario: A second operating point promotes the delta-matched family
  Given a request carrying a valid second_operating_point frame
  When the delta engine runs with delta evidence enabled
  Then a DeltaSignature is produced
    And Phase 5 ranks the delta-matched fault family above static signatures

Scenario: Without a second frame the path is single-point
  Given a request with no second_operating_point
  When the pipeline runs
  Then execution_meta.degradation_mode is not SINGLE_POINT (it is FULL_FUSION, GAS_DOMINANT or FATAL_INCOMPLETE; SINGLE_POINT is set only on the delta engine's own result, analytics/delta_engine.py)
    And the verdict matches the single-point path

Scenario: A MAP-only architecture abstains from a trim delta
  Given a second frame on a MAP_ONLY_SPEED_DENSITY vehicle
  When the architecture gate runs
  Then the trim-delta profile is not applied

Scenario: A delta frame measured at the wrong RPM bucket abstains
  Given a second frame whose rpm_state_bucket does not match the band under test
  When that band check runs
  Then it abstains rather than differencing across regimes
```

---

## Feature: Evidence gates suppress unreliable findings
*Tests: `unit/test_fuel_system_gate.py`, `unit/test_t_aud_756_bdd_orphans.py`*

*(Retired in T-AUD-756: VE evidence gate scenario removed — `ve_validity` reader and `unit/test_ve_evidence_gate.py` were deleted in T-AUD-186.)*

```gherkin
Scenario: Trim evidence is suppressed outside closed loop
  Given an OBD payload whose fuel_system_status is OL_FAULT
  When the fuel-system gate runs
  Then trim-based findings are suppressed

Scenario: Trim analytics blocked upstream are not used
  Given an OBD payload whose trim_analytics_gate is not VALID
  When the triage loop runs
  Then trim-derived findings do not contribute to the verdict
```

---

## Feature: ECU hardware digital-lie detection — RETIRED (checker and test deleted in T-AUD-188)
*Tests: none.*

*(Retired in T-AUD-756: both ECU hardware digital-lie scenarios removed — checker and `unit/test_ecu_hardware_checker.py` were deleted in T-AUD-188.)*

---

## Feature: Degradation classification and graceful fallback
*Tests: `unit/test_t_aud_756_bdd_orphans.py`, `e2e/test_pipeline_round_trip.py`, `regression/test_comlab_regression.py`*

```gherkin
Scenario: All four labs reporting cleanly is full fusion
  Given a request with clean gas, OBD, and DTC payloads at HIGH vin_confidence
  When the pipeline runs
  Then execution_meta.degradation_mode is FULL_FUSION
    And processing_confidence_rating is HIGH_ASSURANCE

Scenario: A legacy car without a scanner degrades to gas-dominant
  Given a legacy request with no OBD live data
  When the pipeline runs
  Then degradation_mode is GAS_DOMINANT
    And a verdict is still produced from chemistry

Scenario: The result always carries the routing directive and echo audit
  Given any successfully processed request
  When the final output is assembled
  Then execution_meta.lab_routing_directive is present with its reasons
    And user_input_echo_audit is present (a sentinel when none was supplied)
```

---

## Feature: Producer-lab input gates on wizard screens
*Tests: none (gap, T-AUD-1028)*

```gherkin
Scenario: PRD-019 DNA-relative RPM ceiling rejects values above redline
  Given a vehicle DNA with a known `rated_rpm`
    And an OBDLab submission on Screen 3 where `engine_rpm` exceeds `rated_rpm`
  When Screen 3 input validation runs
  Then an inline error is shown stating the entered RPM exceeds the engine's redline

Scenario: PRD-021 Thermal gate warns on a cold engine and enforces both thresholds
  Given an OBDLab submission on Screen 3 with `coolant_temp_c` below `70 °C` when trim analytics are needed
  When Screen 3 thermal gating runs
  Then an inline cold-engine warning is shown offering "skip trim analytics" or "go back"
    And `70 °C` gates trim analytics (`ENGINE_COLD`) while `75 °C` gates the `COLD_OPEN_LOOP_INVALID` engine-state bucket
    And both thresholds must be satisfied before closed-loop diagnostics run

Scenario: PRD-022 Gas sample validity rejects totals outside 14–18%
  Given a GASLab submission on Screen 2 where `gas_co` + `gas_co2` + `gas_o2` falls outside 14–`18%`
  When Screen 2 input validation runs
  Then an inline error is shown reporting that the gas sample fails the validity check due to a likely air leak at the probe

Scenario: PRD-023 Single-bank enforcement hides or strips Bank 2 trims
  Given a vehicle DNA with `number_of_banks` equal to 1
    And Bank 2 trim values are submitted to OBDLab
  When Bank 2 enforcement runs
  Then Bank 2 fields are hidden by DNA gating and any submitted Bank 2 trim values are stripped with a warning
```

---

## Feature: Verdict header fields and severity banners
*Tests: `unit/test_fault_atlas_router_v2.py`, `unit/test_abstain_emit.py`, `unit/test_t_aud_756_bdd_orphans.py`, `apps/ui/tests/test_t_aud_10d_result_panels.py`, `apps/ui/tests/test_t_aud_701_confidence_label.py`, `apps/wired/tests/test_t_coma_5_no_fault_winner.py`*

```gherkin
Scenario: PRD-031 Verdict header carries a concise plain-language display headline
  Given a completed diagnostic verdict
  When the verdict header is rendered
  Then it displays a plain-language `display_headline` of one sentence at most 140 characters

Scenario: PRD-032 Verdict header shows fault_code for service-record cross-reference
  Given a completed diagnostic verdict
  When the verdict header is rendered
  Then it displays `fault_code` in small monospace text for service-record cross-reference

Scenario: PRD-033 Verdict header shows snake_case fault_name for registry cross-reference
  Given a completed diagnostic verdict
  When the verdict header is rendered
  Then it displays `fault_name` in snake_case for cross-reference to the KG and registry

Scenario: PRD-038 Degraded performance severity renders an amber banner
  Given a verdict whose severity level is `WARNING_DEGRADED_PERFORMANCE`
  When the verdict header is rendered
  Then the severity banner is amber with "safe to drive, schedule repair" copy

Scenario: PRD-039 Optimal health severity renders a green banner
  Given a verdict whose severity level is `OPTIMAL_HEALTH`
  When the verdict header is rendered
  Then the severity banner is green with "no fault detected" copy
```

---

## Feature: Performance analytics gauges
*Tests: `unit/test_power_loss_analytics.py`, `unit/test_fault_atlas_router_v2.py`, `unit/test_t_aud_671_d10_override_no_cat.py`*

```gherkin
Scenario: PRD-046 Kinetic power loss is displayed as a 0–100 % gauge
  Given a completed diagnostic result with performance analytics
  When the performance analytics panel is rendered
  Then `kinetic_power_loss_pct` is displayed as a circular gauge or bar from 0 to `100 %`

Scenario: PRD-047 Catalyst efficiency gauge is shown only when a downstream O2 sensor is present
  Given a completed diagnostic result with performance analytics
  When the performance analytics panel is rendered
  Then `catalyst_efficiency_index_pct` is shown as a second gauge only when `downstream_o2_present` is true
    And it is suppressed otherwise
```

---

## Feature: User-input echo audit panel
*Tests: `apps/ui/tests/test_t_aud_10e_input_echo.py`, `apps/wired/tests/test_t_aud_10e_echo_audit.py`*

```gherkin
Scenario: PRD-050 Expanded echo audit lists every submitted input grouped by screen origin
  Given a completed session with a user-input echo audit
  When the echo audit panel is expanded
  Then it displays a two-column table of `field_label` and value grouped by screen origin
    And the table includes VIN, symptom selection, every gas reading, every OBD PID, and every DTC
```

---

## Feature: Execution meta footer
*Tests: `e2e/test_pipeline_round_trip.py`, `apps/ui/tests/test_t_aud_701_confidence_label.py`*

```gherkin
Scenario: PRD-061 Execution meta footer displays session_id with a copy action
  Given a completed diagnostic session
  When the execution meta footer is rendered
  Then it displays `session_id` with a copy button next to it for support tickets
```

---

## Feature: Unshipped output metadata fields
*Tests: none (gap, T-AUD-1028)*

```gherkin
Scenario: PRD-062 Output omits schema_version because it is not shipped
  Given a completed diagnostic session output
  When the execution meta output payload is inspected
  Then `schema_version` is absent because the field is not shipped (F-D2-6, T-COMA-30)
```

---

## Feature: Latency commitment and slow-response feedback
*Tests: none (gap, T-AUD-1028)*

```gherkin
Scenario: PRD-081 Warm-server wizard submission completes under 300 ms
  Given a warm server receiving a wizard "Submit" request
  When the diagnostic request is processed
  Then a result is returned in under `300 ms` (250 ms COMLab budget plus 50 ms transport allowance)

Scenario: PRD-082 Slow response after 1.5 s replaces the spinner with support copy
  Given a wizard submission showing an immediate spinner
  When no response has arrived by `1.5 s`
  Then the spinner is replaced with "Engine taking longer than expected — please wait"
    And a session-id-with-copy-button is shown for filing a support note
```

---

## Feature: Session audit trail and observability surfaces
*Tests: none (gap, T-AUD-1028)*

```gherkin
Scenario: PRD-087 Session audit record records session_id for the operations dashboard
  Given a completed COMLab session
  When the session audit record is emitted
  Then the audit record includes `session_id` and omits raw user inputs

Scenario: PRD-094 Observability dashboard tracks daily session counts by fault_family
  Given emitted session audit records for the operations dashboard
  When the daily observability view is aggregated
  Then it reports session count by `fault_family` per day
```

---

## Feature: Production success metrics
*Tests: none (gap, T-AUD-1028)*

```gherkin
Scenario: PRD-099 Production fatal abort rate stays below 5 %
  Given submitted diagnostic sessions in production
  When the fatal abort rate metric is evaluated
  Then the fatal abort rate is under `5 %` of submitted sessions

Scenario: PRD-102 End-to-end 95th-percentile latency stays below 500 ms
  Given wizard-submit to Screen-6-render timings in production
  When the 95th-percentile end-to-end latency metric is evaluated
  Then it is under `500 ms`

Scenario: PRD-103 Verdict agreement with mechanic truth is at least 80 %
  Given a curated regression set of 50+ real-world cases with confirmed post-repair-success outcomes
  When verdict-vs-mechanic-truth agreement is evaluated
  Then agreement is at least `80 %`
```

---

## References

- `COMLab_HLD.md` §4 (pipeline stages), `COMLab_LLD.md` §6–§7 (module contracts).
- `docs/adr/` — the decisions these behaviours implement (esp. ADR-0007, ADR-0009,
  ADR-0010, ADR-0011).
- `tests/` — the suites named under each feature are the executable counterpart.
