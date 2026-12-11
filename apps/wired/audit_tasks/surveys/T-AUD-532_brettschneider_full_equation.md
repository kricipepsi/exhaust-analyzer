# T-AUD-532 — survey: `lambda_chem` as the full Brettschneider equation (R1)

Measurement only. No code, ontology, test or wiki file changed. T-AUD-549 implements from this survey after Cowork
approves it.

## Method

- Base: `audit-T-AUD-fixes-20261211` at `a4faa473`. Base suite: `286 passed, 3 skipped, 4 deselected` (P3).
- R1 applied with `patch_full.py` (Hcv 1.7261, Ocv 0.0175, K1 = `HC_FACTOR` 0.0006). Patched suite:
  `19 failed, 267 passed, 3 skipped, 4 deselected` (P2). Reverted with `--revert`.
- Corpus runs: base `20261211_215809`, patched `20261211_215923` (`apps/wired/v7/runs/`).
- "λ old" is the base `lambda_chem`. "λ new" is R1. Every λ in this file comes from an independent implementation of
  both equations. It agrees with the patched module to 1e-12 on three corpus readings (era1_015 1.024138333671,
  case_044 0.942289986325, YAML-PDF_4G_04 1.132482106139). NOx correction is included in both, unchanged.
- Resolutions marked **checked** were run through `classify` / `rank_candidates`, with `lambda_chem` replaced in
  memory by R1, and gave the signature the test asserts. Resolutions marked **computed** are λ arithmetic only.
- Reading order everywhere: (HC ppm, CO %, CO2 %, O2 %, NOx ppm).

### How each class was decided

A λ window in the code mostly cites a wiki λ statement (GASWIKI-06A/06B/07), not a value fitted to the old scale.
Where the wiki's own λ is met by the R1 λ of a reading inside the wiki's gas vector, the bound stays and the
**fixture** moves (`FIXTURE`). The fixture was sized with the old λ, and its comments show this ("lambda is around
1.08", "around 1.0129"). A bound becomes `BOX` only where no reading inside the wiki's own gas box can reach the bound
under R1.

The validity gate (CO + CO2 + O2 ≥ 14.0) also applies. Where a fixture loses O2, CO2 rises by the same amount, so the
volumetric sum stays the same. A first pass that moved O2 alone made three fixtures `SAMPLE_INVALID`. The rows below
keep the sum.

## Table A — the 19 failing gaslab tests

| # | id (tests/unit/…) | reading | λ old | λ new | gate or box crossed | class | proposed resolution |
|---|---|---|---|---|---|---|---|
| 1 | `test_brettschneider.py::test_misfire_immunity` | (1500, 0.2, 8, 4, 10) | 1.0126 | 1.2004 | assertion λ ∈ [0.98, 1.05] (GAS_WIKI §4.3 claim) | CHEMISTRY | HC 1500 with O2 4 % is not a misfire exhaust. A dead cylinder gives O2 = 1.4228 × 6e-4 × HC, so HC 1500 implies O2 1.28 % and O2 4 % implies HC 4686 (R3). Use the R3 reading (6395, 0.0, 11.51, 5.46, 10): λ 1.0001. Assert λ ∈ [0.98, 1.02]. **computed** |
| 2 | `test_brettschneider.py::test_5gas_required` | (1500, 0.2, 8, 4, 0) | 1.0126 | 1.2004 | assertion λ ∈ [0.95, 1.05] | CHEMISTRY | Same fixture with NOx 0. Use (6395, 0.0, 11.51, 5.46, 0): λ 1.0000. The assertion can stay. **computed** |
| 3 | `test_rank_candidates.py::test_raw_score_monotone_in_corroboration` | (250, 0.8, 13.0, 0.4, 80) | 0.9570 | 0.9843 | ontology `faults.RICH_MIXTURE.signature.lambda.max` 0.97 (GAS_VOCABULARY §10.7 borderline_rich; not an old-scale fit) → `KeyError` RICH_MIXTURE | FIXTURE | CO 0.8 → 2.0, so the reading is rich on R1: λ 0.9499 (solved for 0.95). Result: RICH_MIXTURE SPECIFIC, 6 channels, raw 1.002 > EGR_STUCK_OPEN SPECIFIC, 4 channels, 0.667. **checked** |
| 4 | `test_rule_engine.py::test_cam_timing_emitted_for_canonical_signature` | (1200, 0.6, 10.0, 4.5, 80) | 1.0885 | 1.1926 | `rule_engine._definitive_match` cam rule `1.08 <= lchem <= 1.18` (GASWIKI-06B MAF idle λ 1.08–1.18) → collision → RICH_MISFIRE | FIXTURE | O2 4.5 → 3.49, solved for λ 1.130 (window centre). Sum 14.09 ≥ 14. CO > 0.3 and O2 > 2.0 still overlap the collision rule. → CAM_TIMING_RETARDED_MAF. **checked** |
| 5 | `test_rule_engine.py::test_cam_timing_priority_above_collision` | (1200, 0.6, 10.0, 4.5, 80) | 1.0885 | 1.1926 | same gate as #4 | FIXTURE | Same as #4: O2 3.49, λ 1.130. **checked** |
| 6 | `test_rule_engine.py::test_poa_routes_to_worn_piston_rings_on_rising_hc_loaded_co` | idle (120, 0.15, 14.0, 0.2, 50); high (350, 0.8, 13.0, 0.6, 50) | idle 0.9881, high 0.9542 | idle 1.0004, high 0.9901 | `resolution.apply_differentiators` rings branch `lchem_high < 0.99` (GASWIKI-06A rings row: 2500 RPM λ 0.985) → VVT_FAILURE | FIXTURE | High O2 0.6 → 0.50, solved for the wiki's λ 0.985. Gives λ 0.9850. Idle R1 1.0004 already matches the wiki's idle λ 1.00. → WORN_PISTON_RINGS. **checked** |
| 7 | `test_rule_engine.py::test_worn_piston_rings_trim_negative_load_cut` | as #6, fuel_trim −15 | as #6 | as #6 | as #6 | FIXTURE | As #6. **checked** (fuel_trim −15 → WORN_PISTON_RINGS) |
| 8 | `test_rule_engine.py::test_worn_routing_unchanged_when_fuel_trim_none` | rings pair as #6 (valve pair unchanged: high R1 0.9993 ∈ [0.96, 1.0]) | as #6 | as #6 | as #6 (fails at the rings assertion, line 515) | FIXTURE | As #6 for the rings pair. The valve pair is not changed. **computed** for the valve pair |
| 9 | `test_rule_engine.py::test_turbo_seal_submode_gated_on_forced` | idle (720, 0.07, 13.5, 1.8, 50); high (130, 0.07, 14.5, 0.4, 50) | 0.9979 / 1.0029 | 1.0575 / 1.0119 | `resolution.apply_differentiators` forced branch `0.995 <= lchem <= 1.005` at both speeds (GASWIKI-06A turbo row: λ 1.000 / 1.002) → VVT_FAILURE | FIXTURE | The O2 1.8 / 0.4 were sized to cancel the old 0.0025 HC weight. Physics: the oil cracks after the cylinder, and closed-loop control holds the upstream sensor at stoichiometric. So the excess O2 equals the O2 demand of the oil HC, and R1 λ = 1. Idle O2 → 0.65 (λ 0.9998), high O2 → 0.15 (λ 0.9999). Forced → POA_SIGNATURE; NA → VVT_FAILURE (≠ POA, as asserted). **checked** |
| 10 | `test_rule_engine.py::test_cam_timing_retarded_maf_persists_at_2500` | idle (1200, 0.3, 9.5, 4.2, 80); high (250, 0.2, 12.7, 1.2, 300) | 1.0823 / 1.0362 | 1.1999 / 1.0475 | cam rule idle `1.08 <= lchem <= 1.18` → POA_SIGNATURE | FIXTURE | Idle (1200, 0.3, 10.38, 3.32, 80), sum 14.0 kept: λ 1.1302. High unchanged (1.0475 ∈ 1.03–1.09). No high → MAF; matching high → MAF; mismatch high → VVT_FAILURE (≠ MAF). **checked** |
| 11 | `test_rule_engine.py::test_dead_catalyst_raw_both_speeds_routes_to_overwhelmed` | (300, 1.2, 11.5, 1.5, 500) both speeds | 1.0129 | 1.0282 | `resolution` catalyst precondition `0.98 <= λ <= 1.02` at both speeds (GAS_WIKI §7.6; GASWIKI-07 step 1) → INCOMPLETE_OXIDATION | FIXTURE | (300, 1.2, 11.8, 1.2, 500) at both speeds: λ 1.0117. Sum 14.2 kept. CO2 ≤ 12.0 (CATALYST_OVERWHELMED box). O2 and CO both > 0.5 % (the GASWIKI-07 dead-cat marker). → CATALYST_OVERWHELMED. **checked**. (O2 0.98 alone with CO2 12.02 left the CO2 ≤ 12 box.) |
| 12 | `test_rule_engine.py::test_cam_maf_persists_lean_retained` | idle (600, 0.3, 10.0, 3.5, 10); high (250, 0.2, 12.7, 1.2, 300) | 1.1568 / 1.0362 | 1.1847 / 1.0475 | `resolution.py:353` `1.08 <= lchem_idle <= 1.18` → CAM_MAF dropped | FIXTURE | The reading is inside the GASWIKI-06B MAF idle box, but at its lean edge. The box's own midpoint has R1 λ 1.1643, inside the window. Idle O2 3.5 → 2.67: λ 1.130. Resolution-level test, no validity gate. **computed** |
| 13 | `test_rule_engine.py::test_cam_advanced_nox_rise_retained` | idle (400, 0.5, 11.0, 2.0, 20); high (200, 0.3, 13.0, 1.2, 500) | 1.0601 / 1.0416 | 1.0806 / 1.0458 | `resolution.py:372` `1.03 <= lchem_idle <= 1.08` → CAM_ADVANCED dropped | FIXTURE | Idle O2 2.0 → 1.57: λ 1.055 (window centre; O2 is still inside the wiki's 1.20–2.50). High 1.0458 ∈ 1.01–1.05. **computed** |
| 14 | `test_rule_engine.py::test_true_high_hc_misfire_survives_with_timing` | idle (1200, 0.3, 10.0, 4.5, 10); high (250, 0.2, 12.7, 1.2, 300) | 1.1015 / 1.0362 | 1.2097 / 1.0475 | `resolution.py:353` 1.08–1.18 → CAM_MAF dropped, IGNITION_MISFIRE alone | FIXTURE | Idle O2 4.5 → 3.25: λ 1.130. O2 stays > 3.0, HC > 1000 and NOx < 50, so the masking rule (GAS_WIKI §8.4) still applies. **computed** |
| 15 | `test_rule_engine.py::test_o2_bias_calibrated_by_sensor_type` | high_wb (50, 0.05, 13.0, 2.0, 50) | 1.1406 | 1.1037 | `rule_engine._calibrate_o2_bias_high_bounds` wideband λ [1.12, 1.18] (GASWIKI-05 §7.15) inside box `faults.O2_SENSOR_BIASED_HIGH` | BOX | Over the whole §7.15 box (HC 0–100, CO 0–0.2, CO2 13–16, O2 0.5–2.0, NOx 0–500), R1 λ is only [1.0125, 1.1098]. So the wideband window cannot be reached under R1. Source of 1.12–1.18: GASWIKI-05 line 112, wideband Δλ 0.12–0.18 against a perceived λ ≈ 1. R1 reaches λ 1.12 / 1.18 at HC 50, CO 0.05, CO2 13 with O2 2.30 / 3.42. New bound: in the wideband-calibrated copy only, `o2.max` 2.0 → 3.5; keep λ [1.12, 1.18]. Fixture high_wb O2 → 2.86 (λ 1.150). The default box is not changed. **computed** |
| 16 | `test_rule_engine.py::test_cam_advanced_atlas_vector_confirmed_at_2500` | idle (450, 0.7, 11.5, 2.3, 25); high `_CAM_ADV_HIGH` (200, 0.3, 13.0, 1.2, 600) | 1.0620 / 1.0419 | 1.0833 / 1.0462 | `rule_engine._definitive_match` `1.03 <= lchem <= 1.08` → INCOMPLETE_OXIDATION | FIXTURE | Idle O2 2.3 → 1.80: λ 1.055. Sum 14.0. Still inside the GASWIKI-06B ADV idle box (O2 1.20–2.50). → CAM_TIMING_ADVANCED. **checked** |
| 17 | `test_rule_engine.py::test_cam_map_fallback_needs_partial_normalisation[high0-True]` | idle `_CAM_MAP_IDLE` (400, 3.5, 11.0, 0.5, 5); high (200, 2.5, 12.0, 0.1, 150) | 0.8549 / 0.8905 | 0.8993 / 0.9201 | `rule_engine._definitive_match` rich fallback `0.75 <= λ <= 0.88` (GASWIKI-06B MAP idle) → INCOMPLETE_OXIDATION | FIXTURE | The old idle CO2 11.0 is outside the wiki's MAP idle CO2 8.0–10.5. New idle (400, 3.5, 10.5, 0.0, 5): λ 0.8709, sum 14.0. CO stays 3.5, so both False cases keep "CO rises". T → CAM_TIMING_RETARDED_MAP; F1, F2 → INCOMPLETE_OXIDATION (not MAP, as asserted). Update the parametrise comments to the R1 λ (idle 0.8709; highs 0.9201 / 0.8855 / 0.9081). **checked** |
| 18 | `test_rule_engine_reachability.py::test_all_chemical_signature_values_reachable` | (a) `maf_probe` (1200, 0.6, 10.0, 4.5, 80); (b) grid point (10150, 9.0, 6.5, 0.15, 25) | (a) 1.0885; (b) 0.2729 | (a) 1.1926; (b) 0.5147 | (a) cam rule 1.08–1.18 → CAM_TIMING_RETARDED_MAF unreachable; (b) the only UNCLASSIFIED witness in the base grids was below every box's λ.min 0.5. Under R1 it enters `GDI_HPFP_INTERNAL_SEAL_LEAK` / `VACUUM_REGULATOR_DIAPHRAGM_RUPTURE` (λ 0.5–0.85) | FIXTURE | (a) as #4: O2 3.49. (b) Add an explicit UNCLASSIFIED witness. (15000, 12.0, 4.0, 0.1, 10) has λ 0.3846, below every box's floor (HC and CO inside the analyser range) → UNCLASSIFIED. **checked** |
| 19 | `test_validators.py::test_chemical_signature_30_values_emit` | grid point (10150, 9.0, 6.5, 0.15, 25) | 0.2729 | 0.5147 | as #18(b): UNCLASSIFIED no longer emitted (EGR_DILUTION_MISFIRE is DTC-gated, as on the base) | FIXTURE | Add the #18(b) witness to the probe set. **checked** (same witness) |

## Table B — the 14 moved v7 cases (Verification step 4)

The gas-state column comes from GASLab's `chemical_state`, probed per case under both λ. Δλ is perception λ − λ_chem.
The registry gates are `sensor_fault` / `ecu_fault` |Δλ| > 0.05 (T-FX-6) and `catalyst_failure` |Δλ| ≥ 0.08.
`perception_contradiction` computes Δλ only when λ_chem ∈ [0.90, 1.10] (`_LAMBDA_TRUTH_FILTER_LOW/HIGH`).

"OPEN (accept)": none of the four R2 classes fits, because the move goes toward the row's expected label. Nothing is
missing, and the proposed resolution is to accept the move. See the RESULT, "Decisions".

| id | reading | λ old | λ new | λ meas | gate or box crossed | verdict old → new (step-4 outcome) | class | proposed resolution |
|---|---|---|---|---|---|---|---|---|
| era1_015 | (850, 0.5, 12.5, 1.5, 45); high (700, 0.4, 13.0, 1.2, 40) | 0.9423 | 1.0241 | 1.04 | gas `INCOMPLETE_OXIDATION` → `INCOMPLETE_COMBUSTION` (box λ 0.97–1.50 entered); Δλ +0.098 → +0.016 | MF-001 → MF-001 (FAIL → PASS) | OPEN (accept) | Accept. λ_chem now lies within 0.016 of the measured λ. |
| era3_003 | (600, 0.5, 12.8, 0.8, 45); high (550, 0.4, 13.0, 0.6, 40) | 0.9360 | 0.9988 | 0.93 | gas `POA_SIGNATURE` → `INCOMPLETE_COMBUSTION`; Δλ −0.006 → −0.069 crosses SF < −0.05 | IF-002 → IF-002 (PASS → FAIL: confidence, perception_gap) | FIXTURE | The row's `gas_lambda_measured` 0.93 matches the old λ of its own gases (0.936), not R1 (0.999). The row was authored on the old scale. Set `gas_lambda_measured` 0.93 → 1.00 (R1 of the row's gases, rounded to the row's precision). Then Δλ is −0.001, which keeps the expected gap `false`. |
| CASE-045 | (1200, 4.5, 12.5, 3.5, 20) | 0.9125 | 0.9819 | — | gas `SAMPLE_INVALID` both; registry PID `lambda_perception_delta` 0.0875 → 0.0181 (perception λ 1.0): SF-002's abs(Δλ) > 0.05 evidence is lost | SF-002 → MF-001 (FAIL → FAIL; fault_family PASS → FAIL) | OPEN | The row expects ERR-SF-005 (slow O2 response, `mode06_o2_response_margin_pct` 8.6). The base reached sensor_fault only through a Δλ that the old HC weight made. Missing: an SF-005 evidence path from the Mode 06 margin that does not rely on Δλ. |
| CASE-048 | (200, 0.5, 14.0, 1.5, 40) | 1.0501 | 1.0490 | — | Δλ −0.0501 → −0.0490: crosses the SF ±0.05 gate by 0.0011 | SF-001 → MF-001 (FAIL → FAIL; fault_family PASS → FAIL) | OPEN | Knife-edge. Same missing SF-005 Mode 06 path as CASE-045. The base PASS rested on a 0.0001 margin. |
| CSV-117 | (950, 0.6, 12.5, 1.4, 70) | 0.9179 | 1.0112 | 1.0 | gas `POA_SIGNATURE` → `INCOMPLETE_COMBUSTION` (box λ 0.97–1.50 entered); Δλ +0.082 → −0.011 (SF evidence lost) | SF-002 → CF-001 (FAIL → FAIL) | OPEN | R1 removes a spurious SF. Missing: the rank order that puts INCOMPLETE_COMBUSTION above POA for HC 950 once both boxes hold, and the ERR-MW-004 route. Neither is a λ question. |
| EXP-N005 | (60, 0.1, 13.5, 1.6, 280) | 1.1027 | 1.0775 | 1.0 | Old λ above truth filter 1.10, so Δλ was suppressed. Now Δλ −0.078 → SF gates | CF-001 → SF-001 (FAIL → FAIL) | OPEN | R1 reveals the gap the row expects (`expected_perception_gap` true). Missing: EF-008 vs SF-001 discrimination. |
| EXP-N014 | (800, 1.2, 12.5, 1.0, 50) | 0.8983 | 0.9783 | 0.94 | Old λ below truth filter 0.90; gas `POA_SIGNATURE` → `INCOMPLETE_COMBUSTION`; Δλ now −0.038 | CF-001 → SF-002 (FAIL → FAIL) | OPEN | Expected misfire ERR-MF-007. Missing: the MF-007 route. The family changes between two wrong labels. |
| EXP-N023 | (420, 0.4, 13.0, 0.4, 75) | 0.9414 | 0.9895 | 1.01 | gas `SAMPLE_INVALID` both; Δλ +0.069 → +0.020 (SF evidence lost) | SF-002 → CF-001 (FAIL → FAIL) | OPEN | Expected cam_timing ERR-CT-005. Missing: the CT-005 route; not a λ question. |
| MECH-005 | (850, 0.4, 13.5, 1.0, 65) | 0.9175 | 1.0014 | 0.98 | gas `POA_SIGNATURE` → `INCOMPLETE_COMBUSTION`; Δλ +0.062 → −0.021 (SF evidence lost) | SF-002 → CF-001 (FAIL → FAIL) | OPEN | Expected misfire ERR-MF-007. Same missing route as EXP-N014. |
| YAML-PDF_4G_04 | (1257, 0.49, 10.0, 3.5, 0) | 1.0083 | 1.1325 | 1.1325 | Δλ +0.124 → 0.000 (perception gap closes) | MF-001 → MF-001 (FAIL → PASS) | OPEN (accept) | Accept. The source's measured λ (1.1325) equals the R1 λ to four places. This is direct evidence for R1. |
| YAML-PDF_HI_006 | (110, 0.45, 12.5, 1.2, 0) | 1.0529 | 1.0445 | 1.0 | Δλ −0.053 → −0.045: SF ±0.05 gate no longer met | SF-001 → CF-001 (FAIL → FAIL; fault_family FAIL → PASS) | OPEN (accept) | Accept. CF-001 is the expected family (catalyst_failure). |
| case_001 | (220, 3.5, 11.8, 0.5, 120) | 0.8868 | 0.9114 | 0.92 | Old λ below truth filter 0.90; now Δλ +0.009 | MF-002 → EF-001 (FAIL → FAIL; fault_family, perception_gap FAIL → PASS) | OPEN (accept) | Accept. EF is the expected family (ecu_fault ERR-EF-006). |
| case_008 | (60, 0.1, 14.2, 1.8, 250) | 1.1115 | 1.0835 | 1.03 | Old λ above truth filter 1.10; now Δλ −0.053 → SF gate (by 0.003) | LC-001 → SF-001 (FAIL → FAIL; fault_family PASS → FAIL) | OPEN | Missing: where `gas_lambda_measured` 1.03 comes from. An analyser computing λ from these gases would show 1.0835 (R1) or 1.11 (old), not 1.03. If 1.03 is an analyser figure, the row is inconsistent. If it is a sensor figure, SF is defensible on gas evidence. |
| case_044 | (2500, 0.2, 13.5, 1.0, 150) | 0.7323 | 0.9423 | 1.0 | Old λ below truth filter 0.90; now Δλ +0.058 → SF gate | CF-001 → SF-002 (FAIL → FAIL) | OPEN | Expected mechanical_wear ERR-MW-007. Missing: the MW-007 route. Note for T-AUD-549: the `mechanical_wear` rule `lambda_chem < 0.94` (OilburnCases.md §P_NEW_11, MW-008) now sits 0.0023 below this row's λ. Its source vector was not in this row's reading scope. |

## Table C — cases that moved but that Verification step 4 does not print

Step 4 compares `verdict.confidence`. That field is `None` in all 314 records of both runs, so the step misses
dimension-only moves. A full dimension and `confidence_score` diff of the two runs finds 7 more cases. They explain
6 of the 8 `perception_gap` drop (75 → 67) and are listed for completeness.

| id | reading | λ old | λ new | λ meas | move | class | proposed resolution |
|---|---|---|---|---|---|---|---|
| CSV-041 | (150, 3.5, 13.0, 0.4, 40) | 0.8979 | 0.9160 | 0.88 | perception_gap FAIL → PASS (RM-001 both) | OPEN (accept) | Accept. |
| ECU-001 | (150, 3.5, 13.0, 0.4, 40) | 0.8979 | 0.9160 | 0.88 | perception_gap FAIL → PASS | OPEN (accept) | Accept. |
| EXT-221 | (150, 3.5, 13.0, 0.4, 40) | 0.8979 | 0.9160 | 0.88 | perception_gap FAIL → PASS | OPEN (accept) | Accept. |
| YAML-CSV41 | (150, 3.5, 13.0, 0.4, 40) | 0.8979 | 0.9160 | 0.88 | perception_gap FAIL → PASS | OPEN (accept) | Accept. |
| TC-021 | (150, 3.5, 13.0, 0.4, 40) | 0.8979 | 0.9160 | 0.916 | perception_gap FAIL → PASS | OPEN (accept) | Accept. The measured λ 0.916 equals R1. |
| PDF-4G-04 | (450, 0.05, 13.5, 2.5, 0) | 1.0920 | 1.1060 | 1.106 | perception_gap FAIL → PASS (MF-001 both) | OPEN (accept) | Accept. The measured λ 1.106 equals R1. |
| EXP-N026 | (600, 0.5, 12.8, 0.8, 45) | 0.9360 | 0.9988 | 0.93 | confidence_score 1.0 → 0.91 (IF-002 both) | FIXTURE | As era3_003 (same gases, measured λ on the old scale): `gas_lambda_measured` 0.93 → 1.00. |

## Hcv: the misfire and lean fixtures at 1.7261 and at `contracts.Hcv` 1.85

| fixture | reading | R1 @ Hcv 1.7261 | R1 @ Hcv 1.85 | assertion |
|---|---|---|---|---|
| misfire (test_misfire_immunity) | (1500, 0.2, 8, 4, 10) | 1.2004 | 1.1939 | [0.98, 1.05]: fails at both |
| R3 misfire reading (fuel Hcv 1.7261) | (6395, 0.0, 11.51, 5.46, 10) | 1.0001 | — | |
| R3 misfire reading, fuel Hcv 1.85 | (6275, 0.0, 11.294, 5.473, 0) | 1.0054 | 1.0000 | |
| masking probe | (1200, 0.5, 11.0, 4.0, 30) | 1.1532 | 1.1484 | |
| true-misfire idle | (1200, 0.3, 10.0, 4.5, 10) | 1.2097 | 1.2037 | |
| lean_moderate (sweep) | (20, 0.05, 13.0, 2.5, 200) | 1.1326 | **1.1297** | [1.13, 1.22]: passes at 1.7261, **fails at 1.85** |
| borderline_lean (sweep) | (30, 0.1, 14.0, 1.0, 80) | 1.0457 | 1.0446 | [1.03, 1.08]: passes at both |
| O2-bias high_wb | (50, 0.05, 13.0, 2.0, 50) | 1.1037 | 1.1014 | window [1.12, 1.18]: fails at both |
| MAF probe | (1200, 0.6, 10.0, 4.5, 80) | 1.1926 | 1.1869 | window [1.08, 1.18]: fails at both |

Hcv 1.85 moves λ by −0.003 to −0.006 on these lean readings. One sweep assertion (`lean_moderate`) then fails, at
0.0003 under its floor. If Cowork chooses 1.85, that case is a FIXTURE row for T-AUD-549 as well.

## R3 — misfire immunity: one of four cylinders not firing

**Setup.** A stoichiometric 4-cylinder engine. The ECU is assumed not to correct the mixture (open loop, or before
the trim reacts). Fuel CH_yO_z with y = Hcv 1.7261 and z = Ocv 0.0175. Basis: 1 C-mol of fuel per cylinder.
Air N2/O2 = 79.05/20.95 = 3.7733. The dead cylinder passes its fuel and air unburned. The NDIR reads HC as
n-hexane, so ppm C6 = C-mol / 6.

- Stoichiometric O2 per C: a = 1 + y/4 − z/2 = 1 + 0.431525 − 0.00875 = **1.422775**.
- Three firing cylinders: CO2 3, H2O 3 × y/2 = 2.589, N2 3 × a × 3.7733 = 16.105.
- Dead cylinder: fuel 1 C-mol (= 1/6 mol hexane-equivalent), O2 a = 1.422775, N2 a × 3.7733 = 5.368.
- Dry total (water condensed): 3 + 16.105 + 1.422775 + 5.368 + 0.1667 = **26.0635 mol**.
- Reading: CO2 = 3/26.0635 = **11.510 %**, O2 = 1.422775/26.0635 = **5.459 %**,
  HC = (1/6)/26.0635 × 10⁶ = **6395 ppm**, CO 0, NOx ≈ 0 (no combustion in that cylinder; firing cylinders give
  some NOx, set by the fixture).

**R1 λ at K1 6 × 10⁻⁴.**
- K1 × HC = 6395 × 6e-4 = 3.837 % (= 1/26.0635, all the fuel carbon).
- Water term: (Hcv/4 × 3.5/(3.5 + 0) − Ocv/2) × CO2 = (0.431525 − 0.00875) × 11.510 = 4.866.
- Numerator: 11.510 + 0 + 5.459 + 4.866 = 21.835.
- Denominator: 1.422775 × (11.510 + 0 + 3.837) = 1.422775 × 15.347 = 21.835.
- **λ = 1.0000** (computed 1.0000; with NOx 10 ppm, 1.0001).

The old equation gives (11.510 + 5.459)/(11.510 + 6395 × 0.0025) = 16.969/27.498 = **0.617** for the same exhaust.

**Does GAS_WIKI §4.3 hold for an NDIR reading?** Yes, under the R3 assumptions it holds exactly: it misses by
**0.0000**. If the fuel is Hcv 1.85 and the equation keeps 1.7261, it misses by **+0.0054** (1.0054). With matched
Hcv it is 1.0000 again.

Two conditions matter:
1. The NDIR must report all the fuel carbon as hexane. If it reads a fraction f of it, λ = 5.6911/(1.422775 × (3 + f)):
   f 0.7 → 1.081, f 0.5 → 1.143. The directive's K1 is a manufacturer-provided "NDIR to FID" factor for exactly this
   under-read. Its real size is not in the local sources this row read, so the size of this miss is OPEN for Cowork.
2. The fixture must be a consistent misfire exhaust. A dead cylinder gives O2/(K1 × HC) = a, so
   O2 % = 1.4228 × 6e-4 × HC ppm. The test fixture (HC 1500, O2 4 %) breaks this: HC 1500 implies O2 1.28 %. Its R1
   λ of 1.2004 is the equation reporting excess air correctly, not a failure of immunity.

## Wiki gas vectors and their λ (R1 over a 5-point grid per channel)

| vector (source) | wiki λ | R1 λ range over the gas box | R1 at the box midpoint | old λ range |
|---|---|---|---|---|
| CAM_TIMING_RETARDED_MAF idle (GASWIKI-06B l.47) | 1.08–1.18 | 1.051–1.317 | 1.1643 | 0.957–1.376 |
| CAM_TIMING_RETARDED_MAF 2500 (l.48) | 1.03–1.09 | 1.024–1.141 | 1.0771 | 0.989–1.175 |
| CAM_TIMING_ADVANCED idle (l.53) | 1.03–1.08 | 1.010–1.147 | 1.0688 | 0.943–1.164 |
| CAM_TIMING_ADVANCED 2500 (l.54) | 1.01–1.05 | 1.012–1.097 | 1.0505 | 0.986–1.122 |
| CAM_TIMING_RETARDED_MAP idle (l.41) | 0.75–0.88 | 0.740–0.896 | 0.8156 | 0.639–0.850 |
| CAM_TIMING_RETARDED_MAP 2500 (l.42) | 0.85–0.95 | 0.847–0.972 | 0.9075 | 0.780–0.951 |
| O2_SENSOR_BIASED_HIGH box (GAS_WIKI §7.15 → ontology) | wideband 1.12–1.18 (code) | 1.0125–1.1098 | — | — |

Every cam window's R1 midpoint falls inside the wiki's stated λ window. No cam bound needs to move. Only the
wideband O2-bias window cannot be reached inside its box.

## R4 — summary

**Counts per cause class.**

| population | FIXTURE | BOX | CHEMISTRY | OPEN | OPEN (accept) | total |
|---|---|---|---|---|---|---|
| Table A: failing tests | 16 | 1 | 2 | 0 | 0 | 19 |
| Table B: step-4 cases | 1 | 0 | 0 | 9 | 4 | 14 |
| Table C: dimension-only cases | 1 | 0 | 0 | 0 | 6 | 7 |

**Corpus counts (PER-DIMENSION FAILURE COUNTS, Accuracy cases only).**

| dimension | base `20261211_215809` | R1 `20261211_215923` | change |
|---|---|---|---|
| fault_family | 85 | 86 | +1 |
| fault_code | 149 | 149 | 0 |
| state | 7 | 7 | 0 |
| confidence | 112 | 111 | −1 |
| perception_gap | 75 | 67 | −8 |
| demotion_note_contains | 5 | 5 | 0 |

**Every code constant, ontology key and data value that T-AUD-549 would change.**

Code:
- `labs/gaslab/gaslab/contracts.py` `HC_FACTOR` 0.0025 → 0.0006 (K1, OIML R 99 / GK0008).
- `labs/gaslab/gaslab/brettschneider.py` `lambda_chem`: R1's numerator and denominator. Hcv 1.7261 when `hcv` is
  None; new Ocv constant 0.0175. The `contracts.Hcv` 1.85 decision is Cowork's (table above; out of scope here).
- `labs/gaslab/gaslab/rule_engine.py` `_calibrate_o2_bias_high_bounds`: in the wideband copy, add `o2` max 3.5
  (from 2.0); keep λ [1.12, 1.18] (BOX, Table A #15).

Ontology:
- No `gas_lab_ontology.yaml` key changes. The only BOX bound is the wideband-calibrated copy of
  `faults.O2_SENSOR_BIASED_HIGH.signature.o2`, which lives in code. These λ windows were checked against R1 and
  kept:
  - cam windows 1.08–1.18 / 1.03–1.09, 1.03–1.08 / 1.01–1.05, 0.75–0.88 / 0.85–0.95 (`rule_engine`, `resolution`);
  - rings `< 0.99`; turbo seal 0.995–1.005; catalyst precondition 0.98–1.02;
  - `RICH_MIXTURE.lambda.max` 0.97; `INCOMPLETE_COMBUSTION.lambda` 0.97–1.50.

Tests (fixtures only, Table A): the 19 rows above.
- `test_brettschneider.py`: 2 — R3 reading.
- `test_rank_candidates.py`: 1.
- `test_rule_engine.py`: 14, through 8 fixture literals:
  - `maf` 1200/0.6/10/4.5 → O2 3.49;
  - rings high O2 → 0.50;
  - turbo O2 → 0.65 / 0.15;
  - maf2500 idle → (1200, 0.3, 10.38, 3.32, 80);
  - dead cat → (300, 1.2, 11.8, 1.2, 500);
  - lean-retained O2 → 2.67;
  - adv-retained O2 → 1.57;
  - true-misfire O2 → 3.25;
  - o2 bias high_wb O2 → 2.86;
  - `_CAM_ADV` idle O2 → 1.80;
  - `_CAM_MAP_IDLE` → (400, 3.5, 10.5, 0.0, 5).
- `test_rule_engine_reachability.py` and `test_validators.py`: the `maf` probe → O2 3.49, plus an explicit
  UNCLASSIFIED witness (15000, 12.0, 4.0, 0.1, 10).

Corpus data (`apps/wired/v7/data/cases_petrol_v7.csv`):
- `gas_lambda_measured` 0.93 → 1.00 for era3_003 and EXP-N026.
- Owner: Cowork to assign. The corpus is not in T-AUD-549's stated scope.

Not changed by R1, noted only:
- The TIMING_RETARDED family (T-GASA-F4) did not appear in any failing test or moved case.
- COMLab gates crossed by λ_chem: truth filter 0.90 / 1.10, SF/EF ±0.05, `mechanical_wear` `lambda_chem < 0.94`
  (MW-008). These are not refitted here. The 9 OPEN corpus rows need non-λ routes.
