# Test CSV v7 (petrol) — specification

Row T-AUD-936, 2026-12-15. This file specifies the v7 petrol test CSV. It changes no case and no expected value.
T-AUD-937 audits each case for viability; the slice rows of (e) write the v7 rows.

- **Base:** `D:/4DLab/TestSuite/cases_petrol_master_v6.csv` (274 data rows, 69 columns, first column `case_id`,
  md5 `30355553`, 2026-06-09). Everything on `D:/` is read-only.
- **Format authorities:** `repo/harness/TestSuite/harness/scripts/reconcile_master.py` (12-value `FaultFamily`, blank
  perception gap → `False`, `lab_decidability`, quarantine of incomplete rows),
  `repo/labs/obdlab/tests/scripts/project_obdlab_cases.py` (rows with `OBD` in `lab_decidability`, the `rpm`/`ect`/
  `maf`/`map`/trim name map, `bank_config` → `number_of_banks`) and
  `repo/labs/dtclab/tests/scripts/project_dtclab_cases.py` (rows with `DTC` in `lab_decidability`, `dtcs`/`ff_*`
  carried as raw strings, 194 rows on v6).
- **Scope that binds:** petrol only; no cold-start diagnosis; vehicle scope full (1990-2010) and basic.
- **Generator:** `gen_case_table.py` (this folder) prints the (d) table:
  `C:/4DApp/.venv/Scripts/python.exe -I gen_case_table.py D:/4DLab/TestSuite/cases_petrol_master_v6.csv`.

## (a) Columns

v7 keeps all 69 v6 columns, in the v6 order, with their v6 names and value sets, `lab_decidability` included. The
three format scripts read v7 unchanged when the path points at it. v7 renames no column and drops no column.

The rules of `reconcile_master.py` stay binding on v7: `expected_top_fault_family` is one of the 12 `FaultFamily`
values; `expected_perception_gap` is `True` or `False`; `lab_decidability` is `COMLab` for a perception-gap row or an
`INVALID_`/`WARN_`/`FAIL_` sentinel, else `GASLab|OBD|DTC`; a row with a blank family and a blank perception gap goes
to quarantine, not into v7. The file is UTF-8 with a header row (the scripts read `utf-8-sig`).

v7 adds six columns after `lab_decidability`. Each one has a named consumer; a column with no consumer is not added.

| column | values | why | consumer |
|---|---|---|---|
| `iat` | °C, or blank | T-AUD-840: VEEngine abstains when IAT is absent. v6 has no IAT column, so every OBD case is an IAT-absent case by accident. The author states IAT, or leaves it blank on purpose. | wired OBD input `intake_air_temp_c` (OBDLab VEEngine) |
| `o2_upstream_voltage` | V, or blank | T-AUD-931/933: narrowband volts outside 0-1.275 V abort with `OBD_INPUT_OUT_OF_RANGE`. v6 holds only `o2_upstream_classification` (273 of 274 blank) and the downstream voltage. | wired OBD input `pid_oxygen_sensor_volts` |
| `upstream_o2_type` | `NARROWBAND`, `WIDEBAND_LINEAR`, or blank | T-AUD-933: the volts check runs only when OBDLab reads volts for this sensor type. | wired `overrides.upstream_o2_type` |
| `source_path` | path under `D:/4DLab` | R5: the case document the expected fields come from (section (b)). | T-AUD-937 viability audit; section (f) |
| `source_trust` | `primary-cited`, `own-wiki-derived` | R5: the trust class of `source_path`, from section (f). | T-AUD-937; a v7 case from an own-wiki-derived source needs a second, primary source or a FIX |
| `rulings` | comma list of `T-AUD-` ids, or `none` | R2/R3: the section (c) rulings that set an expected field of the row. | T-AUD-937 and the slice rows; `gen_case_table.py` run on v7 must agree with it |

## (b) Expected-value rule

Every expected field of v7 (`expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`,
`expected_state`, `expected_confidence_min`, `expected_confidence_max`, `expected_demotion_note_contains`,
`expected_perception_gap`, `lab_decidability`) comes from two sources only: the fault that the case document in
`source_path` describes, and the accepted rulings of section (c). **An expected field never comes from engine output.**
No author runs the engine to fill, check or "correct" an expected field. When the engine disagrees with an expected
field, that disagreement is a finding for a logic row, never a label: the expected field stays as the document and the
rulings say. A case whose document does not decide an expected field is not viable until the document or a ruling
decides it (T-AUD-937 verdict FIX or DROP). A case enters v7 only with a T-AUD-937 verdict of VIABLE, or FIX with the
fix applied.

## (c) Rulings that move an expected value

Source: `repo/apps/wired/audit_tasks/PROGRESS.md`, rows with status `done` and date 2026-12-11 or later (87 rows at the
first scan on 2026-12-15, plus T-AUD-836 and T-AUD-845, accepted during this row). Each row below can move a v6
expected field. The trigger column is the exact test that
`gen_case_table.py` applies to the v6 columns; a triggered case is marked for re-check, not relabelled.

| ruling | what it moves | (d) trigger on v6 columns |
|---|---|---|
| T-AUD-831 | A cranking sample (will-not-start) or a cold open-loop sample ranks as UNCLASSIFIED (classify Step 0, DEFINITIVE); no invented `no_fault`. Moves top fault, family, state, confidence. | `primary_symptom` in `non_starter`, `lean_no_start`; family `non_starter`; `engine_temp` = `cold`; top fault `ns_*` |
| T-AUD-833 | Cam-timing and timing-override hits, CATALYST_OVERWHELMED and WORN_PISTON_RINGS are SPECIFIC, not DEFINITIVE (lower confidence ceiling); EXHAUST_AIR_LEAK stays DEFINITIVE. Moves state and confidence bounds. | family `cam_timing`, or top fault matches cam/timing/vvt/rings/oil burn/dead catalyst/overwhelm |
| T-AUD-840 | VEEngine abstains when IAT is absent (no 25.0 °C default; with T-AUD-836: unmeasured IAT, load, TPS and VPWR stay None). Moves confidence of OBD-dependent verdicts. | any of `rpm`, `maf`, `map`, `stft_b1`, `ltft_b1`, `stft_b2`, `ltft_b2` present (v6 has no IAT) |
| T-AUD-846 | MAF two-point linearity abstains when theoretical airflow is not positive. Moves confidence. | `maf` present and `rpm` blank or <= 0 |
| T-AUD-841 | An absent ECT is a cold (not warmed) engine for the thermal gate. Moves top fault, family, state, confidence. | `ect` blank |
| T-AUD-845 | The OBDLab translator rejects a frame without engine_rpm, coolant_temp_c, shrtft1 or longft1 (PIDValidationError, cold frames included; no 0.0 trim fill). Moves top fault, family, state, input quality, confidence. | any OBD live column present and any of `rpm`, `ect`, `stft_b1`, `ltft_b1` blank |
| T-AUD-852 | Gas input outside the GasReading / GasLabPayload bounds aborts with `GAS_INPUT_OUT_OF_RANGE`; a blank high-idle value is ignored. Moves state, input quality, top fault. | `hc`/`co`/`co2`/`o2`/`nox` (idle or `_2500`) outside 0-20000 / 0-15 / 0-22 / 0-22 / 0-5000, or `lambda_analyser` outside 0.5-2.0 |
| T-AUD-931 | Out-of-range OBD input aborts with `OBD_INPUT_OUT_OF_RANGE` (narrowband volts 0-1.275 V; wideband ratio 0.7-1.3, T-AUD-692 R1b). Moves state, input quality, top fault. | `obd_lambda` outside 0.7-1.3, or `o2_downstream_voltage` outside 0-1.275 |
| T-AUD-932 | A blank measured lambda is absent (None), not a validation error. Moves state and input quality. | `lambda_analyser` blank |
| T-AUD-933 | The narrowband-volts abort applies only when OBDLab reads volts (not on a WIDEBAND_LINEAR car). Moves the same fields as 931. | no v6 trigger: needs `upstream_o2_type` and `o2_upstream_voltage` of (a) |
| T-AUD-835 | A fault pair is separated only by exclusive DNA constraints or disjoint state sets; 7 overlapping pairs stay open (T-AUD-934). Moves the top fault and its confidence ceiling where a pair member is expected. | top fault matches a pair member: light-off, retard/late ignition, overwhelm/dead catalyst, intake-valve carbon, head gasket/coolant, EGR, advance, spark plug/coil/ignition, incomplete combustion |
| T-AUD-788 | Symptom prior re-chooses the verdict when it lifts a rule above the current winner (confirmed by T-AUD-918). Moves top fault, family, state, confidence. | `primary_symptom` set and not `none` |
| T-AUD-789 | A no-fault winner that competing fault rules outscore gets margin abstention and differential siblings. Moves state and confidence. | family `no_fault` |
| T-AUD-797 | An INVALID sample keeps `SAMPLE_INVALID` (with T-AUD-798: raw gas withheld from non-invalid rules; T-AUD-819: no OPTIMAL_HEALTH on an aborted session). Moves top fault and state. | state `invalid_input`, or top fault `INVALID*`/`FAIL_*`/`WARN_*` |
| T-AUD-799 | Freeze-frame warm threshold 70.0 → 75.0 °C. Moves top fault and state. | `ff_ect` in [70, 75) |
| T-AUD-801 | `ect_c`/`maf` read live OBD first, freeze frame second. Moves state. | `ect` and `ff_ect` both present |
| T-AUD-803 | An ungated catch-all (`VVT_FAILURE`) does not win when no specific box matches. Moves top fault. | top fault matches `vvt` |
| T-AUD-804 | Collision override needs CO + CO2 < 15 with HC <= 100 (leak) or λ < 1 and CO > 1.0 (rich misfire); else fall through. Moves top fault and family. | `co + co2 < 15` and (`hc <= 100` or `lambda_analyser < 1` and `co > 1.0`) |
| T-AUD-806 | A zero-carbon sample is maximally lean, not stoichiometric. Moves top fault and family. | `co` = 0 and `co2` = 0 |
| T-AUD-807 | An invalid high-idle reading is rejected before resolution (with T-AUD-808: LEAN_MIXTURE kept when lean persists at high idle). Moves top fault and state. | any `*_2500` gas column present |
| T-AUD-809 | A dead-at-both-speeds catalyst routes to CATALYST_OVERWHELMED (with T-AUD-810: stoichiometric precondition only for CATALYST_NOT_LIGHTING_OFF). Moves top fault. | family `catalyst_failure` |
| T-AUD-811 | Absent fuel-system status stays None (Gate 2 OPEN_LOOP). Moves state and confidence. | `fuel_status` blank |
| T-AUD-815 | NF-001 is gated on "no confirmed DTC", not on a 19-code list (with T-AUD-794: decisive C5 or C2 catalyst-fail blocks NF-001/NF-002). Moves top fault and state. | family `no_fault` and `dtcs` present |
| T-AUD-822 | The catalyst-damage misfire regex covers P0310-P0312 (with T-AUD-823: the override is gated on `has_catalyst`). Moves top fault and confidence ceiling. | `dtcs` or `ff_dtcs` holds P0300-P0312 |
| T-AUD-921 | LEAN_MIXTURE vs LEAN_MISFIRE is chosen by the T-AUD-921 specificity metric, POA and TIMING_RETARDED stay reachable. Moves top fault. | family `lean_condition`, or top fault matches `lean_misfire` |
| T-AUD-923 | NF-001 does not fire at ECT >= 120 °C (CRITICAL_OVERHEAT) and still fires when ECT is absent (with T-AUD-817: overheating rules gate on ECT). Moves top fault and state. | `ect >= 120`, or `primary_symptom` = `overheating` |

**Global rulings** (they act on every case; no column trigger, so (d) does not repeat them): T-AUD-820 (margin
abstention and sibling order use the reported, capped scores), T-AUD-827 (a no-fire output reports LOW_CERTAINTY, not
HIGH_ASSURANCE), T-AUD-834 (CATCH_ALL ranks last in `rank_candidates`), T-AUD-830/832 (upgraded `validity` and `dna`
reach `rank_candidates`).

**Rows read and not listed** (no v6 expected field can move): register and docs resyncs (T-AUD-919, 924, 925, 926,
909), BDD text (781), UI payload typing (818, 854, 855, 856), ingestion type guards with no v6 channel (842, 843, 844,
847, 851, 853, 862, 863, 880, 881, 882), DTCLab projection-only outputs (848, 849, 850), Stage-D power loss with no
v6 expected column (824, 864, 865, 922), COMLab internals with no v6 input (790, 793, 795, 796, 800, 802, 821, 825,
826, 828, 829), schema and registry tooling (814, 866, 868, 875, 876, 878), the OBDLab VE validity inputs (837, 838,
839), and 812 (the OBDLab half of 931).

## (d) Per-case ruling table

One line per v6 `case_id` (274), generated by `gen_case_table.py`. "Rulings" are the section (c) rows whose trigger
matches; "columns" are the v6 columns those rulings may change. No v6 case is untouched: T-AUD-840 alone marks every
case with OBD live data, because v6 carries no IAT.

| case_id | rulings (T-AUD-) | v6 columns that may change |
| --- | --- | --- |
| CSV-001 | 840, 845, 789 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CSV-005 | 840, 845, 789 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CSV-016 | 840, 845, 804, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CSV-018 | 840, 845 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CSV-022 | 840, 845, 835, 788, 822 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CSV-025 | 840, 845 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CSV-041 | 840, 845 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CSV-043 | 840, 845 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CSV-045 | 840, 845 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CSV-052 | 840, 845, 788 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CSV-066 | 840, 845, 788, 822 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CSV-068 | 840, 845, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CSV-072 | 840, 845 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CSV-081 | 840, 845, 931, 789, 797 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CSV-083 | 840, 845, 931, 932, 789, 797, 804, 806 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CSV-095 | 840, 845 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CSV-100 | 840, 845, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| REAL-001 | 831, 840, 841, 845, 852, 931, 835, 811 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| REAL-002 | 831, 840, 845, 852, 931, 788, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| REAL-003 | 831, 840, 841, 845, 852, 931, 788, 804, 811 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| REAL-004 | 840, 845, 931, 835, 788, 804, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| REAL-005 | 833, 840, 845, 931, 835, 809 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| MECH-001 | 833, 840, 845, 788 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| MECH-002 | 840, 845, 835, 788, 923 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| MECH-003 | 840, 845, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| MECH-004 | 833, 840, 845, 835 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| MECH-005 | 831, 840, 845, 835, 788, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| MECH-006 | 840, 845, 788 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| ECU-001 | 840, 845 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| ECU-002 | 840, 845 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| ECU-003 | 840, 845 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| ECU-007 | 840, 845, 788, 822 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| ECU-008 | 840, 845, 788 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| ECU-009 | 840, 845 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| TC-011 | 840, 845, 804, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| TC-021 | 840, 845 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| TC-046 | 840, 845 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| TC-048 | 840, 845, 804 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| PDF-HI-001 | 840, 845, 931 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| PDF-HI-002 | 840, 845, 931, 788, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| PDF-HI-005 | 840, 845, 931, 789 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| PDF-HI-006 | 840, 845, 931, 804, 809 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| PDF-HI-007 | 840, 845, 804 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| PDF-HI-008 | 840, 845, 835, 788 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| PDF-HI-010 | 840, 845, 931, 789 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| PDF-4G-01 | 840, 845, 931, 804, 809 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| PDF-4G-02 | 840, 845, 931, 788 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| PDF-4G-03 | 840, 845, 931 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| PDF-4G-04 | 840, 845, 931, 835, 788 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| PDF-4G-05 | 840, 845, 931 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| RULE-CO-1 | 840, 845, 931, 804 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| RULE-NOx-1 | 840, 845, 931, 789, 797, 804 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| YAML-TC1 | 841, 789, 811 | `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| YAML-TC11 | 841, 789, 797, 804, 811, 815 | `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| YAML-TC12 | 841, 811 | `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| YAML-TC21 | 841, 789, 797, 811, 815 | `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| YAML-TC22 | 841, 811 | `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| YAML-TC36 | 841, 788, 811, 822 | `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| YAML-TC37 | 841, 788, 811, 822 | `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| YAML-TC46 | 841, 811 | `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| YAML-TC47 | 841, 811 | `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| YAML-TC48 | 841, 789, 797, 804, 811, 815 | `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| YAML-CSV1 | 840, 845, 789 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| YAML-CSV5 | 840, 845, 789 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| YAML-CSV16 | 840, 845, 789, 797, 804, 815 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| YAML-CSV18 | 840, 845 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| YAML-CSV22 | 840, 845, 835, 788, 822 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| YAML-CSV25 | 840, 845 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| YAML-CSV41 | 840, 845 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| YAML-CSV43 | 840, 845 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| YAML-CSV45 | 840, 845 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| YAML-CSV52 | 840, 845, 788 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| YAML-CSV66 | 840, 845, 788, 822 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| YAML-CSV68 | 840, 845, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| YAML-CSV72 | 840, 845 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| YAML-CSV81 | 841, 789, 797, 811 | `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| YAML-CSV83 | 841, 932, 789, 797, 804, 806, 811 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| YAML-CSV95 | 840, 845 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| YAML-CSV100 | 840, 845, 789, 797, 815 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| YAML-RULE_CO_1 | 841, 788, 804, 811 | `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| YAML-RULE_CO2_1 | 841, 789, 797, 804, 811 | `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| YAML-RULE_NOx_1 | 841, 804, 811 | `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| YAML-PDF_HI_001 | 841, 811 | `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| YAML-PDF_HI_002 | 841, 788, 811 | `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| YAML-PDF_HI_005 | 841, 789, 804, 811 | `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| YAML-PDF_HI_006 | 841, 809, 811 | `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| YAML-PDF_HI_007 | 841, 789, 797, 804, 811 | `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| YAML-PDF_HI_008 | 841, 788, 789, 797, 811 | `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| YAML-PDF_HI_010 | 841, 789, 804, 811 | `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| YAML-PDF_4G_01 | 841, 809, 811 | `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| YAML-PDF_4G_02 | 841, 788, 811 | `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| YAML-PDF_4G_03 | 841, 804, 811 | `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| YAML-PDF_4G_04 | 841, 788, 811 | `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| YAML-PDF_4G_05 | 841, 788, 811 | `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CSV-101 | 840, 845, 788, 822 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CSV-102 | 840, 845, 788, 822 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CSV-103 | 840, 845, 788, 822 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CSV-104 | 840, 845, 788, 822 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CSV-105 | 840, 845, 788 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CSV-106 | 840, 845, 788 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CSV-107 | 840, 845, 788, 822 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CSV-108 | 840, 845, 788, 822 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CSV-109 | 840, 845, 804, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CSV-110 | 840, 845, 804, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CSV-111 | 840, 845, 804, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CSV-112 | 840, 845, 804, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CSV-113 | 840, 845, 835, 788, 804, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CSV-114 | 840, 845, 835, 788, 804, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CSV-115 | 833, 840, 845, 835 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CSV-116 | 833, 840, 845, 835, 788 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CSV-117 | 840, 845, 788 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CSV-118 | 840, 845, 788 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CSV-119 | 840, 845, 835, 788 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CSV-120 | 840, 845, 835, 788 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CSV-121 | 840, 845, 804, 809 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CSV-122 | 840, 845, 804, 809 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CSV-123 | 840, 845, 804 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CSV-124 | 840, 845, 804 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CSV-125 | 840, 845 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CSV-126 | 840, 845 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CSV-127 | 831, 840, 841, 845, 788, 789, 811 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CSV-128 | 831, 840, 841, 845, 788, 789, 811 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXP-N001 | 840, 845, 804, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXP-N002 | 840, 845 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXP-N003 | 840, 845 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXP-N004 | 840, 845, 804 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXP-N005 | 840, 845, 804 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXP-N006 | 840, 845, 804 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXP-N007 | 833, 840, 845, 803 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXP-N008 | 833, 840, 845, 788, 809 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXP-N009 | 840, 845, 804, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXP-N010 | 840, 845, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXP-N011 | 840, 845, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXP-N012 | 840, 845, 804, 809 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXP-N013 | 840, 845 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXP-N014 | 831, 840, 845, 835, 804, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXP-N015 | 840, 845, 804 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXP-N016 | 840, 845, 788, 822 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXP-N017 | 840, 845, 804, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXP-N018 | 840, 845 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXP-N019 | 840, 845, 804 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXP-N020 | 840, 845 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXP-N021 | 840, 845, 788, 804, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXP-N022 | 840, 845, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXP-N023 | 833, 840, 845, 788, 803 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXP-N025 | 840, 845, 804, 809 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXP-N026 | 840, 845, 835, 788 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXP-N027 | 831, 840, 845, 804 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXP-N028 | 840, 845, 804 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXP-N029 | 840, 845, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXP-N030 | 840, 845, 788 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXT-201 | 840, 846, 845, 801, 804, 807, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXT-202 | 840, 846, 845, 801, 804, 807, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXT-203 | 840, 846, 845, 801, 804, 807 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXT-204 | 840, 846, 845, 801, 804, 807, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXT-205 | 840, 846, 845, 801, 804, 807, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXT-206 | 840, 846, 845, 801, 804, 807, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXT-207 | 840, 846, 845, 801, 804, 807, 809 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXT-208 | 840, 846, 845, 801, 804, 807, 809 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXT-209 | 833, 840, 846, 845, 835, 801, 803, 807 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXT-210 | 831, 833, 840, 846, 845, 835, 788, 801, 803, 807 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXT-211 | 840, 846, 845, 835, 788, 801, 804, 807, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXT-212 | 831, 840, 846, 845, 835, 788, 801, 804, 807, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXT-213 | 833, 840, 846, 845, 835, 801, 804, 807, 809 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXT-214 | 840, 846, 845, 801, 804, 807, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXT-215 | 840, 846, 845, 801, 804, 807, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXT-216 | 831, 840, 846, 841, 845, 788, 789, 811, 815 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXT-217 | 831, 840, 846, 845, 801 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXT-218 | 840, 846, 845, 801, 804, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXT-219 | 840, 846, 845, 801 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXT-220 | 840, 846, 845, 789, 801 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXT-221 | 840, 846, 845, 801 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXT-222 | 840, 846, 845, 801, 807 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXT-223 | 833, 840, 846, 845, 801, 807 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXT-224 | 831, 840, 846, 845, 835, 788, 801, 822 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXT-225 | 831, 840, 846, 841, 845, 788, 811, 822 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXT-226 | 840, 846, 845, 788, 801, 822 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXT-227 | 840, 846, 845, 801 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXT-228 | 840, 846, 845, 788, 801, 822 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXT-229 | 840, 846, 845, 801, 804 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXT-230 | 840, 846, 845, 801 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXT-231 | 840, 846, 845, 789, 801 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXT-232 | 840, 846, 845, 788, 801, 809 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXT-233 | 833, 840, 846, 845, 788, 801, 809 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXT-234 | 840, 846, 845, 788, 801, 822 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXT-235 | 840, 846, 845, 835, 788, 801, 822 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXT-236 | 840, 846, 845, 835, 788, 801, 822 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXT-237 | 840, 846, 845, 788, 801, 822 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| EXT-240 | 840, 846, 845, 801, 804, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CASE-009 | 840, 846, 845, 789, 801 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CASE-010 | 840, 846, 845, 801 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CASE-011 | 840, 846, 845, 801, 804, 807, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CASE-012 | 840, 846, 845, 801, 804, 807, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CASE-013 | 840, 846, 845, 801, 804, 807, 809 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CASE-014 | 840, 846, 845, 788, 801, 804 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CASE-015 | 840, 846, 845, 801, 809 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CASE-016 | 833, 840, 846, 845, 835, 801, 807, 809 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CASE-017 | 840, 846, 845, 801, 804, 807, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CASE-018 | 833, 840, 846, 845, 788, 801, 803, 807 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CASE-019 | 840, 846, 845, 801, 804, 807, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CASE-020 | 840, 846, 845, 835, 788, 801, 804, 807, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CASE-021 | 831, 840, 846, 841, 845, 788, 811, 822 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CASE-022 | 840, 846, 845, 801, 804 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CASE-023 | 831, 840, 846, 845, 801 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CASE-024 | 840, 846, 845, 835, 788, 801, 822 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CASE-025 | 840, 846, 845, 801, 804, 807, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CASE-026 | 840, 846, 845, 835, 801, 804, 809 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CASE-027 | 840, 846, 845, 801, 804, 807, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CASE-028 | 840, 846, 845, 788, 801, 822 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CASE-029 | 840, 846, 845, 801, 804, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CASE-030 | 840, 846, 845, 801, 804, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CASE-031 | 840, 846, 845, 801 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CASE-032 | 840, 846, 845, 801, 804, 807, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CASE-033 | 831, 840, 846, 845, 835, 788, 801, 822 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CASE-034 | 840, 846, 845, 801, 804, 807, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CASE-035 | 840, 846, 845, 835, 801 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CASE-036 | 840, 846, 845, 801, 804, 807, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CASE-037 | 840, 846, 845, 801, 804 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CASE-038 | 840, 846, 845, 788, 801, 822, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CASE-039 | 831, 840, 846, 845, 801, 804 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CASE-040 | 840, 846, 845, 801, 807 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CASE-041 | 841, 789, 797, 804, 811 | `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CASE-043 | 841, 789, 797, 811 | `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CASE-045 | 841, 932, 797, 811 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CASE-046 | 841, 932, 789, 797, 811 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CASE-047 | 841, 932, 789, 797, 804, 806, 811 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| CASE-048 | 831, 841, 932, 797, 811 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| case_001 | 840, 788 | `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| case_002 | 831, 840, 788, 801, 804, 811 | `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| case_003 | 840, 845, 788, 804, 811, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| case_004 | 840, 804 | `expected_top_fault`, `expected_top_fault_family`, `expected_confidence_min`, `expected_confidence_max` |
| case_005 | 840, 788, 801, 822 | `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| case_006 | 831, 840, 841, 845, 852, 788, 804, 811 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| case_007 | 831, 840, 841, 845, 788, 811 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| case_008 | 840, 804, 921 | `expected_top_fault`, `expected_top_fault_family`, `expected_confidence_min`, `expected_confidence_max` |
| case_009 | 840, 804 | `expected_top_fault`, `expected_top_fault_family`, `expected_confidence_min`, `expected_confidence_max` |
| case_010 | 840, 788, 801, 809 | `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| case_012 | 840, 789, 801, 804, 822 | `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| case_013 | 840, 804 | `expected_top_fault`, `expected_top_fault_family`, `expected_confidence_min`, `expected_confidence_max` |
| case_014 | 840, 845, 789, 804, 811 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| case_015 | 840, 804 | `expected_top_fault`, `expected_top_fault_family`, `expected_confidence_min`, `expected_confidence_max` |
| case_016 | 840, 845, 804, 811, 921 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| case_017 | 840, 804 | `expected_top_fault`, `expected_top_fault_family`, `expected_confidence_min`, `expected_confidence_max` |
| case_018 | 840, 822, 921 | `expected_top_fault`, `expected_confidence_min`, `expected_confidence_max` |
| case_019 | 840, 835, 921 | `expected_top_fault`, `expected_confidence_min`, `expected_confidence_max` |
| case_022 | 840, 788, 822 | `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| case_023 | 840, 804 | `expected_top_fault`, `expected_top_fault_family`, `expected_confidence_min`, `expected_confidence_max` |
| case_024 | 840, 801, 809 | `expected_top_fault`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| case_025 | 840, 804 | `expected_top_fault`, `expected_top_fault_family`, `expected_confidence_min`, `expected_confidence_max` |
| case_026 | 840, 931, 804 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| case_027 | 840, 804 | `expected_top_fault`, `expected_top_fault_family`, `expected_confidence_min`, `expected_confidence_max` |
| case_028 | 840, 789, 804 | `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| case_029 | 840, 804 | `expected_top_fault`, `expected_top_fault_family`, `expected_confidence_min`, `expected_confidence_max` |
| case_030 | 840, 804 | `expected_top_fault`, `expected_top_fault_family`, `expected_confidence_min`, `expected_confidence_max` |
| case_031 | 840, 801, 804, 921 | `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| case_032 | 840, 804, 921 | `expected_top_fault`, `expected_top_fault_family`, `expected_confidence_min`, `expected_confidence_max` |
| case_033 | 840, 804 | `expected_top_fault`, `expected_top_fault_family`, `expected_confidence_min`, `expected_confidence_max` |
| case_034 | 840, 809 | `expected_top_fault`, `expected_confidence_min`, `expected_confidence_max` |
| case_035 | 840, 788, 804, 822 | `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| case_036 | 833, 840, 835, 788, 804 | `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| case_037 | 831, 840, 788, 801, 804, 811 | `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| case_038 | 840, 804 | `expected_top_fault`, `expected_top_fault_family`, `expected_confidence_min`, `expected_confidence_max` |
| case_039 | 840, 804 | `expected_top_fault`, `expected_top_fault_family`, `expected_confidence_min`, `expected_confidence_max` |
| case_040 | 831, 840, 841, 845, 852, 788, 804, 811 | `expected_input_quality`, `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| case_041 | 840 | `expected_confidence_min`, `expected_confidence_max` |
| case_042 | 833, 840, 788, 803, 804 | `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| case_043 | 840, 804, 921 | `expected_top_fault`, `expected_top_fault_family`, `expected_confidence_min`, `expected_confidence_max` |
| case_044 | 833, 840, 788 | `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| case_045 | 840, 804 | `expected_top_fault`, `expected_top_fault_family`, `expected_confidence_min`, `expected_confidence_max` |
| case_046 | 840, 804 | `expected_top_fault`, `expected_top_fault_family`, `expected_confidence_min`, `expected_confidence_max` |
| case_047 | 840, 804, 921 | `expected_top_fault`, `expected_top_fault_family`, `expected_confidence_min`, `expected_confidence_max` |
| case_048 | 840, 804, 921 | `expected_top_fault`, `expected_top_fault_family`, `expected_confidence_min`, `expected_confidence_max` |
| case_049 | 840, 789, 804, 815 | `expected_top_fault`, `expected_top_fault_family`, `expected_state`, `expected_confidence_min`, `expected_confidence_max` |
| case_050 | 840, 804, 921 | `expected_top_fault`, `expected_top_fault_family`, `expected_confidence_min`, `expected_confidence_max` |

## (e) Slice plan

T-AUD-937 runs over these slices; each slice is one proposed ledger row. Cowork registers the rows with the next
free IDs at review; this row does not edit `PROGRESS.md`. Slices 01-10 hold the 274 v6 cases in v6 order; slices 11
onward hold the candidate additions of (f), in (f) order. The dropped cases of (f) get no slice.

Every slice row has one deliverable and one pass line:

- **Deliverable:** `repo/apps/wired/audit_tasks/testcsv_v7/slices/S<nn>.md`, with one line per case id of the slice:
  `case_id | verdict (VIABLE, FIX or DROP) | source_path | source_trust | rulings | reason`, and for each VIABLE case
  or applied FIX, the v7 row in `repo/apps/wired/audit_tasks/testcsv_v7/slices/S<nn>.csv` (v7 columns of (a)).
- **Pass:** every case id of the slice has exactly one verdict line; every CSV row is a VIABLE or applied-FIX case,
  has `source_path`, `source_trust` and `rulings` filled, and each expected field traces to the document or a (c)
  ruling (section (b)); no engine run is cited as evidence.

| slice | proposed row title | files | pass |
|---|---|---|---|
| S01 | T-AUD-937 viability S01: 28 v6 cases, CSV-001 .. MECH-006 | `testcsv_v7/slices/S01.md`, `testcsv_v7/slices/S01.csv` | S01.md has 28 verdict lines, one per listed id; every S01.csv row meets the (e) pass line |
| S02 | T-AUD-937 viability S02: 28 v6 cases, ECU-001 .. YAML-TC21 | `testcsv_v7/slices/S02.md`, `testcsv_v7/slices/S02.csv` | S02.md has 28 verdict lines, one per listed id; every S02.csv row meets the (e) pass line |
| S03 | T-AUD-937 viability S03: 28 v6 cases, YAML-TC22 .. YAML-PDF_HI_002 | `testcsv_v7/slices/S03.md`, `testcsv_v7/slices/S03.csv` | S03.md has 28 verdict lines, one per listed id; every S03.csv row meets the (e) pass line |
| S04 | T-AUD-937 viability S04: 28 v6 cases, YAML-PDF_HI_005 .. CSV-118 | `testcsv_v7/slices/S04.md`, `testcsv_v7/slices/S04.csv` | S04.md has 28 verdict lines, one per listed id; every S04.csv row meets the (e) pass line |
| S05 | T-AUD-937 viability S05: 27 v6 cases, CSV-119 .. EXP-N017 | `testcsv_v7/slices/S05.md`, `testcsv_v7/slices/S05.csv` | S05.md has 27 verdict lines, one per listed id; every S05.csv row meets the (e) pass line |
| S06 | T-AUD-937 viability S06: 27 v6 cases, EXP-N018 .. EXT-215 | `testcsv_v7/slices/S06.md`, `testcsv_v7/slices/S06.csv` | S06.md has 27 verdict lines, one per listed id; every S06.csv row meets the (e) pass line |
| S07 | T-AUD-937 viability S07: 27 v6 cases, EXT-216 .. CASE-012 | `testcsv_v7/slices/S07.md`, `testcsv_v7/slices/S07.csv` | S07.md has 27 verdict lines, one per listed id; every S07.csv row meets the (e) pass line |
| S08 | T-AUD-937 viability S08: 27 v6 cases, CASE-013 .. CASE-039 | `testcsv_v7/slices/S08.md`, `testcsv_v7/slices/S08.csv` | S08.md has 27 verdict lines, one per listed id; every S08.csv row meets the (e) pass line |
| S09 | T-AUD-937 viability S09: 27 v6 cases, CASE-040 .. case_023 | `testcsv_v7/slices/S09.md`, `testcsv_v7/slices/S09.csv` | S09.md has 27 verdict lines, one per listed id; every S09.csv row meets the (e) pass line |
| S10 | T-AUD-937 viability S10: 27 v6 cases, case_024 .. case_050 | `testcsv_v7/slices/S10.md`, `testcsv_v7/slices/S10.csv` | S10.md has 27 verdict lines, one per listed id; every S10.csv row meets the (e) pass line |
| S11 | T-AUD-937 viability S11: 27 candidate cases, LIB-P_100 .. LIB-POISON_Si | `testcsv_v7/slices/S11.md`, `testcsv_v7/slices/S11.csv` | S11.md has 27 verdict lines, one per listed id; every S11.csv row meets the (e) pass line |
| S12 | T-AUD-937 viability S12: 27 candidate cases, LIB-POISON_P .. VOL4-E14 | `testcsv_v7/slices/S12.md`, `testcsv_v7/slices/S12.csv` | S12.md has 27 verdict lines, one per listed id; every S12.csv row meets the (e) pass line |
| S13 | T-AUD-937 viability S13: 27 candidate cases, VOL4-E15 .. VOL3-2.2 | `testcsv_v7/slices/S13.md`, `testcsv_v7/slices/S13.csv` | S13.md has 27 verdict lines, one per listed id; every S13.csv row meets the (e) pass line |
| S14 | T-AUD-937 viability S14: 27 candidate cases, VOL3-3.1 .. GAS-ESO-001 | `testcsv_v7/slices/S14.md`, `testcsv_v7/slices/S14.csv` | S14.md has 27 verdict lines, one per listed id; every S14.csv row meets the (e) pass line |
| S15 | T-AUD-937 viability S15: 27 candidate cases, GAS-GIV-001 .. NS-C03 | `testcsv_v7/slices/S15.md`, `testcsv_v7/slices/S15.csv` | S15.md has 27 verdict lines, one per listed id; every S15.csv row meets the (e) pass line |
| S16 | T-AUD-937 viability S16: 27 candidate cases, NS-C04 .. NS-D20 | `testcsv_v7/slices/S16.md`, `testcsv_v7/slices/S16.csv` | S16.md has 27 verdict lines, one per listed id; every S16.csv row meets the (e) pass line |
| S17 | T-AUD-937 viability S17: 27 candidate cases, FF-01 .. FF-29 | `testcsv_v7/slices/S17.md`, `testcsv_v7/slices/S17.csv` | S17.md has 27 verdict lines, one per listed id; every S17.csv row meets the (e) pass line |
| S18 | T-AUD-937 viability S18: 26 candidate cases, FF-30 .. FFDS-1 | `testcsv_v7/slices/S18.md`, `testcsv_v7/slices/S18.csv` | S18.md has 26 verdict lines, one per listed id; every S18.csv row meets the (e) pass line |

Case-id lists:

- **S01** (v6, 28): CSV-001, CSV-005, CSV-016, CSV-018, CSV-022, CSV-025, CSV-041, CSV-043, CSV-045, CSV-052, CSV-066, CSV-068, CSV-072, CSV-081, CSV-083, CSV-095, CSV-100, REAL-001, REAL-002, REAL-003, REAL-004, REAL-005, MECH-001, MECH-002, MECH-003, MECH-004, MECH-005, MECH-006
- **S02** (v6, 28): ECU-001, ECU-002, ECU-003, ECU-007, ECU-008, ECU-009, TC-011, TC-021, TC-046, TC-048, PDF-HI-001, PDF-HI-002, PDF-HI-005, PDF-HI-006, PDF-HI-007, PDF-HI-008, PDF-HI-010, PDF-4G-01, PDF-4G-02, PDF-4G-03, PDF-4G-04, PDF-4G-05, RULE-CO-1, RULE-NOx-1, YAML-TC1, YAML-TC11, YAML-TC12, YAML-TC21
- **S03** (v6, 28): YAML-TC22, YAML-TC36, YAML-TC37, YAML-TC46, YAML-TC47, YAML-TC48, YAML-CSV1, YAML-CSV5, YAML-CSV16, YAML-CSV18, YAML-CSV22, YAML-CSV25, YAML-CSV41, YAML-CSV43, YAML-CSV45, YAML-CSV52, YAML-CSV66, YAML-CSV68, YAML-CSV72, YAML-CSV81, YAML-CSV83, YAML-CSV95, YAML-CSV100, YAML-RULE_CO_1, YAML-RULE_CO2_1, YAML-RULE_NOx_1, YAML-PDF_HI_001, YAML-PDF_HI_002
- **S04** (v6, 28): YAML-PDF_HI_005, YAML-PDF_HI_006, YAML-PDF_HI_007, YAML-PDF_HI_008, YAML-PDF_HI_010, YAML-PDF_4G_01, YAML-PDF_4G_02, YAML-PDF_4G_03, YAML-PDF_4G_04, YAML-PDF_4G_05, CSV-101, CSV-102, CSV-103, CSV-104, CSV-105, CSV-106, CSV-107, CSV-108, CSV-109, CSV-110, CSV-111, CSV-112, CSV-113, CSV-114, CSV-115, CSV-116, CSV-117, CSV-118
- **S05** (v6, 27): CSV-119, CSV-120, CSV-121, CSV-122, CSV-123, CSV-124, CSV-125, CSV-126, CSV-127, CSV-128, EXP-N001, EXP-N002, EXP-N003, EXP-N004, EXP-N005, EXP-N006, EXP-N007, EXP-N008, EXP-N009, EXP-N010, EXP-N011, EXP-N012, EXP-N013, EXP-N014, EXP-N015, EXP-N016, EXP-N017
- **S06** (v6, 27): EXP-N018, EXP-N019, EXP-N020, EXP-N021, EXP-N022, EXP-N023, EXP-N025, EXP-N026, EXP-N027, EXP-N028, EXP-N029, EXP-N030, EXT-201, EXT-202, EXT-203, EXT-204, EXT-205, EXT-206, EXT-207, EXT-208, EXT-209, EXT-210, EXT-211, EXT-212, EXT-213, EXT-214, EXT-215
- **S07** (v6, 27): EXT-216, EXT-217, EXT-218, EXT-219, EXT-220, EXT-221, EXT-222, EXT-223, EXT-224, EXT-225, EXT-226, EXT-227, EXT-228, EXT-229, EXT-230, EXT-231, EXT-232, EXT-233, EXT-234, EXT-235, EXT-236, EXT-237, EXT-240, CASE-009, CASE-010, CASE-011, CASE-012
- **S08** (v6, 27): CASE-013, CASE-014, CASE-015, CASE-016, CASE-017, CASE-018, CASE-019, CASE-020, CASE-021, CASE-022, CASE-023, CASE-024, CASE-025, CASE-026, CASE-027, CASE-028, CASE-029, CASE-030, CASE-031, CASE-032, CASE-033, CASE-034, CASE-035, CASE-036, CASE-037, CASE-038, CASE-039
- **S09** (v6, 27): CASE-040, CASE-041, CASE-043, CASE-045, CASE-046, CASE-047, CASE-048, case_001, case_002, case_003, case_004, case_005, case_006, case_007, case_008, case_009, case_010, case_012, case_013, case_014, case_015, case_016, case_017, case_018, case_019, case_022, case_023
- **S10** (v6, 27): case_024, case_025, case_026, case_027, case_028, case_029, case_030, case_031, case_032, case_033, case_034, case_035, case_036, case_037, case_038, case_039, case_040, case_041, case_042, case_043, case_044, case_045, case_046, case_047, case_048, case_049, case_050
- **S11** (candidate, 27): LIB-P_100, LIB-catalyst_failure, LIB-P_001, LIB-P_003, LIB-misfire, LIB-P_005, LIB-cold_start_enrichment, LIB-fuel_delivery_lean, LIB-high_nox_timing_advance, LIB-late_ignition_timing, LIB-maf_under, LIB-o2_lazy, LIB-MECH_002, LIB-MECH_003, LIB-MECH_005, LIB-MECH_006, LIB-ECU_002, LIB-ECU_003, LIB-ECU_004, LIB-ECU_005, LIB-ECU_006, LIB-REAL_006, LIB-SMOKE_001, LIB-CHEM_001, LIB-CHEM_002, LIB-CHEM_003, LIB-POISON_Si
- **S12** (candidate, 27): LIB-POISON_P, LIB-POISON_S, LIB-POISON_Pb, LIB-TVP_001, LIB-TVP_002, LIB-TVP_003, case_011, case_020, case_021, EXT-239, CASE-042, CASE-044, CASE-049, CASE-050, VOL4-E01, VOL4-E02, VOL4-E03, VOL4-E04, VOL4-E05, VOL4-E07, VOL4-E08, VOL4-E09, VOL4-E10, VOL4-E11, VOL4-E12, VOL4-E13, VOL4-E14
- **S13** (candidate, 27): VOL4-E15, VOL4-E16, VOL4-E17, VOL4-E18, VOL4-E19, VOL4-E21, VOL4-E22, VOL4-E23, VOL4-E24, VOL4-E25, VOL4-E26, VOL4-E27, VOL4-E28, VOL4-E29, VOL4-E30, VOL4-P1, VOL4-P2, VOL4-P3, VOL4-P4, VOL4-P5, VOL4-P6, VOL4-P7, VOL3-1.1, VOL3-1.2, VOL3-1.3, VOL3-2.1, VOL3-2.2
- **S14** (candidate, 27): VOL3-3.1, VOL3-3.2, VOL3-3.3, VOL3-4.1, GAS-NORM-001, GAS-RICH-001, GAS-LEAN-001, GAS-IMIS-001, GAS-RMIS-001, GAS-EAL-001, GAS-WPR-001, GAS-WVS-001, GAS-FC-001, GAS-TR-001, GAS-O2H-001, GAS-POA-001, GAS-VAC-001, GAS-EVAP-001, GAS-IOX-001, GAS-VVT-001, GAS-LMIS-001, GAS-O2L-001, GAS-WVT-001, GAS-CNL-001, GAS-COV-001, GAS-ESC-001, GAS-ESO-001
- **S15** (candidate, 27): GAS-GIV-001, GAS-HPF-001, VOL8-1, VOL8-4, NS-A01, NS-A02, NS-A03, NS-A04, NS-A05, NS-A06, NS-A07, NS-A08, NS-A09, NS-A10, NS-B01, NS-B02, NS-B03, NS-B04, NS-B05, NS-B06, NS-B07, NS-B08, NS-B09, NS-B10, NS-C01, NS-C02, NS-C03
- **S16** (candidate, 27): NS-C04, NS-C05, NS-C06, NS-C07, NS-C08, NS-C09, NS-C10, NS-D01, NS-D02, NS-D03, NS-D04, NS-D05, NS-D06, NS-D07, NS-D08, NS-D09, NS-D10, NS-D11, NS-D12, NS-D13, NS-D14, NS-D15, NS-D16, NS-D17, NS-D18, NS-D19, NS-D20
- **S17** (candidate, 27): FF-01, FF-02, FF-03, FF-04, FF-05, FF-06, FF-07, FF-08, FF-09, FF-10, FF-11, FF-12, FF-13, FF-14, FF-15, FF-16, FF-17, FF-18, FF-20, FF-22, FF-23, FF-24, FF-25, FF-26, FF-27, FF-28, FF-29
- **S18** (candidate, 26): FF-30, FF-31, FF-32, FF-33, FF-34, FF-36, FF-37, FF-38, FF-39, FF-40, FF-41, FF-42, FF-43, FF-45, FF-APP1, FF-APP2, FF-APP3, GDM-1, GDM-2, GDM-3, GDM-4, GDM-5, GDM-6, GDM-7, GDM-8, FFDS-1

## (f) Sources and trust

Trust classes: `primary-cited` (the document cites an outside primary source we can check) and `own-wiki-derived`
(written from our own wiki or site, or uncited assistant text; circular as evidence). Counts are from a script scan on
2026-12-15 (URLs, a works-cited list, mentions of our labs or wiki). A primary-cited research report is still
assistant-written: its citations are unverified until T-AUD-937 checks the one a case relies on.

Paths: `library/` is `D:/4DLab/library/`; `casesextra/` is `D:/4DLab/ARCHIVE/2026-06-06_v2restructure/casesextra/`.

| source | trust | evidence (scan) | cases: in v6 / dropped / candidates |
|---|---|---|---|
| `library/cases/cases_petrol.html` (6 byte-identical copies elsewhere on D:) | primary-cited | 41 URLs (automotivetestsolutions, wikipedia, x-engineer, bridgeanalyzers, lambdapower); 7 own-lab mentions | 45 cards: 11 / 1 / 33 |
| `casesextra/cases_library.html` | own-wiki-derived | 0 URLs | 12 cards, all also in `cases_petrol.html` (mapped there) |
| `casesextra/cases_library_v2.html` | own-wiki-derived | 0 URLs | 19 cards: 15 also in `cases_petrol.html`; 4 `DIESEL_*` dropped |
| `casesextra/Vol1.md` | primary-cited | 66 URLs, works-cited list; 10 own-lab mentions (written to our 5-tier brief) | 30 (N-001..N-030): 29 / 1 / 0 (v6 `EXP-N*`) |
| `casesextra/Vol2.md` | primary-cited | 45 URLs, works-cited list | thresholds and rule lists, no case |
| `casesextra/Vol3.md` | primary-cited | 42 URLs, works-cited list | 9 generic cases: 0 / 0 / 9 |
| `casesextra/Vol4.md` | primary-cited | 60 URLs, works-cited list; 9 own-lab mentions | 30 era cases + 7 gas profiles: 0 / 2 / 35 (10 `basic`) |
| `casesextra/Vol5.md` | - | **absent** from the folder (R5 says Vol1-8) | - |
| `casesextra/Vol6.md` | primary-cited | 21 URLs, works-cited list | era classification of v6 ids (`EXP-N*`, `CASE-0*`), no new case; evidence for the vehicle-era scope |
| `casesextra/Vol7.md` | primary-cited | 28 URLs, works-cited list | 25 two-speed idle profiles (`GAS-*`): 0 / 0 / 25 |
| `casesextra/Vol8.md` | primary-cited | 46 URLs, works-cited list | 4 proposed entries: 0 / 2 / 2 |
| `casesextra/additionalcases.cvs` | own-wiki-derived | 0 URLs; `Source` column says `real_world` with no reference | 40 rows (EXT-201..240): 38 / 1 / 1 |
| `casesextra/additionalcases1.md` | own-wiki-derived | bracket markers `[1]`..`[9]` with no reference list; 0 URLs | 50 (CASE-001..050): 38 / 8 / 4 |
| `casesextra/additionalnewcases.md` (outside the R5 glob; the source of v6 `case_0*`) | own-wiki-derived | 0 URLs | 50: 47 / 0 / 3 |
| `library/cases/NonStartCases.md` | own-wiki-derived | 0 URLs; uncited assistant text | 50 non-start cases: 0 / 0 / 50 (20 `basic`) |
| `library/cases/FFFT$06.md` | primary-cited | 31 URLs | 45 cases + 3 app cases: 0 / 4 / 44 |
| `library/cases/Gas Lab  DTC Code Matching (1).md` | primary-cited | 120 URLs; 10 own-lab mentions (keyed to GASLab sections) | 8 generic profiles: 0 / 0 / 8 |
| `library/cases/Advanced Diagnostic Correlation ... Without Diagnostic Trouble Codes.md` | primary-cited | 18 URLs | 6 cases, the same as `Vol3.md` 1.1-3.3 (mapped there) |
| `library/cases/FF+$06DS.md` | own-wiki-derived | 0 URLs | 1 case study: 0 / 0 / 1 |
| `library/cases/DTCcase2.md` | own-wiki-derived | 0 URLs | 1 app case, the same as `FFFT$06.md` app case 3 (mapped there) |
| `library/cases/casesDTC.md` | own-wiki-derived | its first line: "analyzed the fault signatures from the wiki" | 28 fault-to-DTC mappings; reference, no case |
| `library/cases/DTCcases1.md`, `DTCadd.md`, `DTClab.md` | own-wiki-derived | 0 URLs | DTC lists and lab design; no case |
| `library/cases/master_freeze_frame_guide.md`, `master_perception_guide.md` | own-wiki-derived | 8 own-lab mentions each | guides; no case |
| `library/cases/{fuel-trim,general-diagnostics,ignition-timing,misfires,oxygen-sensors,vacuum-systems}/` (42 md, 6 of them `_INDEX.md`) | primary-cited | copies of outside workshop articles (for example Ross-Tech, Eastern Manufacturing, Tom Denton) | articles, no case card; usable as the primary second source that a FIX of an own-wiki-derived case needs |
| `casesextra/Test Suite Viability Assessment Report.md`, `testsuitereasoning.md` | context | 78 URLs and 21 own-lab mentions / 0 URLs | reports about an older suite; no case; read by T-AUD-937 for prior viability reasoning |

Not mapped (outside the R5 list, recorded so that T-AUD-937 can widen the scan on purpose): `casesextra/10masterDS.md`,
`ADDcasesforcvs.md`, `cases2.md`, `casesextra.md`, `diagnoseecu.md`, `diagnosingecu fault.md`, `testcases.md`,
`testcases2.md`, `tzestscript.md`, `case-01-LTFT-trim-threshold.md`, `cases_petrol_era_v1.csv`,
`cases_library_research.html`, `db1_extraction.txt`, `additionalnewcases50_validation.md`.

Totals: 215 candidate additions, 23 dropped. v6 (274) plus candidates (215) give 489 cases in 18 slices.

### Candidate additions

Cases and case cards on the R5 sources that are not already in v6. "In v6" means the same id (`_` → `-`) with the
same fault, or a v6 row imported from the same document. The proposed id is a working id for T-AUD-937, not a final
v7 id. `overlap` names the nearest v6 case by fault (`none` when there is none). `scope` flags a scope rule that
T-AUD-937 must apply: `basic` (vehicle era 2010-2020, outside the full 1990-2010 scope).

| proposed id | source | fault | overlap | scope |
|---|---|---|---|---|
| LIB-P_100 | `library/cases/cases_petrol.html` | Healthy Engine | CSV-001 | - |
| LIB-catalyst_failure | `library/cases/cases_petrol.html` | Catalytic Converter Efficiency Failure | PDF-HI-006 | - |
| LIB-P_001 | `library/cases/cases_petrol.html` | Intake Vacuum Leak | CSV-016 | - |
| LIB-P_003 | `library/cases/cases_petrol.html` | Exhaust Leak (False Lean) | CSV-095 | - |
| LIB-misfire | `library/cases/cases_petrol.html` | Engine Misfire | CSV-022 | - |
| LIB-P_005 | `library/cases/cases_petrol.html` | System Running Rich | PDF-4G-03 | - |
| LIB-cold_start_enrichment | `library/cases/cases_petrol.html` | Cold Start Enrichment (ECT Sensor Fault) | REAL-003 | - |
| LIB-fuel_delivery_lean | `library/cases/cases_petrol.html` | Fuel Delivery Problem (True Lean) | CSV-111 | - |
| LIB-high_nox_timing_advance | `library/cases/cases_petrol.html` | Excessively Advanced Ignition Timing | EXT-210 | - |
| LIB-late_ignition_timing | `library/cases/cases_petrol.html` | Ignition Timing Issues (Retard) | case_036 | - |
| LIB-maf_under | `library/cases/cases_petrol.html` | MAF Sensor Under-Reading | EXP-N009 | - |
| LIB-o2_lazy | `library/cases/cases_petrol.html` | O₂ Sensor Sluggish or Failed | CSV-025 | - |
| LIB-MECH_002 | `library/cases/cases_petrol.html` | Burnt / Leaking Valves | none | - |
| LIB-MECH_003 | `library/cases/cases_petrol.html` | Head Gasket Failure (Coolant Burning) | MECH-002 | - |
| LIB-MECH_005 | `library/cases/cases_petrol.html` | EGR Valve Stuck Open | REAL-004 | - |
| LIB-MECH_006 | `library/cases/cases_petrol.html` | Clogged Catalyst / Exhaust Backpressure | EXT-207 | - |
| LIB-ECU_002 | `library/cases/cases_petrol.html` | ECU Logic Inversion — False Rich | CSV-123 | - |
| LIB-ECU_003 | `library/cases/cases_petrol.html` | Internal 5V Reference Voltage Drift | ECU-002 | - |
| LIB-ECU_004 | `library/cases/cases_petrol.html` | Injector Driver Hardware Failure | ECU-003 | - |
| LIB-ECU_005 | `library/cases/cases_petrol.html` | Reference Ground Offset / Lift | EXP-N005 | - |
| LIB-ECU_006 | `library/cases/cases_petrol.html` | Memory / Checksum / Firmware Error | CSV-072 | - |
| LIB-REAL_006 | `library/cases/cases_petrol.html` | Secondary Air Injection (SAI) System Fault | EXT-239 | - |
| LIB-SMOKE_001 | `library/cases/cases_petrol.html` | Grey Smoke — Sub-cases & Differential | MECH-001 | - |
| LIB-CHEM_001 | `library/cases/cases_petrol.html` | CO + CO₂ Sum Rule — Exhaust Dilution Detector | CASE-041 | - |
| LIB-CHEM_002 | `library/cases/cases_petrol.html` | No-Spark / No-Combustion Chemistry Pattern | REAL-001 | - |
| LIB-CHEM_003 | `library/cases/cases_petrol.html` | CO and O₂ Both Elevated — Three Causes | none | - |
| LIB-POISON_Si | `library/cases/cases_petrol.html` | Silicon (Si) — RTV Sealant / Coolant | EXP-N002 | - |
| LIB-POISON_P | `library/cases/cases_petrol.html` | Phosphorus / Zinc (P/Zn) — Engine Oil (ZDDP) | none | - |
| LIB-POISON_S | `library/cases/cases_petrol.html` | Sulphur (S) — Fuel Quality | none | - |
| LIB-POISON_Pb | `library/cases/cases_petrol.html` | Lead (Pb) — Immediate & Permanent Destruction | CASE-010 | - |
| LIB-TVP_001 | `library/cases/cases_petrol.html` | Scanner Update Rate vs. ECU Internal Polling Rate | none | - |
| LIB-TVP_002 | `library/cases/cases_petrol.html` | ECU Limp-Home Memory Mode — Ignoring Sensors | none | - |
| LIB-TVP_003 | `library/cases/cases_petrol.html` | OBD Mode $06 — O₂ Sensor Performance Monitor | none | - |
| case_011 | `ARCHIVE/.../casesextra/additionalnewcases.md` | Garbage DTC string (invalid input) | none | - |
| case_020 | `ARCHIVE/.../casesextra/additionalnewcases.md` | Rationality check: impossible MAP at 999 kPa | none | - |
| case_021 | `ARCHIVE/.../casesextra/additionalnewcases.md` | ECT = 999 °C (obviously wrong) | none | - |
| EXT-239 | `ARCHIVE/.../casesextra/additionalcases.cvs` | SAI valve stuck open on a warm engine (P0411); the row has no 2500 RPM columns | none | - |
| CASE-042 | `ARCHIVE/.../casesextra/additionalcases1.md` | Analyser sentinel: blocked water trap (CO2 static 15.5 %) | CASE-046 | - |
| CASE-044 | `ARCHIVE/.../casesextra/additionalcases1.md` | Analyser sentinel: HC hang-up, oil in probe (HC above 500 in air) | CASE-047 | - |
| CASE-049 | `ARCHIVE/.../casesextra/additionalcases1.md` | Analyser sentinel: invalid fuel context (gas sum 18.0 %) | CASE-046 | - |
| CASE-050 | `ARCHIVE/.../casesextra/additionalcases1.md` | Analyser sentinel: sample pump failure (0 on all gases) | CASE-047 | - |
| VOL4-E01 | `ARCHIVE/.../casesextra/Vol4.md` | GM Passlock I/II Sensor Failure | none | - |
| VOL4-E02 | `ARCHIVE/.../casesextra/Vol4.md` | Ford PATS Transceiver Ring Failure (Type A/B) | none | - |
| VOL4-E03 | `ARCHIVE/.../casesextra/Vol4.md` | Crankshaft Position (CKP) Sensor Thermal Failure (Variable Reluctance) | none | - |
| VOL4-E04 | `ARCHIVE/.../casesextra/Vol4.md` | Honda PGM-FI Main Relay Cracked Solder Joints | none | - |
| VOL4-E05 | `ARCHIVE/.../casesextra/Vol4.md` | Ford TFI Ignition Distributor PIP Sensor Failure | none | - |
| VOL4-E07 | `ARCHIVE/.../casesextra/Vol4.md` | Fuel Pump Failure (Total Pressure Loss) | none | - |
| VOL4-E08 | `ARCHIVE/.../casesextra/Vol4.md` | Toyota Distributor NE/G Signal Pickup Coil Failure | none | - |
| VOL4-E09 | `ARCHIVE/.../casesextra/Vol4.md` | Mass Air Flow (MAF) Sensor Signal Short to Ground | none | - |
| VOL4-E10 | `ARCHIVE/.../casesextra/Vol4.md` | Fuel Pressure Regulator Diaphragm Rupture | none | - |
| VOL4-E11 | `ARCHIVE/.../casesextra/Vol4.md` | GM Passkey III / Transponder Key Recognition Failure | none | - |
| VOL4-E12 | `ARCHIVE/.../casesextra/Vol4.md` | Ford Fuel Pump Driver Module (FPDM) Corrosion Failure | none | - |
| VOL4-E13 | `ARCHIVE/.../casesextra/Vol4.md` | Mazda PCV Hose Collapse (Massive Unmetered Vacuum Leak) | none | - |
| VOL4-E14 | `ARCHIVE/.../casesextra/Vol4.md` | Chrysler Totally Integrated Power Module (TIPM) Internal Relay Failure | none | - |
| VOL4-E15 | `ARCHIVE/.../casesextra/Vol4.md` | Volvo Electronic Throttle Module (ETM) Magneti-Marelli Failure | none | - |
| VOL4-E16 | `ARCHIVE/.../casesextra/Vol4.md` | BMW Direct-Injection High-Pressure Fuel Pump (HPFP) Failure (N54 Engine) | none | - |
| VOL4-E17 | `ARCHIVE/.../casesextra/Vol4.md` | Nissan Crankshaft Position (CKP) / Camshaft Position (CMP) Sensor Solder Defect | none | - |
| VOL4-E18 | `ARCHIVE/.../casesextra/Vol4.md` | BMW Valvetronic Relay Failure | none | - |
| VOL4-E19 | `ARCHIVE/.../casesextra/Vol4.md` | VW/Audi 2.0T TSI Timing Chain Jump | none | - |
| VOL4-E21 | `ARCHIVE/.../casesextra/Vol4.md` | Ford F-150 Underhood Fuse 27 Burnout | none | basic |
| VOL4-E22 | `ARCHIVE/.../casesextra/Vol4.md` | GM Direct-Injection High-Resistance Injector Short Circuit | none | basic |
| VOL4-E23 | `ARCHIVE/.../casesextra/Vol4.md` | VW/Audi 2.0T TSI Intake Valve Carbon Plugging | none | basic |
| VOL4-E24 | `ARCHIVE/.../casesextra/Vol4.md` | GM GDI Fuel Rail Pressure (FRP) Sensor Voltage Drift | none | basic |
| VOL4-E25 | `ARCHIVE/.../casesextra/Vol4.md` | Nissan GDI HPFP Spill Valve Solenoid Open Circuit | none | basic |
| VOL4-E26 | `ARCHIVE/.../casesextra/Vol4.md` | Hyundai/Kia Theta II Crankshaft Position Sensor (CKP) Internal Short | none | basic |
| VOL4-E27 | `ARCHIVE/.../casesextra/Vol4.md` | GM Electronic Throttle Body TPS Sensor Correlation Mismatch | none | basic |
| VOL4-E28 | `ARCHIVE/.../casesextra/Vol4.md` | BMW Valvetronic Eccentric Shaft Sensor Connector Oil Intrusion | none | basic |
| VOL4-E29 | `ARCHIVE/.../casesextra/Vol4.md` | Mazda SkyActiv GDI Evaporative Purge Solenoid Stuck Open | none | basic |
| VOL4-E30 | `ARCHIVE/.../casesextra/Vol4.md` | Ford EcoBoost Turbocharger Bypass / Diverter Valve Diaphragm Rupture | none | basic |
| VOL4-P1 | `ARCHIVE/.../casesextra/Vol4.md` | Gas profile: Rich Mixture (Excess Fuel) | none | - |
| VOL4-P2 | `ARCHIVE/.../casesextra/Vol4.md` | Gas profile: Lean Mixture - Vacuum Leak Profile | none | - |
| VOL4-P3 | `ARCHIVE/.../casesextra/Vol4.md` | Gas profile: Lean Mixture - Fuel Starvation Profile | none | - |
| VOL4-P4 | `ARCHIVE/.../casesextra/Vol4.md` | Gas profile: Combustion Quality Failure (Misfire) | none | - |
| VOL4-P5 | `ARCHIVE/.../casesextra/Vol4.md` | Gas profile: Catalyst Efficiency Failure | none | - |
| VOL4-P6 | `ARCHIVE/.../casesextra/Vol4.md` | Gas profile: Mechanical Fault / Oil Burning (POA Signature) | none | - |
| VOL4-P7 | `ARCHIVE/.../casesextra/Vol4.md` | Gas profile: Forced Induction Malfunction (Turbo/Supercharger) | none | - |
| VOL3-1.1 | `ARCHIVE/.../casesextra/Vol3.md` | Generic profile: The Intake Vacuum Leak (Unmetered Air) | none | - |
| VOL3-1.2 | `ARCHIVE/.../casesextra/Vol3.md` | Generic profile: Fuel Delivery Deficiencies (Pump and Filter) | none | - |
| VOL3-1.3 | `ARCHIVE/.../casesextra/Vol3.md` | Generic profile: Mass Air Flow Sensor Skew and Contamination | none | - |
| VOL3-2.1 | `ARCHIVE/.../casesextra/Vol3.md` | Generic profile: Secondary Ignition Breakdown | none | - |
| VOL3-2.2 | `ARCHIVE/.../casesextra/Vol3.md` | Generic profile: Timing Advance and Combustion Burn Rates | none | - |
| VOL3-3.1 | `ARCHIVE/.../casesextra/Vol3.md` | Generic profile: The Restricted Exhaust System (Clogged Catalyst) | none | - |
| VOL3-3.2 | `ARCHIVE/.../casesextra/Vol3.md` | Generic profile: Catalytic Converter Inefficiency | none | - |
| VOL3-3.3 | `ARCHIVE/.../casesextra/Vol3.md` | Generic profile: EGR Valve Sticking (Flow Malfunctions) | none | - |
| VOL3-4.1 | `ARCHIVE/.../casesextra/Vol3.md` | Generic profile: Dirty Throttle Plate and IAC Issues | none | - |
| GAS-NORM-001 | `ARCHIVE/.../casesextra/Vol7.md` | Healthy two-speed idle baseline | CSV-001 | - |
| GAS-RICH-001 | `ARCHIVE/.../casesextra/Vol7.md` | Rich mixture, persists at 2500 | PDF-4G-03 | - |
| GAS-LEAN-001 | `ARCHIVE/.../casesextra/Vol7.md` | Lean (vacuum leak), clears at 2500 | CSV-109 | - |
| GAS-IMIS-001 | `ARCHIVE/.../casesextra/Vol7.md` | Ignition misfire, persists at 2500 | CSV-022 | - |
| GAS-RMIS-001 | `ARCHIVE/.../casesextra/Vol7.md` | Rich misfire | PDF-4G-02 | - |
| GAS-EAL-001 | `ARCHIVE/.../casesextra/Vol7.md` | Exhaust air leak, corrects at 2500 | CSV-095 | - |
| GAS-WPR-001 | `ARCHIVE/.../casesextra/Vol7.md` | Worn piston rings, oil at high speed | MECH-001 | - |
| GAS-WVS-001 | `ARCHIVE/.../casesextra/Vol7.md` | Worn valve stem seals, clears at 2500 | CSV-117 | - |
| GAS-FC-001 | `ARCHIVE/.../casesextra/Vol7.md` | Flat camshaft / restricted valve lift | none | - |
| GAS-TR-001 | `ARCHIVE/.../casesextra/Vol7.md` | Timing retarded, low NOx | CSV-115 | - |
| GAS-O2H-001 | `ARCHIVE/.../casesextra/Vol7.md` | Upstream O2 biased high, PCM over-enriches | CSV-123 | - |
| GAS-POA-001 | `ARCHIVE/.../casesextra/Vol7.md` | POA raw-fuel catch-all | none | - |
| GAS-VAC-001 | `ARCHIVE/.../casesextra/Vol7.md` | Vacuum leak, diluted at 2500 | CSV-110 | - |
| GAS-EVAP-001 | `ARCHIVE/.../casesextra/Vol7.md` | EVAP purge opens at high idle | EXT-206 | - |
| GAS-IOX-001 | `ARCHIVE/.../casesextra/Vol7.md` | Incomplete oxidation at idle, clears at 2500 | none | - |
| GAS-VVT-001 | `ARCHIVE/.../casesextra/Vol7.md` | VVT stuck, NOx spikes at 2500 | EXT-210 | - |
| GAS-LMIS-001 | `ARCHIVE/.../casesextra/Vol7.md` | Lean misfire, clears at 2500 | PDF-HI-002 | - |
| GAS-O2L-001 | `ARCHIVE/.../casesextra/Vol7.md` | Upstream O2 biased low, PCM leans out | CSV-041 | - |
| GAS-WVT-001 | `ARCHIVE/.../casesextra/Vol7.md` | Jumped timing chain | MECH-004 | - |
| GAS-CNL-001 | `ARCHIVE/.../casesextra/Vol7.md` | Catalyst not lighting off at idle | CASE-026 | - |
| GAS-COV-001 | `ARCHIVE/.../casesextra/Vol7.md` | Catalyst overwhelmed at 2500 | REAL-005 | - |
| GAS-ESC-001 | `ARCHIVE/.../casesextra/Vol7.md` | EGR stuck closed, NOx at 2500 | none | - |
| GAS-ESO-001 | `ARCHIVE/.../casesextra/Vol7.md` | EGR stuck open, stabilises at 2500 | CSV-113 | - |
| GAS-GIV-001 | `ARCHIVE/.../casesextra/Vol7.md` | GDI intake-valve carbon | CASE-033 | - |
| GAS-HPF-001 | `ARCHIVE/.../casesextra/Vol7.md` | GDI HPFP fuel into crankcase | CASE-031 | - |
| VOL8-1 | `ARCHIVE/.../casesextra/Vol8.md` | GDI intake valve carbonisation | CASE-033 | - |
| VOL8-4 | `ARCHIVE/.../casesextra/Vol8.md` | PCM thermal and ground-reference faults | EXP-N005 | - |
| NS-A01 | `library/cases/NonStartCases.md` | Non-start: Crankshaft Position Sensor (CKP) Failure | none | - |
| NS-A02 | `library/cases/NonStartCases.md` | Non-start: Camshaft Position Sensor (CMP) Failure | none | - |
| NS-A03 | `library/cases/NonStartCases.md` | Non-start: Ignition Coil Failure (Distributor-based systems) | none | - |
| NS-A04 | `library/cases/NonStartCases.md` | Non-start: Fuel Pump Electrical Circuit Fault | none | - |
| NS-A05 | `library/cases/NonStartCases.md` | Non-start: Main Relay / ECM Power Supply Relay Failure | none | - |
| NS-A06 | `library/cases/NonStartCases.md` | Non-start: Fuel Injector Circuit Fault (All injectors disabled) | none | - |
| NS-A07 | `library/cases/NonStartCases.md` | Non-start: Ignition Control Module (ICM) Failure | none | - |
| NS-A08 | `library/cases/NonStartCases.md` | Non-start: Engine Control Module (ECM) Internal Failure | none | - |
| NS-A09 | `library/cases/NonStartCases.md` | Non-start: Mass Air Flow (MAF) Sensor Signal Too High/Low | none | - |
| NS-A10 | `library/cases/NonStartCases.md` | Non-start: Engine Mechanical Failure (Timing Belt/Chain) | none | - |
| NS-B01 | `library/cases/NonStartCases.md` | Non-start: Immobilizer System Fault (Key/Transponder) | none | - |
| NS-B02 | `library/cases/NonStartCases.md` | Non-start: Fuel Pump Driver Module (FPDM) Failure | none | - |
| NS-B03 | `library/cases/NonStartCases.md` | Non-start: Battery Voltage Too Low (P0562) | none | - |
| NS-B04 | `library/cases/NonStartCases.md` | Non-start: CAN Bus Communication Failure | none | - |
| NS-B05 | `library/cases/NonStartCases.md` | Non-start: Throttle Actuator Control (TAC) System Failure | none | - |
| NS-B06 | `library/cases/NonStartCases.md` | Non-start: Accelerator Pedal Position (APP) Sensor Failure | none | - |
| NS-B07 | `library/cases/NonStartCases.md` | Non-start: Fuel Pump Electrical Circuit (P0230-P0232) | none | - |
| NS-B08 | `library/cases/NonStartCases.md` | Non-start: Throttle Actuator Control (TAC) System Failure (P2101) | none | - |
| NS-B09 | `library/cases/NonStartCases.md` | Non-start: Engine Mechanical Failure (Timing Belt/Chain) | none | - |
| NS-B10 | `library/cases/NonStartCases.md` | Non-start: Ignition Key Not Programmed (P0633) | none | - |
| NS-C01 | `library/cases/NonStartCases.md` | Non-start: High-Pressure Fuel Pump (HPFP) Failure (GDI engines) | none | basic |
| NS-C02 | `library/cases/NonStartCases.md` | Non-start: Camshaft Position (CMP) Sensor Signal Implausible | none | basic |
| NS-C03 | `library/cases/NonStartCases.md` | Non-start: Variable Valve Timing (VVT) Solenoid Failure | none | basic |
| NS-C04 | `library/cases/NonStartCases.md` | Non-start: Crankshaft Position (CKP) Sensor Performance | none | basic |
| NS-C05 | `library/cases/NonStartCases.md` | Non-start: Throttle Body/Accelerator Pedal Correlation Fault | none | basic |
| NS-C06 | `library/cases/NonStartCases.md` | Non-start: Battery Voltage Too High (P0563) | none | basic |
| NS-C07 | `library/cases/NonStartCases.md` | Non-start: ECM Internal Failure (Checksum Error) | none | basic |
| NS-C08 | `library/cases/NonStartCases.md` | Non-start: Throttle Actuator Control (TAC) System Failure (P2101) | none | basic |
| NS-C09 | `library/cases/NonStartCases.md` | Non-start: Fuel Pump Electrical Circuit (P0230-P0232) | none | basic |
| NS-C10 | `library/cases/NonStartCases.md` | Non-start: Engine Mechanical Failure (Timing Belt/Chain) | none | basic |
| NS-D01 | `library/cases/NonStartCases.md` | Non-start: Failed Ignition Control Module (ICM) / Igniter Circuit | none | - |
| NS-D02 | `library/cases/NonStartCases.md` | Non-start: Blown Main EFI Relay (Total Power Loss to ECM) | none | - |
| NS-D03 | `library/cases/NonStartCases.md` | Non-start: Failed Distributor Pick-up Coil / Crank Sensor | none | - |
| NS-D04 | `library/cases/NonStartCases.md` | Non-start: Massively Flooded Engine (Leaking Cold Start Injector) | none | - |
| NS-D05 | `library/cases/NonStartCases.md` | Non-start: Failed Mechanical Fuel Pump (No Fuel Rail Pressure) | none | - |
| NS-D06 | `library/cases/NonStartCases.md` | Non-start: Antitheft Key Transponder Mismatch (Immobilizer Lockout) | none | - |
| NS-D07 | `library/cases/NonStartCases.md` | Non-start: Electronic Throttle Body (TAC) Stuck Closed | none | - |
| NS-D08 | `library/cases/NonStartCases.md` | Non-start: Massively Clogged Catalytic Converter (Meltdown Blockage) | none | - |
| NS-D09 | `library/cases/NonStartCases.md` | Non-start: Dead Crankshaft Position Sensor (Thermal Open Circuit) | none | - |
| NS-D10 | `library/cases/NonStartCases.md` | Non-start: Failed Fuel Pressure Regulator Diaphragm (Engine Hydro-locked/Flooded) | none | - |
| NS-D11 | `library/cases/NonStartCases.md` | Non-start: High-Pressure Fuel Pump (HPFP) Mechanical Internal Seizure | none | basic |
| NS-D12 | `library/cases/NonStartCases.md` | Non-start: Smart Battery Sensor (IBS) Failure / Volumetric Low Voltage Drop | none | basic |
| NS-D13 | `library/cases/NonStartCases.md` | Non-start: Variable Camshaft Phaser (VVT) Structural Chain Jump | none | basic |
| NS-D14 | `library/cases/NonStartCases.md` | Non-start: GDI Fuel Injector Short Circuit to Ground (Bank Shut-off) | none | basic |
| NS-D15 | `library/cases/NonStartCases.md` | Non-start: Low Cylindrical Compression (Worn Rings/Valves Tracked via Mode $06) | none | basic |
| NS-D16 | `library/cases/NonStartCases.md` | Non-start: Electronic Throttle Body Intermittent Internal Micro-Short | none | basic |
| NS-D17 | `library/cases/NonStartCases.md` | Non-start: Severe EVAP Purge Valve Liquid Fuel Flooding (Stuck Open) | none | basic |
| NS-D18 | `library/cases/NonStartCases.md` | Non-start: GDI Fuel Rail Pressure Sensor Shorted to VCC (Over-Reporting Drift) | none | basic |
| NS-D19 | `library/cases/NonStartCases.md` | Non-start: Electronic Wastegate Actuator (EWG) Locked Open / Jammed | none | basic |
| NS-D20 | `library/cases/NonStartCases.md` | Non-start: Mass Air Flow (MAF) Sensor Internal Signal Frequency Lock | none | basic |
| FF-01 | `library/cases/FFFT$06.md` | Intake Manifold Gasket Leak (Vacuum Leak) | none | - |
| FF-02 | `library/cases/FFFT$06.md` | Post-Fix Cleared State (Uncleared ECM Memory) | none | - |
| FF-03 | `library/cases/FFFT$06.md` | Degraded Fuel Pump (Volume/Pressure Starvation) | none | - |
| FF-04 | `library/cases/FFFT$06.md` | Leaking EVAP Purge Valve (Stuck Open) | none | - |
| FF-05 | `library/cases/FFFT$06.md` | Ruptured Fuel Pressure Regulator (FPR) Diaphragm | none | - |
| FF-06 | `library/cases/FFFT$06.md` | Contaminated / Over-Oiled MAF Sensor | none | - |
| FF-07 | `library/cases/FFFT$06.md` | Clogged Fuel Filter / Restricted Main Supply Line | none | - |
| FF-08 | `library/cases/FFFT$06.md` | Lazy/Deteriorating Upstream Oxygen Sensor | none | - |
| FF-09 | `library/cases/FFFT$06.md` | Single Sticky/Leaking Fuel Injector | none | - |
| FF-10 | `library/cases/FFFT$06.md` | Intermittent Exhaust Manifold Crack (Upstream of O2) | none | - |
| FF-11 | `library/cases/FFFT$06.md` | Single-Bank Vacuum Leak (e.g., Upper Intake Plenum Gasket on Bank 1) | none | - |
| FF-12 | `library/cases/FFFT$06.md` | Restricted Exhaust Catalytic Converter / High Exhaust Backpressure | none | - |
| FF-13 | `library/cases/FFFT$06.md` | Exhaust Leak Directly Post-O2 Sensor (Fresh Air Intrusion) | none | - |
| FF-14 | `library/cases/FFFT$06.md` | Degraded Positive Crankcase Ventilation (PCV) Valve (Stuck Open) | none | - |
| FF-15 | `library/cases/FFFT$06.md` | Leaking Cold Start / Tenth Injector (Vintage Electronic Fuel Injection) | none | - |
| FF-16 | `library/cases/FFFT$06.md` | Intermittent Electrical Ground Offset on O2 Sensor Circuit | none | - |
| FF-17 | `library/cases/FFFT$06.md` | Biased Intake Air Temperature (IAT) Sensor (Reporting Falsely Cold) | none | - |
| FF-18 | `library/cases/FFFT$06.md` | Asymmetric Variable Valve Timing (VVT/VANOS) Solenoid Jam | none | - |
| FF-20 | `library/cases/FFFT$06.md` | Missing Or Dislodged Engine Oil Fill Cap | none | - |
| FF-22 | `library/cases/FFFT$06.md` | Heat-Soak / Thermal Component Failure (e.g., Failing Fuel Injector Coil) | none | - |
| FF-23 | `library/cases/FFFT$06.md` | Highway-Only Air-Flow Fault (e.g., Cracked Air Intake Accordion Boot) | none | - |
| FF-24 | `library/cases/FFFT$06.md` | Intermittent Mechanical Over-Fueling (e.g., Sticky EVAP Purge Valve) | none | - |
| FF-25 | `library/cases/FFFT$06.md` | False Code Trigger (e.g., Misfire due to Sudden Deep Puddle Splash) | none | - |
| FF-26 | `library/cases/FFFT$06.md` | Catalyst Micro-Degradation (Early-Stage Converter Failure) | none | - |
| FF-27 | `library/cases/FFFT$06.md` | Incipient Cylinder 3 Coil-On-Plug Failure (Intermittent Misfire) | none | - |
| FF-28 | `library/cases/FFFT$06.md` | Evaporative System Micro-Leak (0.020" Pinprick Leak) | none | - |
| FF-29 | `library/cases/FFFT$06.md` | Lazy Oxygen Sensor Heater Circuit (Bank 1, Sensor 1) | none | - |
| FF-30 | `library/cases/FFFT$06.md` | Variable Valve Timing (VVT) Phaser Over-Slow Response | none | - |
| FF-31 | `library/cases/FFFT$06.md` | EGR Valve Carbon Build-up (Flow Restriction) | none | - |
| FF-32 | `library/cases/FFFT$06.md` | Fuel Rail Pressure Sensor Drift (Biased High) | none | - |
| FF-33 | `library/cases/FFFT$06.md` | Secondary Air Injection Pump Weak Flow | none | - |
| FF-34 | `library/cases/FFFT$06.md` | Heater Core Circuit Low Efficiency (Thermostat Sticking Open) | none | - |
| FF-36 | `library/cases/FFFT$06.md` | Wideband O2 Sensor Current Pump Leakage (Lean Shift) | none | - |
| FF-37 | `library/cases/FFFT$06.md` | Knock Sensor Defective Sensitivity Loss | none | - |
| FF-38 | `library/cases/FFFT$06.md` | Electronic Throttle Body (TAC) Return Spring Weakness | none | - |
| FF-39 | `library/cases/FFFT$06.md` | Intermittent Crankshaft Position Sensor Pulse Drop | none | - |
| FF-40 | `library/cases/FFFT$06.md` | Gas Cap Pressure Sensor Out of Calibration | none | - |
| FF-41 | `library/cases/FFFT$06.md` | Active Grill Shutter Motor Mechanical Binding | none | - |
| FF-42 | `library/cases/FFFT$06.md` | Turbocharger Wastegate Actuator Slack (Boost Deviation Preview) | none | - |
| FF-43 | `library/cases/FFFT$06.md` | Cylinder 1 Compression Loss (Mechanical Valvetrain/Ring Wear) | none | - |
| FF-45 | `library/cases/FFFT$06.md` | Intake Manifold Tuning Valve (IMTV) Flap Sticking | none | - |
| FF-APP1 | `library/cases/FFFT$06.md` | Incipient Valve Train Wear (P0303 Target) | none | - |
| FF-APP2 | `library/cases/FFFT$06.md` | Failing Turbocharger Wastegate Actuator | none | - |
| FF-APP3 | `library/cases/FFFT$06.md` | Loose Gas Cap or Temporary Vacuum Leak | none | - |
| GDM-1 | `library/cases/Gas Lab  DTC Code Matching (1).md` | Generic profile: Rich Mixture Diagnostic Case | none | - |
| GDM-2 | `library/cases/Gas Lab  DTC Code Matching (1).md` | Generic profile: Lean Mixture Diagnostic Case | none | - |
| GDM-3 | `library/cases/Gas Lab  DTC Code Matching (1).md` | Generic profile: Combustion Quality Failure (Misfire) Case | none | - |
| GDM-4 | `library/cases/Gas Lab  DTC Code Matching (1).md` | Generic profile: Catalyst Efficiency Failure Case | none | - |
| GDM-5 | `library/cases/Gas Lab  DTC Code Matching (1).md` | Generic profile: NOx and EGR Interaction Case | none | - |
| GDM-6 | `library/cases/Gas Lab  DTC Code Matching (1).md` | Generic profile: EVAP System Leak Case | none | - |
| GDM-7 | `library/cases/Gas Lab  DTC Code Matching (1).md` | Generic profile: Idle Stability and Gas Signature Case | none | - |
| GDM-8 | `library/cases/Gas Lab  DTC Code Matching (1).md` | Generic profile: Mechanical Faults and the POA Signature Case | none | - |
| FFDS-1 | `library/cases/FF+$06DS.md` | Intermittent P0304 (cylinder 4 misfire) via freeze frame and Mode $06 | CASE-024 | - |

### Dropped (no slice)

| id | source | fault | reason |
|---|---|---|---|
| SMOKE_002 | `library/cases/cases_petrol.html` | Cold-Start White Smoke — SAI Fault vs. Head Gasket | cold-start diagnosis (scope) |
| DIESEL_000 | `ARCHIVE/.../casesextra/cases_library_v2.html` | Healthy Diesel (Baseline) | diesel (petrol only) |
| DIESEL_001 | `ARCHIVE/.../casesextra/cases_library_v2.html` | Diesel Misfire / Compression Loss | diesel (petrol only) |
| DIESEL_002 | `ARCHIVE/.../casesextra/cases_library_v2.html` | Air Restriction (Blocked Filter / Turbo Compressor) | diesel (petrol only) |
| DIESEL_003 | `ARCHIVE/.../casesextra/cases_library_v2.html` | Turbo Boost Leak (Intercooler / Charge Pipe) | diesel (petrol only) |
| EXT-238 | `ARCHIVE/.../casesextra/additionalcases.cvs` | SAI valve stuck open at cold start (P0411) | cold-start diagnosis (scope) |
| CASE-001 | `ARCHIVE/.../casesextra/additionalcases1.md` | LPG: Regulator lean drift | non-petrol fuel (petrol only) |
| CASE-002 | `ARCHIVE/.../casesextra/additionalcases1.md` | LPG: Heavy-end contamination | non-petrol fuel (petrol only) |
| CASE-003 | `ARCHIVE/.../casesextra/additionalcases1.md` | E85: Phase separation | non-petrol fuel (petrol only) |
| CASE-004 | `ARCHIVE/.../casesextra/additionalcases1.md` | E85: Winter blend shift | non-petrol fuel (petrol only) |
| CASE-005 | `ARCHIVE/.../casesextra/additionalcases1.md` | CNG: Methane misfire | non-petrol fuel (petrol only) |
| CASE-006 | `ARCHIVE/.../casesextra/additionalcases1.md` | CNG: High-pressure leak | non-petrol fuel (petrol only) |
| CASE-007 | `ARCHIVE/.../casesextra/additionalcases1.md` | E85: Cold-start enrichment hang | non-petrol fuel (petrol only) |
| CASE-008 | `ARCHIVE/.../casesextra/additionalcases1.md` | LPG: Evaporator freeze | non-petrol fuel (petrol only) |
| EXP-N024 | `ARCHIVE/.../casesextra/Vol1.md` | E85 in a non-flex petrol car | non-petrol fuel (petrol only) |
| VOL4-E06 | `ARCHIVE/.../casesextra/Vol4.md` | EGR Valve Stuck Wide Open at Cold Start | cold-start diagnosis (scope) |
| VOL4-E20 | `ARCHIVE/.../casesextra/Vol4.md` | Toyota Air-Fuel Sensor Heater Failure (Cold Start Lockout) | cold-start diagnosis (scope) |
| VOL8-2 | `ARCHIVE/.../casesextra/Vol8.md` | Hygroscopic transmission fluid degradation | drivetrain, not an engine fault |
| VOL8-3 | `ARCHIVE/.../casesextra/Vol8.md` | Diesel emissions vicious cycle | diesel (petrol only) |
| FF-19 | `library/cases/FFFT$06.md` | Alcohol/Ethanol Percentage Fuel Miscalculation (Flex-Fuel Sensor Failure) | flex-fuel ethanol (petrol only) |
| FF-21 | `library/cases/FFFT$06.md` | Cold-Start-Only Intrinsic Leaks (e.g., Plastic Intake Manifold Shrinkage) | cold-start diagnosis (scope) |
| FF-35 | `library/cases/FFFT$06.md` | Diesel Particulate Filter (DPF) High Soot Loading Threshold | diesel after-treatment (petrol only) |
| FF-44 | `library/cases/FFFT$06.md` | Selective Catalytic Reduction (SCR) Reductant Quality Degradation (DEF Fluid) | diesel after-treatment (petrol only) |

## (g) Cowork rulings after the first slices

- **R-IDLE (2026-12-15, at the T-AUD-939 review).** T-AUD-845 rejects an OBD frame without `rpm`; 194 v6 rows with
  OBD data have no `rpm`, and 125 of them carry `vin_idle_rpm_low` (the vehicle's registry idle speed). When the case
  document describes an idle reading and states no rpm, set `rpm` to `vin_idle_rpm_low` as a FIX; cite the document's
  idle statement and the column. `ff_rpm` is never used for this (a freeze frame is another moment). With no
  `vin_idle_rpm_low`, or a document that gives no idle condition, the case stays DROP for `O_REQUIRED`. Lost
  alternative: DROP every case without `rpm` (it drops cases that match a primary-cited card in every other value,
  for example ECU-001).
- **R-STATE (2026-12-15, at the T-AUD-948 probe).** No case document states an expected state or a confidence band;
  S11 (27 primary-cited candidate cards) dropped 27/27 on that alone. The state is decided by the document and the
  rulings: a named fault gives `named_fault`, a healthy engine `no_fault`, an aborted sample `invalid_input`
  (T-AUD-797/852/931), and an UNCLASSIFIED sample `insufficient_evidence` (T-AUD-831). The confidence band is a test
  tolerance, not a document field: `named_fault` takes 0.40-0.99, every other state 0.0-0.35 (the v6 extremes);
  a ruling may narrow it (for example the T-AUD-833 SPECIFIC ceiling). A v6 case keeps its v6 band when the band lies
  inside the default and no ruling moves it. "No band in the document" is never a DROP reason. Lost alternative:
  DROP for a missing band (v7 would be empty).
- **R-OBD-PARTIAL (2026-12-15).** A document that gives an OBD frame without `rpm` or `ect`, and no R-IDLE source,
  makes a gas-only case: blank every OBD live column (`rpm` .. `fuel_pressure`), keep the gases, set
  `lab_decidability` per `reconcile_master.py`, verdict FIX citing the document and T-AUD-845. When the documented
  fault cannot be told from the gases alone (the document names trims or OBD values as the deciding evidence), DROP.
- **R-WIKI (2026-12-15).** A primary-cited case that contradicts our own GASLab wiki is not proof that the case is
  wrong. Verdict DROP with the tag `wiki-dispute` in the reason, the wiki `file:line` and the card line; the RESULT
  lists every `wiki-dispute` under Findings, and Cowork opens a research row.
