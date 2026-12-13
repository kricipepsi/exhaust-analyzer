# Accuracy baseline 2026-12-13: wired v7 petrol corpus

- Tip: `d372a6b8`
- Run: `20261213_193414` (`apps/wired/v7/runs/20261213_193414/results.json`, git-ignored)
- Rebuild (from `C:/4DApp/repo`): `C:/4DApp/.venv/Scripts/python.exe -I -B audit/accuracy_20261213/accuracy_baseline.py build`
- Check: `C:/4DApp/.venv/Scripts/python.exe -I -B audit/accuracy_20261213/accuracy_baseline.py check`
- Accuracy case: `accuracy_excluded` false and `category` not `characterization`. Expected family: `expected_fault_family` in `apps/wired/v7/data/cases_petrol_v7.csv`. Named family: `verdict.fault_family` (empty -> `none`).
- Top-3: `verdict.fault_code` (`verdict.confidence_score`), then the first two `verdict.differential_siblings[].fault_id` (`confidence_score`).

## Totals

| total | value |
|---|---|
| accuracy cases | 275 |
| all-dims PASS | 127 |
| fault_family FAIL | 55 |
| expected families | 12 |
| total_run | 314 |
| crashes | 0 |

## Per expected family

| family | cases | all-dims PASS | family PASS | family FAIL | fault_code FAIL |
|---|---|---|---|---|---|
| misfire | 69 | 41 | 61 | 8 | 13 |
| lean_condition | 42 | 26 | 34 | 8 | 11 |
| rich_mixture | 34 | 21 | 31 | 3 | 4 |
| ecu_fault | 31 | 3 | 16 | 15 | 21 |
| catalyst_failure | 23 | 11 | 20 | 3 | 7 |
| sensor_fault | 23 | 0 | 15 | 8 | 15 |
| no_fault | 19 | 17 | 19 | 0 | 0 |
| cam_timing | 10 | 5 | 7 | 3 | 5 |
| exhaust_leak | 10 | 0 | 9 | 1 | 1 |
| non_starter | 6 | 3 | 5 | 1 | 1 |
| mechanical_wear | 5 | 0 | 0 | 5 | 5 |
| ignition_fault | 3 | 0 | 3 | 0 | 0 |
| total | 275 | 127 | 220 | 55 | 83 |

## Confusion: expected family (rows) x named family (columns)

| expected \ named | cam_timing | catalyst_failure | ecu_fault | exhaust_leak | ignition_fault | lean_condition | misfire | no_fault | non_starter | rich_mixture | sensor_fault |
|---|---|---|---|---|---|---|---|---|---|---|---|
| misfire | 0 | 5 | 1 | 0 | 0 | 1 | 61 | 0 | 0 | 0 | 1 |
| lean_condition | 0 | 5 | 0 | 0 | 0 | 34 | 1 | 0 | 0 | 0 | 2 |
| rich_mixture | 0 | 1 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 31 | 0 |
| ecu_fault | 0 | 2 | 16 | 0 | 0 | 0 | 1 | 0 | 0 | 11 | 1 |
| catalyst_failure | 1 | 20 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| sensor_fault | 1 | 2 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 4 | 15 |
| no_fault | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 19 | 0 | 0 | 0 |
| cam_timing | 7 | 1 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 |
| exhaust_leak | 0 | 0 | 0 | 9 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| non_starter | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 5 | 0 | 0 |
| mechanical_wear | 0 | 2 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 1 |
| ignition_fault | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |

## Failing cases (fault_family FAIL)

| case_id | expected | named | fault_code | top-3 |
|---|---|---|---|---|
| MECH-004 | cam_timing | misfire | FAIL | MF-001 (0.95), CF-001 (0.90), CT-008 (0.90) |
| era1_011 | cam_timing | misfire | FAIL | MF-001 (1.00), CT-008 (1.00), CF-001 (0.90) |
| era3_018 | cam_timing | catalyst_failure | FAIL | CF-001 (0.90), MF-001 (1.00), CT-008 (0.90) |
| EXP-N025 | catalyst_failure | no_fault | FAIL | OPTIMAL_HEALTH (0.00) |
| PDF-4G-01 | catalyst_failure | sensor_fault | FAIL | SF-001 (0.95), CF-001 (0.90), SF-008 (0.86) |
| YAML-PDF_4G_01 | catalyst_failure | cam_timing | FAIL | CT-002 (0.80) |
| CASE-039 | ecu_fault | rich_mixture | FAIL | RM-001 (0.95), CF-001 (0.90), MF-001 (0.90) |
| CSV-041 | ecu_fault | rich_mixture | FAIL | RM-001 (1.00), EF-001 (0.90), MF-002 (0.95) |
| CSV-123 | ecu_fault | rich_mixture | FAIL | RM-001 (1.00), EF-002 (0.90), MF-003 (0.90) |
| CSV-124 | ecu_fault | rich_mixture | FAIL | RM-001 (1.00), EF-002 (0.90), MF-003 (0.90) |
| CSV-126 | ecu_fault | rich_mixture | FAIL | RM-001 (0.95), EF-001 (0.90), EF-002 (0.90) |
| ECU-001 | ecu_fault | rich_mixture | FAIL | RM-001 (1.00), EF-001 (0.90), MF-002 (0.95) |
| ECU-003 | ecu_fault | catalyst_failure | FAIL | CF-001 (0.90), CT-002 (0.80), EF-003 (0.80) |
| ECU-009 | ecu_fault | rich_mixture | FAIL | RM-001 (1.00), SF-002 (0.95), CF-001 (0.90) |
| EXP-N002 | ecu_fault | misfire | FAIL | MF-002 (0.95), EF-001 (0.90), EF-002 (0.90) |
| EXP-N005 | ecu_fault | sensor_fault | FAIL | SF-001 (1.00), CF-001 (0.95), MF-001 (0.90) |
| EXP-N018 | ecu_fault | catalyst_failure | FAIL | CF-001 (0.90), MF-001 (0.90), RM-002 (0.80) |
| EXT-221 | ecu_fault | rich_mixture | FAIL | RM-001 (1.00), EF-001 (0.90), MF-002 (0.95) |
| TC-021 | ecu_fault | rich_mixture | FAIL | RM-001 (1.00), EF-003 (0.85), EF-001 (0.90) |
| YAML-CSV41 | ecu_fault | rich_mixture | FAIL | RM-001 (1.00), EF-003 (0.85), EF-001 (0.90) |
| case_013 | ecu_fault | rich_mixture | FAIL | RM-001 (1.00), EF-002 (0.90), MF-003 (0.90) |
| CSV-095 | exhaust_leak | lean_condition | FAIL | LC-001 (1.00), EL-001 (0.95), MF-002 (0.95) |
| CASE-030 | lean_condition | sensor_fault | FAIL | SF-001 (0.95), CF-001 (0.90), OV-001 (0.85) |
| CASE-034 | lean_condition | catalyst_failure | FAIL | CF-001 (0.90), EF-004 (0.90), OV-001 (0.85) |
| case_018 | lean_condition | misfire | FAIL | MF-001 (1.00), LC-001 (1.00), MF-002 (1.00) |
| era2_003 | lean_condition | sensor_fault | FAIL | SF-001 (0.95), CF-001 (0.90), OV-001 (0.85) |
| era2_006 | lean_condition | catalyst_failure | FAIL | CF-001 (0.95), CT-002 (0.80), OV-004 (0.70) |
| era2_017 | lean_condition | catalyst_failure | FAIL | CF-002 (0.80) |
| era3_002 | lean_condition | catalyst_failure | FAIL | CF-001 (0.90), EF-004 (0.90), OV-001 (0.85) |
| era3_007 | lean_condition | catalyst_failure | FAIL | CF-001 (0.95), EF-003 (0.75), OV-004 (0.70) |
| EXP-N014 | mechanical_wear | sensor_fault | FAIL | SF-002 (0.95), CF-001 (0.90), MF-001 (0.90) |
| EXP-N030 | mechanical_wear | lean_condition | FAIL | LC-001 (1.00), EL-001 (0.95), MF-002 (0.95) |
| MECH-001 | mechanical_wear | catalyst_failure | FAIL | CF-001 (0.90), MF-001 (0.90), RM-002 (0.80) |
| MECH-005 | mechanical_wear | catalyst_failure | FAIL | CF-001 (0.90), MF-001 (0.90), RM-002 (0.80) |
| era2_019 | mechanical_wear | misfire | FAIL | MF-001 (1.00), RM-001 (1.00), MF-003 (1.00) |
| CASE-020 | misfire | catalyst_failure | FAIL | CF-001 (0.90), MF-001 (0.90), EL-002 (0.85) |
| EXP-N021 | misfire | lean_condition | FAIL | LC-001 (1.00), MF-001 (1.00), MF-002 (1.00) |
| EXT-211 | misfire | catalyst_failure | FAIL | CF-001 (0.90), MF-001 (0.90), EL-002 (0.85) |
| EXT-212 | misfire | catalyst_failure | FAIL | CF-001 (0.90), MF-001 (0.90), EL-002 (0.85) |
| PDF-4G-02 | misfire | catalyst_failure | FAIL | CF-001 (0.90), MF-001 (1.00), EF-003 (0.75) |
| PDF-4G-05 | misfire | sensor_fault | FAIL | SF-001 (0.95), SF-008 (0.86), MW-002 (0.85) |
| YAML-PDF_4G_05 | misfire | ecu_fault | FAIL | EF-004 (0.90), MW-006 (0.75), SF-005 (0.70) |
| era2_016 | misfire | catalyst_failure | FAIL | CF-002 (0.80) |
| REAL-001 | non_starter | misfire | FAIL | MF-001 (0.95), II-002 (0.95), CF-001 (0.90) |
| EXP-N027 | rich_mixture | misfire | FAIL | MF-001 (0.95), RM-001 (0.95), SF-001 (0.95) |
| EXT-217 | rich_mixture | misfire | FAIL | MF-001 (0.90), OV-001 (0.85), CT-008 (0.80) |
| era3_005 | rich_mixture | catalyst_failure | FAIL | CF-001 (0.90), CT-002 (0.80), CF-004 (0.75) |
| CASE-022 | sensor_fault | lean_condition | FAIL | LC-002 (1.00), LC-001 (1.00), LC-003 (1.00) |
| EXP-N015 | sensor_fault | catalyst_failure | FAIL | CF-001 (0.95), SF-001 (0.95), MF-001 (0.90) |
| EXP-N020 | sensor_fault | rich_mixture | FAIL | RM-001 (1.00), SF-008 (0.88), SF-001 (0.95) |
| EXT-219 | sensor_fault | rich_mixture | FAIL | RM-001 (1.00), CF-001 (0.90), MF-003 (0.90) |
| case_004 | sensor_fault | catalyst_failure | FAIL | CF-003 (0.95), CF-002 (0.80), CF-004 (0.80) |
| era1_017 | sensor_fault | cam_timing | FAIL | CT-002 (0.80), EF-003 (0.75), CF-004 (0.75) |
| era2_005 | sensor_fault | rich_mixture | FAIL | RM-001 (1.00), SF-008 (0.88), CF-001 (0.90) |
| era2_010 | sensor_fault | rich_mixture | FAIL | RM-001 (0.95), SF-001 (0.95), CF-001 (0.90) |
