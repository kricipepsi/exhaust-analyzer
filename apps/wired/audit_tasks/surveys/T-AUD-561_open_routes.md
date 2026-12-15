# T-AUD-561 — survey: the 9 OPEN routes after the full Brettschneider equation

Measurement only. No code, ontology, data or test file changed. Cowork registers fix rows from § Proposals.

## Method

- Base: `audit-T-AUD-fixes-20261211` at `a64858f6`, `HC_FACTOR` 0.0006 (`labs/gaslab/gaslab/contracts.py:25`).
- Corpus run (Verification step 1): `apps/wired/v7/runs/20261212_000202`. Its counts block:

  ```text
  PER-DIMENSION FAILURE COUNTS (Accuracy cases only):
    fault_family             : 86 failures
    fault_code               : 149 failures
    state                    : 7 failures
    confidence               : 111 failures
    perception_gap           : 67 failures
    demotion_note_contains   : 5 failures
  ```

- Parallel rows committed on this branch during the survey (T-AUD-548, T-AUD-564, T-AUD-541 at 23:05Z with a
  `labs/gaslab/gaslab/resolution.py` change, T-AUD-534 at 23:15Z with an ontology change). A second run at the end
  (`20261212_001607`, HEAD `efb6f79f`) prints the same counts block and agrees with `20261212_000202` on every
  accuracy case (dimensions, fault code and confidence: 0 differences). The probes and the `V*` runs ran before the
  T-AUD-534 ontology edit (23:13Z).
- Per-case probe: `C:/4DApp/recheck/T-AUD-561/probe.py` runs `wired.diagnose()` on the corpus row, captures the
  payload that `registry/integration_shim.py::RegistryV2Router.route_case_with_diagnostics` receives, and evaluates
  every evidence row of the named rules on that payload. All rule rows and scores below come from it.
- Proposal check: `C:/4DApp/recheck/T-AUD-561/variants.py <variant> v7/runs/20261212_000202/results.json`
  monkeypatches one candidate fix in memory and re-scores all 293 accuracy cases with `v7/run_suite.py::score_case`.
  It lists every `fault_family` flip. With no patch (`V0`) it prints 0 flips, so it reproduces the suite.
- Reading order: (HC ppm, CO %, CO2 %, O2 %, NOx ppm). "Δλ" is the shim PID `lambda_perception_delta` = perception λ −
  λ_chem. Perception λ is the OBD λ when an OBD block exists, else `gas_lambda_measured`
  (`labs/comlab/comlab/core/lab_pipeline_aggregator.py` T-FX-7 block, `select_perception_lambda`).

### Two facts that hold for all 9 rows

- **`fault_code` cannot PASS.** The oracle holds COMLab taxonomy codes (`ERR-SF-005`); the verdict holds registry
  rule ids (`MF-001`). `apps/wired/v7/run_suite.py::score_case` compares them literally:
  `outcomes["fault_code"] = "PASS" if actual_code.lower() == expected_code.lower() else "FAIL"` (line 158). The
  namespaces also disagree in meaning: taxonomy `ERR-SF-005` is `coolant_temp_sensor_stuck_cold`
  (`labs/comlab/wiki/05_fault_taxonomy.md:110`); registry `SF-005` is MAP calibration drift
  (`labs/comlab/registry/rules/sensor_fault.json`). The classes below are decided on `fault_family`.
- **`CF-001` and `MF-001` fire on generic gas thresholds alone.** With no chemistry match and no DTC, `CF-001` scores
  0.851 + 0.05 (`co2 le 14.0`) = 0.901, and `MF-001` scores 0.851 + 0.05 (`hc ge 200`) [+ 0.05 `o2 ge 1.5`]. The
  rule says it fires when "every GATING row is satisfied and at least one row of any tier is satisfied"
  (`integration_shim.py::_score_rule_raw`). The `_strict_support` guard that blocks this applies only on
  `NORMAL_OPERATION` chemistry: `if obs.chemistry_state is not ChemistryState.NORMAL_OPERATION: return True`
  (`integration_shim.py:1080`). They hold the top score in 6 of the 9 rows.

## Summary

| id | expected family | verdict now | class | Table B said | fix row |
|---|---|---|---|---|---|
| CASE-045 | sensor_fault | MF-001 misfire | RANK | MISSING_PATH (SF-005 Mode 06 path) | P1 |
| CASE-048 | sensor_fault | MF-001 misfire | RANK | MISSING_PATH (knife-edge Δλ) | P1 |
| CSV-117 | mechanical_wear | CF-001 catalyst_failure | CASE | rank IC > POA, MW-004 route | P4 |
| EXP-N005 | ecu_fault | SF-001 sensor_fault | CASE | EF-008 vs SF-001 discrimination | P5 |
| EXP-N014 | misfire | SF-002 sensor_fault | CASE | missing MF-007 route | P3 |
| EXP-N023 | cam_timing | CF-001 catalyst_failure | CASE | missing CT-005 route | P6 |
| MECH-005 | misfire | CF-001 catalyst_failure | CASE | missing MF-007 route | P3 |
| case_008 | lean_condition | SF-001 sensor_fault | MISSING_PATH | source of `gas_lambda_measured` 1.03 | P2 |
| case_044 | mechanical_wear | SF-002 sensor_fault | CASE | missing MW-007 route | P4 |

## CASE-045

- **Reading:** (1200, 4.5, 12.5, 3.5, 20), no OBD λ block, `gas_lambda_measured` empty,
  `mode06_o2_response_margin_pct` 8.6. λ_chem 0.98186; perception λ 1.0; Δλ +0.0181. Gas `chemical_state`
  `SAMPLE_INVALID` (CO+CO2+O2 = 20.5 > 18.0, `labs/gaslab/gaslab/validity_gates.py::triangle_gate` line 29), so the
  shim sees no chemistry.
- **Expected:** `sensor_fault` / `ERR-SF-005`, state `warning`, confidence 0.85–0.99, perception gap false.
- **Verdict now:** `MF-001` misfire 0.951, abstain `margin`. Failing: `fault_family`, `fault_code`.
- **Deciding rule:** `integration_shim.py::_score_rule`, C6 block (lines 1027–1031): `mode06_margin <= 10.0` gives
  `O2_LAZY_OR_BIASED` (`_sensor_dynamics_state`, line 773), and `if rule.rule_id in ["SF-005", "SF-008", "SF-001",
  "SF-002"]: return _override_boost(rule, obs)` lifts SF-001/SF-002 to 0.85 + 0.10 = 0.95. `MF-001` holds 0.851 +
  0.05 (`hc ge 200`) + 0.05 (`o2 ge 1.5`) = 0.951, with its DEFINITIVE `IGNITION_MISFIRE` row and its P0300–P0312 row
  both unsatisfied. Rank key `_tiebreak_key` `(-score, -base_weight, rule_id)` (line 1221): 0.951 > 0.95.
- **Source of the label:** `oracle_source_ref` `05_fault_taxonomy.md#CONCEPT_TAXONOMY_TABLE`; row
  `library_conclusion` `WARN_H2_CrossSensitivity_False_CO_Reading`. The taxonomy node `ERR-SF-005` is a coolant
  sensor (line 110), which the row does not support; the family `sensor_fault` is supported by the row's own C6
  value (Mode 06 O2 response margin 8.6 ≤ 10).
- **Class: RANK.** Both candidates hold. The sensor-fault evidence path exists (Table B is corrected: the Mode 06
  path is C6, and it fires); the sensor rules lose by 0.001 to a misfire rule that rests only on two SUGGESTIVE gas
  thresholds. Rank key: the C6 override score (0.95) against `MF-001`'s raw score (0.951).

## CASE-048

- **Reading:** (200, 0.5, 14.0, 1.5, 40), no OBD λ, `mode06_o2_response_margin_pct` 3.2. λ_chem 1.04897;
  perception λ 1.0; Δλ −0.0490. Gas `chemical_state` `VVT_FAILURE`, `sample_validity` VALID.
- **Expected:** `sensor_fault` / `ERR-SF-005`, state `warning`, confidence 0.85–0.99, perception gap false.
- **Verdict now:** `MF-001` misfire 0.951, abstain `margin`. Failing: `fault_family`, `fault_code`.
- **Deciding rule:** as CASE-045. C6 `O2_LAZY_OR_BIASED` (margin 3.2 ≤ 10.0) lifts SF-001/SF-002 to 0.95.
  `MF-001` = 0.851 + `hc ge 200` (200) + `o2 ge 1.5` (1.5) = 0.951: both rows hold at their bound exactly.
- **Source of the label:** `05_fault_taxonomy.md#CONCEPT_TAXONOMY_TABLE`; `library_conclusion`
  `WARN_Analyzer_Thermal_Drift_Not_Warmed_Up`. Same code mismatch as CASE-045; the family rests on the C6 value 3.2.
- **Class: RANK.** The Δλ knife-edge in Table B no longer decides it: no SF rule uses Δλ here (−0.049 misses
  both ±0.05 rows), and the C6 path fires on its own. Rank key as CASE-045.

## CSV-117

- **Reading:** (950, 0.6, 12.5, 1.4, 70), `gas_engine_state` `STABILIZED_IDLE`, OBD λ 1.0, trims +2/+1, no
  `obd_engine_rpm`, no freeze frame. λ_chem 1.01117; Δλ −0.0112. Gas `chemical_state` `INCOMPLETE_COMBUSTION`.
- **Expected:** `mechanical_wear` / `ERR-MW-004`, confidence 0.70–0.90, perception gap false.
- **Verdict now:** `CF-001` catalyst_failure 0.901 (tie with `MF-001` 0.901, `CF` < `MF` on rule id), abstain
  `margin`. Failing: `fault_family`, `fault_code`, `confidence`.
- **Deciding rule:** the mechanical_wear rules do not fire. `MW-004` (`mechanical_wear.json:131`)
  gates on `WORN_ENGINE` chemistry (unsatisfied). `MW-005` (line 160) gates on `rpm gt 400`, and `rpm` resolves only
  from the freeze frame: `"rpm": (("ff", "engine_rpm"),)` (`integration_shim.py:355`); the row has no rpm at all.
  With rpm injected (`whatif.py CSV-117 … '{"rpm": 850}'`), `MW-005` scores 0.85 and still loses to `CF-001` /
  `MF-001` 0.901. `MW-007` gates on `IGNITION_MISFIRE` (unsatisfied).
- **Source of the label:** `06_fault_atlas_families.md#CONCEPT_FAMILIES` (family text only; it has no `ERR-MW-004`
  node). `viability_note`: "Snap-throttle required: HC spikes to ~950 on snap; idle=normal; oil burn-off".
- **Class: CASE.** Field `gas_hc` (950) with `gas_engine_state` `STABILIZED_IDLE`: by the row's own note the 950 ppm
  is a snap-throttle value and idle is normal, so the idle gas slot holds a non-idle reading. The idle valve-seal
  signature in `planning/OilburnCases.md` (low-idle matrix, line 582: HC 300–500, O2 < 0.5, CO 0.8–1.2) is not in the
  row (O2 1.4, CO 0.6). The row has no slot for a snap reading, and `ERR-MW-004` is not a node of the cited source.

## EXP-N005

- **Reading:** (60, 0.1, 13.5, 1.6, 280), OBD λ 1.0, trims 0/0, `koeo_map_baro_delta_kpa` 1.0,
  `module_voltage_loaded_v` 13.27, `dlc_signal_ground_drop_v` 0.048, `bidirectional_fuel_response_ok_bool` True.
  λ_chem 1.07754; Δλ −0.0775. Gas `chemical_state` `O2_SENSOR_BIASED_HIGH`.
- **Expected:** `ecu_fault` / `ERR-EF-008`, confidence 0.65–0.85, perception gap true.
- **Verdict now:** `SF-001` sensor_fault 1.0 (DEFINITIVE chemistry + DEFINITIVE Δλ < −0.05). Failing:
  `fault_family`, `fault_code`, `confidence`, `perception_gap`.
- **Deciding rule:** `integration_shim.py::_control_plausibility_state` (C3), line 740:
  `lean_bias_reference_fault = dlc_signal_ground_drop is not None and dlc_signal_ground_drop > 0.20`. A C3
  `CONTROL_REFERENCE_FAULT` boosts EF-001/002/003 and prunes SF-001/SF-002 (`_score_rule`, C3 block). The row's
  0.048 V sits below 0.20, and the other three C3 inputs read healthy, so C3 is quiet and `SF-001` holds.
- **Source of the label:** `05_fault_taxonomy.md#CONCEPT_TAXONOMY_TABLE`, which has only `ERR-EF-001..002`
  (lines 16-17): `ERR-EF-008` is not a node. `library_conclusion` `ECU_Ground_Ripple_O2_Blindness`; note "Frayed ground".
- **Class: CASE.** Field `dlc_signal_ground_drop_v` 0.048 contradicts the row's own "frayed ground"; the C3 ground
  path exists and needs > 0.20. Also: with the field set to 0.25 (`whatif.py`), `EF-003` reaches 0.95 but `CF-001`
  (0.851 + `nox ge 250` + `co2 le 14`, no chemistry, no DTC) wins at 0.951, so a data fix alone does not route it.

## EXP-N014

- **Reading:** (800, 1.2, 12.5, 1.0, 50), `gas_lambda_measured` 0.94, OBD λ 1.05 (O2 PID 1.02), trims +8/+5, no
  DTC, `triage_occurs_during` `cold_only`. λ_chem 0.97832; Δλ +0.0717. Gas `chemical_state` `INCOMPLETE_COMBUSTION`.
- **Expected:** `misfire` / `ERR-MF-007`, confidence 0.67–0.87, perception gap true.
- **Verdict now:** `SF-002` sensor_fault 0.95 (DEFINITIVE `lambda_perception_delta gt 0.05`). Failing:
  `fault_family`, `fault_code`, `confidence`, `perception_gap`.
- **Deciding rule:** the misfire candidates fail. `MF-002` (`misfire.json:74`) needs `LEAN_MISFIRE` (DEFINITIVE),
  `longft1/shrtft1 ge 10`, P0171/P0174 or P0300–P0312: none holds, so it does not fire. `MF-001` scores 0.901 on
  `hc ge 200` alone. `SF-002` wins on Δλ +0.072 > 0.05 (`integration_shim.py::_score_rule_raw`).
- **Source of the label:** `05_fault_taxonomy.md:105`: `ERR-MF-007 | gdi_intake_valve_carbon_buildup | misfire |
  ADAPTIVE/MODERN | LEAN_MISFIRE | slightly + | P0300, P0171`. Row `source_category` `lean_condition`,
  `library_conclusion` `GDI_Intake_Carbon_Sequestration`.
- **Class: CASE.** The taxonomy node needs `LEAN_MISFIRE` chemistry and P0300/P0171. The row carries neither DTC,
  and its gases sit rich of stoichiometry (λ_chem 0.978, CO 1.2), which is not a lean misfire. The row's own
  `source_category` is `lean_condition`, not `misfire`. Note: the registry already carries GDI intake carbon as
  `MW-010` (`mechanical_wear.json:452`, gated on `GDI_INTAKE_VALVE_CARBON`) in family `mechanical_wear`, so the
  taxonomy (misfire) and the registry (mechanical_wear) disagree on the family of this fault.

## EXP-N023

- **Reading:** (420, 0.4, 13.0, 0.4, 75), `gas_lambda_measured` 1.01, OBD λ 1.0, trims +2/+1, no DTC, no
  high-idle reading. λ_chem 0.98952; Δλ +0.0105. Gas `chemical_state` `SAMPLE_INVALID` (CO+CO2+O2 = 13.8 < 14.0,
  `validity_gates.py::triangle_gate` line 27).
- **Expected:** `cam_timing` / `ERR-CT-005`, confidence 0.63–0.83, perception gap false.
- **Verdict now:** `CF-001` catalyst_failure 0.901 (tie with `MF-001` 0.901), abstain `margin`. Failing:
  `fault_family`, `fault_code`, `confidence`.
- **Deciding rule:** `CT-005` (`cam_timing.json:118`) gates on a VVT DTC: `dtc_codes P0010–P0025, strategy
  any_match, tier GATING`; `CT-007` gates on P0011/P0012; `CT-008` gates on `INCOMPLETE_COMBUSTION`. The row has no
  DTC and invalid chemistry, so every cam_timing rule is pruned (`missing_evidence dtc:any_match`, `chemistry`).
- **Source of the label:** `06_fault_atlas_families.md#CONCEPT_FAMILIES` (family text, no `ERR-CT-005` node).
  `library_conclusion` `VVT_Solenoid_Resistance_Drift`; note "phaser sluggish; HC up at 2500".
- **Class: CASE.** The evidence the note names (HC rise at 2500 rpm) needs a high-idle reading the row does not
  carry (`gas_hc_high` empty), the VVT DTC that `CT-005` gates on is absent, and the sample itself fails the gas
  triangle gate. Nothing in the row supports `cam_timing`.

## MECH-005

- **Reading:** (850, 0.4, 13.5, 1.0, 65), `gas_lambda_measured` 0.98, OBD λ 1.0, trims −3/−2, no DTC,
  `cold_only`. λ_chem 1.00139; Δλ −0.0014. Gas `chemical_state` `POA_SIGNATURE` (Table B said
  `INCOMPLETE_COMBUSTION`; the probe reads `POA_SIGNATURE` at this base).
- **Expected:** `misfire` / `ERR-MF-007`, confidence 0.67–0.87, perception gap false.
- **Verdict now:** `CF-001` catalyst_failure 0.901 (tie with `MF-001` 0.901), abstain `margin`. Failing:
  `fault_family`, `fault_code`, `confidence`.
- **Deciding rule:** as EXP-N014: `MF-002` does not fire (no `LEAN_MISFIRE`, trims negative, no DTC); `MF-001`
  holds 0.901 on `hc ge 200` only and loses the rule-id tie to `CF-001` (`_tiebreak_key`, line 1221).
- **Source of the label:** `05_fault_taxonomy.md:105` (`ERR-MF-007`, `LEAN_MISFIRE`, trims "slightly +",
  P0300/P0171). Row `source_category` `lean_condition`, `library_conclusion` `GDI_Carbon_Intake_Buildup`.
- **Class: CASE.** The row's trims (−3/−2) are the opposite sign of the node's "slightly +", its λ_chem 1.001 is
  stoichiometric, and it has neither P0300 nor P0171. Its own `source_category` is `lean_condition`.

## case_008

- **Reading:** (60, 0.1, 14.2, 1.8, 250), `gas_lambda_measured` 1.03, OBD λ 1.0, 2 banks, B1 trims +2/+1, B2 trims
  +28/+26, DTC P0174 (MIL on). λ_chem 1.08346; Δλ −0.0835. Gas `chemical_state` `O2_SENSOR_BIASED_HIGH`,
  `sample_validity` `EXTERNAL_O2_SUSPECT`.
- **Expected:** `lean_condition` / `ERR-LC-001`, confidence 0.30–0.65, demotion note contains "bank 2 lean".
- **Verdict now:** `SF-001` sensor_fault 1.0, abstain `margin`; sibling `LC-001` 1.0. Failing: `fault_family`,
  `fault_code`, `confidence`, `demotion_note_contains`.
- **Deciding rule:** in the shim, `SF-001` = 0.85 + DEFINITIVE chemistry + DEFINITIVE Δλ = 1.0; `LC-001` = 0.85 +
  P0174 (0.05) = 0.9, because its trim rows read bank 1 only (`longft1/shrtft1 ge 10`: +1/+2). The routing-tag lift
  (`LEAN_HISTORY` → lean_condition, +0.10, `labs/comlab/comlab/config/tag_discriminator.yaml:29`) raises `LC-001` to
  1.0, and `labs/comlab/comlab/core/fault_atlas_router.py::_rechoice_rule_id` keeps the verdict on a tie:
  `if named is None or top_score <= float(named.get("score", 0.0)): return None` (line 143).
- **Source of the label:** `05_fault_taxonomy.md:92`: `ERR-LC-001 | vacuum_leak_post_maf | lean_condition | … |
  LEAN_MIXTURE | positive | P0171, P0174`. `viability_note` "Dual-bank lean on Bank 2 only (V-engine intake leak)".
- **Class: MISSING_PATH.** The bank-2 trim evidence the label needs has no path to the registry. OBDLab emits it
  (`labs/obdlab/obdlab/core/sensor_signal_translator.py:241-242`, `shrtft2`/`longft2` when `number_of_banks == 2`),
  but `apps/wired/wired/composition.py::_run_obdlab` mirrors only `shrtft1`/`longft1` (line 588), COMLab's
  `OBDLiveDataPayload` (`labs/comlab/comlab/schemas/ingestion.py:327`) has no bank-2 field, and `_PID_DISPATCH` has
  no `longft2`/`shrtft2`. Table B's premise is corrected: Δλ uses the OBD λ 1.0, not `gas_lambda_measured` 1.03, so
  the SF evidence is −0.083, not a 0.003 knife-edge.

## case_044

- **Reading:** (2500, 0.2, 13.5, 1.0, 150), `gas_lambda_measured` 1.0, OBD λ 1.0, rpm 850, trims +3/+2, no DTC,
  no high-idle reading. λ_chem 0.94229; Δλ +0.0577. Gas `chemical_state` `POA_SIGNATURE`.
- **Expected:** `mechanical_wear` / `ERR-MW-007`, confidence 0.30–0.65.
- **Verdict now:** `SF-002` sensor_fault 0.95 (DEFINITIVE `lambda_perception_delta gt 0.05`). Failing:
  `fault_family`, `fault_code`, `confidence`.
- **Deciding rule:** every mechanical_wear rule is pruned. `MW-007` gates on `IGNITION_MISFIRE`. `MW-008`
  (`mechanical_wear.json:340`) gates on `high_idle_hc lt 250` and `MW-009` (line 388) on `high_idle_hc lt 200` and
  `lambda_chem` 0.99–1.01; the row has no high-idle reading and λ_chem 0.942. `MW-005` gates on
  `INCOMPLETE_COMBUSTION` and on freeze-frame rpm (absent; the row's `obd_engine_rpm` 850 is not mirrored into
  `obd_live_data`). `SF-002` holds on Δλ +0.058 > 0.05.
- **Source of the label:** `06_fault_atlas_families.md#CONCEPT_FAMILIES` (no `ERR-MW-007` node). `viability_note`
  "High HC with normal CO and λ≈1.0 (oil consumption / rings)". The oil-burn source `planning/OilburnCases.md:737`:
  "Mechanical failures (worn rings, seals, or general wear) never show idle HC levels in the thousands unless the
  engine is completely failing. Their HC readings typically hover between 100 ppm and 500 ppm."
- **Class: CASE.** Field `gas_hc` 2500 at idle is outside the source's mechanical-wear range (100–500 ppm), and the
  note's "λ≈1.0" is not what these gases give under the full equation (0.942). The discriminating evidence in the
  source (the high-idle response, `OilburnCases.md` low-idle matrix line 576 onward) is absent from the row.
  Table B's T-AUD-549 note stands: `MW-008`'s `lambda_chem lt 0.94` misses this row by 0.0023, but `MW-008` is
  pruned on its `high_idle_hc` gate first, so that bound does not decide the case.

## Proposals

Each row was checked with `variants.py` where it is a code change (flips are `fault_family`, 293 accuracy cases,
against run `20261212_000202`). None is implemented.

| fix | change | files | source line it rests on | fixes (P0) | could move (measured) |
|---|---|---|---|---|---|
| P1 | While C6 is decisive (`O2_LAZY_OR_BIASED` or `MAF_UNDERREAD`), `MF-001` and `CF-001` do not fire unless a DEFINITIVE row or a positive DTC row of their own holds (the same C6 block already prunes `NF-001`/`NF-002`). | `labs/comlab/registry/integration_shim.py::_score_rule` (C6 block, lines 1027–1033) | The C6 block itself (T-V3-P4-C6B) and the rules' own text: `MF-001` "with P0300-P0312 DTC confirmation" (`misfire.json:6`), `CF-001` "with P0420/P0430 DTC confirmation" (`catalyst_failure.json:6`); the misfire signature in `planning/OilburnCases.md:735-736` (HC > 1000, O2 > 2.0, CO2 < 11.5), which `hc ge 200`/`o2 ge 1.5` alone do not meet. | CASE-045, CASE-048 | `V3`: FAIL→PASS 2 (CASE-045, CASE-048), PASS→FAIL 0. |
| P2 | Carry bank-2 trims to the registry and let `LC-001` read them: mirror `shrtft2`/`longft2` in `_run_obdlab`, add the two fields to COMLab `OBDLiveDataPayload`, add `longft2`/`shrtft2` to `_PID_DISPATCH`, add `longft2 ge 10` and `shrtft2 ge 10` SUGGESTIVE rows to `LC-001`. | `apps/wired/wired/composition.py::_run_obdlab`; `labs/comlab/comlab/schemas/ingestion.py::OBDLiveDataPayload`; `labs/comlab/registry/integration_shim.py` (`_PID_DISPATCH`); `labs/comlab/registry/rules/lean_condition.json` (`LC-001`) | `05_fault_taxonomy.md:92` (`ERR-LC-001`: trims positive, P0171/P0174; P0174 is the bank-2 lean code); OBDLab already emits both fields (`sensor_signal_translator.py:241-242`). | case_008 (family only; confidence 1.0 and the "bank 2 lean" demotion note stay FAIL) | `V4`: FAIL→PASS 1 (case_008), PASS→FAIL 0. Rows with bank-2 trims in the corpus: 2 (case_008, case_022). |
| P3 | Data: re-source or relabel the GDI-carbon rows. Expected `misfire`/`ERR-MF-007` needs `LEAN_MISFIRE` chemistry and P0300/P0171 that the rows do not carry. Cowork decides between (a) the family the gases support, (b) `accuracy_excluded`, or (c) a research prompt for a GDI-carbon gas signature. Also record the taxonomy/registry family split (`ERR-MF-007` misfire vs `MW-010` mechanical_wear). | `apps/wired/v7/data/cases_petrol_v7.csv` (Cowork row only; this survey does not edit it) | `05_fault_taxonomy.md:105`; rows' `source_category` `lean_condition`. | EXP-N014, MECH-005 (as a re-labelled or excluded expectation) | Data only: 2 rows. Not run. |
| P4 | Data: the oil-burn / valve-seal rows hold non-idle or out-of-range HC in the idle slot. CSV-117: the note's snap value 950 is in the idle slot ("idle=normal"). case_044: idle HC 2500 is outside the source's mechanical range. Cowork decides between a source re-read for the idle and high-idle values (which would let `MW-008`/`MW-009` gate) and `accuracy_excluded`. | `apps/wired/v7/data/cases_petrol_v7.csv` (Cowork row) | `planning/OilburnCases.md:582` (valve seals at idle: HC 300–500, CO 0.8–1.2, O2 < 0.5) and `:737` (no idle HC in the thousands for mechanical wear). | CSV-117, case_044 | Data only: 2 rows. Not run. Note: with rpm alone, `MW-005` scores 0.85 on CSV-117 and still loses to `CF-001` 0.901. |
| P5 | Data: EXP-N005's `dlc_signal_ground_drop_v` 0.048 contradicts "frayed ground"; the C3 path needs > 0.20. A data fix alone is not enough: `CF-001` (0.951, no chemistry, no DTC) then beats `EF-003` (0.95). The P1 guard, widened from C6 to C3 `CONTROL_REFERENCE_FAULT`, would be the second change; it was not measured. | `apps/wired/v7/data/cases_petrol_v7.csv` (Cowork row); then `integration_shim.py::_score_rule` (C3 block) | `integration_shim.py:740` (`> 0.20`); `05_fault_taxonomy.md:16-17` (`ERR-EF-001..002` only: `ERR-EF-008` is not a node). | EXP-N005 (only with both changes) | Not run. |
| P6 | Data: EXP-N023 carries no VVT DTC, no high-idle reading and an invalid gas sample, so no `cam_timing` rule can hold. Cowork decides between a source re-read (VVT DTC, the "HC up at 2500" reading) and `accuracy_excluded`. | `apps/wired/v7/data/cases_petrol_v7.csv` (Cowork row) | `cam_timing.json:118` (`CT-005` GATING on P0010–P0025); `validity_gates.py:27` (gas triangle < 14.0). | EXP-N023 | Data only: 1 row. Not run. |

### Measured and rejected

- `V1`: prune `MF-001`/`CF-001` whenever no DEFINITIVE row and no positive DTC row holds (no C6 condition).
  FAIL→PASS 13 (`era1_011 era3_018 CASE-045 CASE-048 CSV-045 CSV-125 EXP-N015 EXP-N019 EXP-N027 MECH-004
  YAML-CSV45 YAML-RULE_NOx_1 YAML-TC47`), PASS→FAIL 13 (`CSV-052 CSV-105 CSV-106 CSV-118 ECU-008 EXT-222 EXT-223
  PDF-HI-006 PDF-HI-008 YAML-CSV52 YAML-PDF_4G_04 YAML-PDF_HI_002 YAML-PDF_HI_006`). Net 0; P1 is its scoped form.
- `V2`: `rpm` live-first (`(("obd", "engine_rpm"), ("ff", "engine_rpm"))`). 0 flips: `obd_live_data` carries no
  `engine_rpm` (`composition.py::_run_obdlab` does not mirror it), so the change is inert alone. Not a fix row;
  recorded because `MW-005`'s text says "OBD rpm > 400" while it reads the freeze frame only.

### Out-of-scope observation

- The `fault_code` dimension compares two namespaces (see "Two facts"). It fails on all 9 rows regardless of any
  fix above. A mapping or an oracle rewrite is a separate decision for Cowork.
