# Result

## Status
completed

## Summary
Measured the reachable band of `ChemicalSignature.COOLANT_LEAK_INTERNAL` in `gaslab.process()` at `STABILIZED_IDLE` with `block_test_passed=True` across:
1. The R2 3,366-point grid (`CO2` 8.0–13.0 step 0.5, `O2` 0.0–4.0 step 0.25, `CO` 0.0–2.0 step 0.25, `HC` 200 and 600): **910 of 3,366** readings reach `COOLANT_LEAK_INTERNAL` — exclusively where `CO2 <= 12.0` and `CO + O2 >= 14.0 - CO2` (so `CO + O2 >= 2.0` at `CO2 = 12.0`, rising to `CO + O2 >= 6.0` at `CO2 = 8.0`). Zero readings with `CO + O2 < 2.0` or `CO2 > 12.0` reach `COOLANT_LEAK_INTERNAL`.
2. Every head-gasket / coolant-ingress reading in `labs/gaslab/wiki/` (14 evaluated points across `06b_fault_atlas_valvetrain_egr_combustion.md:111` and `06a_fault_atlas_oil_mechanical.md:109`): **4 of 14** reach `COOLANT_LEAK_INTERNAL`; all 3 non-misfiring coolant-ingress points (`O2 <= 2.0`, `CO2 < 11.5`) fail the triangle gate (`SAMPLE_INVALID`); the head-gasket oil-breach points reach `COOLANT_LEAK_INTERNAL` only at depressed `CO2 = 11.4` and fall to `INCOMPLETE_COMBUSTION` at dry-analyser `CO2` (`12.4–12.6 %`).
3. Every coolant / head-gasket case in `apps/wired/v7/data/cases_petrol_v7.csv` (6 cases: `EXP-N030` matching `expected_fault_code=MW-003`, plus 5 `Head_Gasket_Failure*` rows matching `library_conclusion` with `expected_fault_code=MF-001`): **6 of 6** reach `COOLANT_LEAK_INTERNAL` when `block_test_passed=True` (all have `CO2` 10.5–11.5 and triangle sum 14.9–15.8), and **0 of 6** reach `COOLANT_LEAK_INTERNAL` with their CSV `gas_block_test_passed=false`.

No app code, ontology, or wiki files were modified, and no ruling is issued (R5).

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-18T23:49:04Z | 2026-12-18T23:59:14Z | 10.2 | ABSENT |

## Measured Tables

### Table 1 — Grid counts (`COOLANT_LEAK_INTERNAL` hits / total by `CO2` and `CO + O2` band)

Grid: `CO2` 8.0–13.0 step 0.5 (11), `O2` 0.0–4.0 step 0.25 (17), `CO` 0.0–2.0 step 0.25 (9), `HC` ∈ {200, 600} (2), `NOx = 20`, `STABILIZED_IDLE`, `block_test_passed = True`.

| CO2 (%) | `[0.0, 1.0)` | `[1.0, 2.0)` | `[2.0, 3.0)` | `[3.0, 4.0)` | `[4.0, 5.0)` | `[5.0, 6.0]` | Row total |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 8.0 | 0/20 | 0/52 | 0/72 | 0/72 | 0/60 | 2/30 | 2/306 |
| 8.5 | 0/20 | 0/52 | 0/72 | 0/72 | 0/60 | 12/30 | 12/306 |
| 9.0 | 0/20 | 0/52 | 0/72 | 0/72 | 0/60 | 30/30 | 30/306 |
| 9.5 | 0/20 | 0/52 | 0/72 | 0/72 | 26/60 | 30/30 | 56/306 |
| 10.0 | 0/20 | 0/52 | 0/72 | 0/72 | 60/60 | 30/30 | 90/306 |
| 10.5 | 0/20 | 0/52 | 0/72 | 36/72 | 60/60 | 30/30 | 126/306 |
| 11.0 | 0/20 | 0/52 | 0/72 | 72/72 | 60/60 | 30/30 | 162/306 |
| 11.5 | 0/20 | 0/52 | 36/72 | 72/72 | 60/60 | 30/30 | 198/306 |
| 12.0 | 0/20 | 0/52 | 72/72 | 72/72 | 60/60 | 30/30 | 234/306 |
| 12.5 | 0/20 | 0/52 | 0/72 | 0/72 | 0/60 | 0/30 | 0/306 |
| 13.0 | 0/20 | 0/52 | 0/72 | 0/72 | 0/60 | 0/30 | 0/306 |
| **Total** | **0/220** | **0/572** | **108/792** | **252/792** | **326/660** | **224/330** | **910/3366** |

### Table 2 — Wiki head-gasket / coolant-ingress readings (R3, `block_test_passed=True`)

Quotes from `labs/gaslab/wiki/`:
- **`labs/gaslab/wiki/06b_fault_atlas_valvetrain_egr_combustion.md:111`** (`§FAULT_COOLANT_LEAK_INTERNAL`; mirrored in `labs/gaslab/wiki/06a_fault_atlas_oil_mechanical.md:125`):
  > `HC moderate (200–400) | CO low–moderate (elevated) | CO₂ low (< 11.5 %) | O₂ > 2 % only with a coolant misfire (the analyser water trap removes steam; water alone does not raise dry O₂) | NOₓ very low (< 30 ppm, quenched) | λ ≈ 0.97–1.15: ≤ 1.00 (reads rich) when coolant has poisoned the O₂ sensor (false-lean signal, positive trim; MOTOR 2/2010), up to ≈ 1.15 only with a coolant misfire (one dead cylinder of four ≈ 5.5 % dry O₂; λ 2.5 would need ≈ 13 % dry O₂, out of reach for a running engine; T-AUD-624 calc)`
- **`labs/gaslab/wiki/06a_fault_atlas_oil_mechanical.md:109`** (`§CONCEPT_OILBURN_SUBMODES`; repeated at `labs/gaslab/wiki/06b_fault_atlas_valvetrain_egr_combustion.md:113`):
  > `Head-gasket oil-to-cylinder breach | HC 340, CO 0.65, O₂ 2.6, NOₓ 18, λ 1.085 (false lean) | HC 440, O₂ 2.1, NOₓ 38, λ 1.055 | COOLANT_LEAK_INTERNAL`
- **`labs/gaslab/wiki/04_inter_gas_grammar_validity_gates.md:36-46`** (`§4.1 #GATE_TRIANGLE`; note: v2 `04_inter_gas_grammar_validity_gates.md` has no `§8.7` — `GAS_WIKI §8.7` is the v1 citation retained in `rule_engine.py:385` and `gas_lab_ontology.yaml:83`):
  > `In a clean petrol burn the sum [CO] + [CO₂] + [O₂] ≈ 14 – 17.5 % ... < 14.0 | INVALID | halt — chemical_state = SAMPLE_INVALID`

| Probe label | file:line | Reading (HC / CO / CO2 / O2 / NOx) | Triangle sum | `sample_validity` | `chemical_state` |
|---|---|---|---:|---|---|
| `06b_coolant_no_misfire_low` | `06b_fault_atlas_valvetrain_egr_combustion.md:111` | 200 / 0.20 / 9.5 / 0.20 / 5 | 9.90 | `INVALID` | `SAMPLE_INVALID` |
| `06b_coolant_no_misfire_mid` | `06b_fault_atlas_valvetrain_egr_combustion.md:111` | 300 / 0.35 / 10.5 / 1.00 / 15 | 11.85 | `INVALID` | `SAMPLE_INVALID` |
| `06b_coolant_no_misfire_high` | `06b_fault_atlas_valvetrain_egr_combustion.md:111` | 400 / 0.50 / 11.4 / 2.00 / 25 | 13.90 | `INVALID` | `SAMPLE_INVALID` |
| `06b_coolant_misfire_low` | `06b_fault_atlas_valvetrain_egr_combustion.md:111` | 200 / 0.20 / 9.5 / 2.10 / 5 | 11.80 | `INVALID` | `SAMPLE_INVALID` |
| `06b_coolant_misfire_mid` | `06b_fault_atlas_valvetrain_egr_combustion.md:111` | 300 / 0.35 / 10.5 / 3.80 / 15 | 14.65 | `VALID` | `COOLANT_LEAK_INTERNAL` |
| `06b_coolant_misfire_high` | `06b_fault_atlas_valvetrain_egr_combustion.md:111` | 400 / 0.50 / 11.4 / 5.50 / 25 | 17.40 | `VALID` | `COOLANT_LEAK_INTERNAL` |
| `06a_hg_oil_breach_idle_co2_low` | `06a_fault_atlas_oil_mechanical.md:109` | 340 / 0.65 / 9.5 / 2.60 / 18 | 12.75 | `INVALID` | `SAMPLE_INVALID` |
| `06a_hg_oil_breach_idle_co2_mid` | `06a_fault_atlas_oil_mechanical.md:109` | 340 / 0.65 / 10.5 / 2.60 / 18 | 13.75 | `INVALID` | `SAMPLE_INVALID` |
| `06a_hg_oil_breach_idle_co2_high` | `06a_fault_atlas_oil_mechanical.md:109` | 340 / 0.65 / 11.4 / 2.60 / 18 | 14.65 | `VALID` | `COOLANT_LEAK_INTERNAL` |
| `06a_hg_oil_breach_idle_co2_dry` | `06a_fault_atlas_oil_mechanical.md:109` | 340 / 0.65 / 12.4 / 2.60 / 18 | 15.65 | `VALID` | `INCOMPLETE_COMBUSTION` |
| `06a_hg_oil_breach_2500_co2_low` | `06a_fault_atlas_oil_mechanical.md:109` | 440 / 0.65 / 9.5 / 2.10 / 38 | 12.25 | `INVALID` | `SAMPLE_INVALID` |
| `06a_hg_oil_breach_2500_co2_mid` | `06a_fault_atlas_oil_mechanical.md:109` | 440 / 0.65 / 10.5 / 2.10 / 38 | 13.25 | `INVALID` | `SAMPLE_INVALID` |
| `06a_hg_oil_breach_2500_co2_high` | `06a_fault_atlas_oil_mechanical.md:109` | 440 / 0.65 / 11.4 / 2.10 / 38 | 14.15 | `VALID` | `COOLANT_LEAK_INTERNAL` |
| `06a_hg_oil_breach_2500_co2_dry` | `06a_fault_atlas_oil_mechanical.md:109` | 440 / 0.65 / 12.6 / 2.10 / 38 | 15.35 | `VALID` | `INCOMPLETE_COMBUSTION` |

### Table 3 — Corpus coolant / head-gasket cases (`apps/wired/v7/data/cases_petrol_v7.csv`, R4)

| `case_id` | `expected` (`expected_fault_code`/`family`; `library_conclusion`) | Reading (HC / CO / CO2 / O2 / NOx) | Tri sum | CSV `block_test` | State (`block_test=True`) | State (`block_test=False`) |
|---|---|---|---:|---|---|---|
| `era1_002` | `MF-001`/`misfire` (`Head_Gasket_Failure`) | 950 / 0.70 / 11.0 / 3.20 / 35 | 14.90 | `false` | `COOLANT_LEAK_INTERNAL` | `INCOMPLETE_COMBUSTION` |
| `CSV-119` | `MF-001`/`misfire` (`Head_Gasket_Failure_V2`) | 950 / 0.70 / 11.0 / 3.20 / 35 | 14.90 | `false` | `COOLANT_LEAK_INTERNAL` | `INCOMPLETE_COMBUSTION` |
| `CSV-120` | `MF-001`/`misfire` (`Head_Gasket_Failure_V2`) | 1100 / 0.90 / 10.8 / 3.50 / 28 | 15.20 | `false` | `COOLANT_LEAK_INTERNAL` | `IGNITION_MISFIRE` |
| `EXP-N030` | `MW-003`/`mechanical_wear` (`Hybrid_HeatExchanger_Glycol_Leak`) | 800 / 4.50 / 11.0 / 0.30 / 18 | 15.80 | `false` | `COOLANT_LEAK_INTERNAL` | `POA_SIGNATURE` |
| `EXT-224` | `MF-001`/`misfire` (`Head_Gasket_Failure_FF_Cruise`) | 950 / 1.20 / 10.5 / 3.20 / 30 | 14.90 | `false` | `COOLANT_LEAK_INTERNAL` | `INCOMPLETE_COMBUSTION` |
| `MECH-002` | `MF-001`/`misfire` (`Head_Gasket_Failure`) | 800 / 0.90 / 11.5 / 2.80 / 40 | 15.20 | `false` | `COOLANT_LEAK_INTERNAL` | `INCOMPLETE_COMBUSTION` |

*(Non-head-gasket/non-coolant-leak CSV mentions excluded from the table: `era2_012` is `SF-006` ECT sensor resistance shift; `CSV-124` is `EF-002` ECU logic inversion / coolant-poisoned O2 sensor.)*

## Files changed
- `audit/logic_20261213/probes/T-AUD-1019/reach.py` (CREATE)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1019.md` (CREATE)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1019.md` (CREATE)

## Commands executed
- First action & preconditions (`git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD`, 5 precondition paths, `import gaslab; print(gaslab.__file__)`)
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on `audit/logic_20261213/probes/T-AUD-1019/reach.py`
- Verification #1 (`reach.py` from `labs/gaslab`) and Verification #2 (`git status --porcelain`)

## Validation evidence

Full output of `audit/logic_20261213/probes/T-AUD-1019/reach.py` (run from `labs/gaslab`, `PYTHONDONTWRITEBYTECODE=1`, `PYTHONPATH="$PWD/labs/gaslab;$PWD/apps/wired"`, elapsed `0.62 s`):

```text
=== GRID: COOLANT_LEAK_INTERNAL hits / total by (CO2, CO+O2 band) ===
CO2  | [0.0, 1.0) | [1.0, 2.0) | [2.0, 3.0) | [3.0, 4.0) | [4.0, 5.0) | [5.0, 6.0] |   ROW_TOTAL
------------------------------------------------------------------------------------------------
 8.0 |   0/20     |   0/52     |   0/72     |   0/72     |   0/60     |   2/30     |    2/306 
 8.5 |   0/20     |   0/52     |   0/72     |   0/72     |   0/60     |  12/30     |   12/306 
 9.0 |   0/20     |   0/52     |   0/72     |   0/72     |   0/60     |  30/30     |   30/306 
 9.5 |   0/20     |   0/52     |   0/72     |   0/72     |  26/60     |  30/30     |   56/306 
10.0 |   0/20     |   0/52     |   0/72     |   0/72     |  60/60     |  30/30     |   90/306 
10.5 |   0/20     |   0/52     |   0/72     |  36/72     |  60/60     |  30/30     |  126/306 
11.0 |   0/20     |   0/52     |   0/72     |  72/72     |  60/60     |  30/30     |  162/306 
11.5 |   0/20     |   0/52     |  36/72     |  72/72     |  60/60     |  30/30     |  198/306 
12.0 |   0/20     |   0/52     |  72/72     |  72/72     |  60/60     |  30/30     |  234/306 
12.5 |   0/20     |   0/52     |   0/72     |   0/72     |   0/60     |   0/30     |    0/306 
13.0 |   0/20     |   0/52     |   0/72     |   0/72     |   0/60     |   0/30     |    0/306 

=== WIKI READINGS (R3, block_test_passed=True) ===
WIKI 06b_coolant_no_misfire_low | labs/gaslab/wiki/06b_fault_atlas_valvetrain_egr_combustion.md:111 | HC=200 CO=0.20 CO2=9.5 O2=0.20 NOx=5 tri=9.90 | validity=INVALID | state=SAMPLE_INVALID
WIKI 06b_coolant_no_misfire_mid | labs/gaslab/wiki/06b_fault_atlas_valvetrain_egr_combustion.md:111 | HC=300 CO=0.35 CO2=10.5 O2=1.00 NOx=15 tri=11.85 | validity=INVALID | state=SAMPLE_INVALID
WIKI 06b_coolant_no_misfire_high | labs/gaslab/wiki/06b_fault_atlas_valvetrain_egr_combustion.md:111 | HC=400 CO=0.50 CO2=11.4 O2=2.00 NOx=25 tri=13.90 | validity=INVALID | state=SAMPLE_INVALID
WIKI 06b_coolant_misfire_low | labs/gaslab/wiki/06b_fault_atlas_valvetrain_egr_combustion.md:111 | HC=200 CO=0.20 CO2=9.5 O2=2.10 NOx=5 tri=11.80 | validity=INVALID | state=SAMPLE_INVALID
WIKI 06b_coolant_misfire_mid | labs/gaslab/wiki/06b_fault_atlas_valvetrain_egr_combustion.md:111 | HC=300 CO=0.35 CO2=10.5 O2=3.80 NOx=15 tri=14.65 | validity=VALID | state=COOLANT_LEAK_INTERNAL
WIKI 06b_coolant_misfire_high | labs/gaslab/wiki/06b_fault_atlas_valvetrain_egr_combustion.md:111 | HC=400 CO=0.50 CO2=11.4 O2=5.50 NOx=25 tri=17.40 | validity=VALID | state=COOLANT_LEAK_INTERNAL
WIKI 06a_hg_oil_breach_idle_co2_low | labs/gaslab/wiki/06a_fault_atlas_oil_mechanical.md:109 | HC=340 CO=0.65 CO2=9.5 O2=2.60 NOx=18 tri=12.75 | validity=INVALID | state=SAMPLE_INVALID
WIKI 06a_hg_oil_breach_idle_co2_mid | labs/gaslab/wiki/06a_fault_atlas_oil_mechanical.md:109 | HC=340 CO=0.65 CO2=10.5 O2=2.60 NOx=18 tri=13.75 | validity=INVALID | state=SAMPLE_INVALID
WIKI 06a_hg_oil_breach_idle_co2_high | labs/gaslab/wiki/06a_fault_atlas_oil_mechanical.md:109 | HC=340 CO=0.65 CO2=11.4 O2=2.60 NOx=18 tri=14.65 | validity=VALID | state=COOLANT_LEAK_INTERNAL
WIKI 06a_hg_oil_breach_idle_co2_dry | labs/gaslab/wiki/06a_fault_atlas_oil_mechanical.md:109 | HC=340 CO=0.65 CO2=12.4 O2=2.60 NOx=18 tri=15.65 | validity=VALID | state=INCOMPLETE_COMBUSTION
WIKI 06a_hg_oil_breach_2500_co2_low | labs/gaslab/wiki/06a_fault_atlas_oil_mechanical.md:109 | HC=440 CO=0.65 CO2=9.5 O2=2.10 NOx=38 tri=12.25 | validity=INVALID | state=SAMPLE_INVALID
WIKI 06a_hg_oil_breach_2500_co2_mid | labs/gaslab/wiki/06a_fault_atlas_oil_mechanical.md:109 | HC=440 CO=0.65 CO2=10.5 O2=2.10 NOx=38 tri=13.25 | validity=INVALID | state=SAMPLE_INVALID
WIKI 06a_hg_oil_breach_2500_co2_high | labs/gaslab/wiki/06a_fault_atlas_oil_mechanical.md:109 | HC=440 CO=0.65 CO2=11.4 O2=2.10 NOx=38 tri=14.15 | validity=VALID | state=COOLANT_LEAK_INTERNAL
WIKI 06a_hg_oil_breach_2500_co2_dry | labs/gaslab/wiki/06a_fault_atlas_oil_mechanical.md:109 | HC=440 CO=0.65 CO2=12.6 O2=2.10 NOx=38 tri=15.35 | validity=VALID | state=INCOMPLETE_COMBUSTION

=== CORPUS CASES (R4) ===
CASE era1_002 | expected=MF-001/misfire (lib=Head_Gasket_Failure) | HC=950 CO=0.70 CO2=11.0 O2=3.20 NOx=35 tri=14.90 csv_block_test=false | validity=VALID | state_bt_true=COOLANT_LEAK_INTERNAL | state_bt_false=INCOMPLETE_COMBUSTION
CASE CSV-119 | expected=MF-001/misfire (lib=Head_Gasket_Failure_V2) | HC=950 CO=0.70 CO2=11.0 O2=3.20 NOx=35 tri=14.90 csv_block_test=false | validity=VALID | state_bt_true=COOLANT_LEAK_INTERNAL | state_bt_false=INCOMPLETE_COMBUSTION
CASE CSV-120 | expected=MF-001/misfire (lib=Head_Gasket_Failure_V2) | HC=1100 CO=0.90 CO2=10.8 O2=3.50 NOx=28 tri=15.20 csv_block_test=false | validity=VALID | state_bt_true=COOLANT_LEAK_INTERNAL | state_bt_false=IGNITION_MISFIRE
CASE EXP-N030 | expected=MW-003/mechanical_wear (lib=Hybrid_HeatExchanger_Glycol_Leak) | HC=800 CO=4.50 CO2=11.0 O2=0.30 NOx=18 tri=15.80 csv_block_test=false | validity=VALID | state_bt_true=COOLANT_LEAK_INTERNAL | state_bt_false=POA_SIGNATURE
CASE EXT-224 | expected=MF-001/misfire (lib=Head_Gasket_Failure_FF_Cruise) | HC=950 CO=1.20 CO2=10.5 O2=3.20 NOx=30 tri=14.90 csv_block_test=false | validity=VALID | state_bt_true=COOLANT_LEAK_INTERNAL | state_bt_false=INCOMPLETE_COMBUSTION
CASE MECH-002 | expected=MF-001/misfire (lib=Head_Gasket_Failure) | HC=800 CO=0.90 CO2=11.5 O2=2.80 NOx=40 tri=15.20 csv_block_test=false | validity=VALID | state_bt_true=COOLANT_LEAK_INTERNAL | state_bt_false=INCOMPLETE_COMBUSTION
TOTAL reaching COOLANT_LEAK_INTERNAL: 910 of 3366
```

Static gates on `audit/logic_20261213/probes/T-AUD-1019/reach.py`:
- `py_compile`: `rc=0`
- `py -m ruff check`: `All checks passed` (`rc=0`)
- `py -m ruff check --select S`: `All checks passed` (`rc=0`)
- `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`: `0 errors, 0 warnings, 0 informations` (`rc=0`)

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Verification #1 prints the per-wiki-reading and per-case lines and ends with `TOTAL reaching COOLANT_LEAK_INTERNAL: 910 of 3366`; Verification #2 shows only the 3 authorised files (uncommitted per agy lane rule). |
| 2 | MET | RESULT contains Table 1 (grid counts), Table 2 (wiki readings with quotes, file:line, state), and Table 3 (corpus cases with case_id, expected, state). |
| 3 | MET | Only the three paths in `### Files to touch ###` were created; no other file was created or modified. |

## Decisions the task did not specify
- **In-process ontology memoization inside `reach.py`:** `gaslab.process()` calls `load_ontology()` (uncached `yaml.safe_load`) on every invocation (~100 ms/call, ~360 s over 3,366 grid points, exceeding the 120 s `timeout`). `reach.py` loads the real ontology once via `load_ontology()` and reuses it across read-only `process()` calls (restoring `gaslab.process.load_ontology` in `finally`). Verified identical output (`910 of 3366`) against the uncached run.
- **`CO + O2` band boundaries:** 1.0 %-wide bands `[0.0, 1.0)`, `[1.0, 2.0)`, `[2.0, 3.0)`, `[3.0, 4.0)`, `[4.0, 5.0)`, `[5.0, 6.0]` to align directly with the `CO + O2 >= 2.0` boundary at `CO2 = 12.0`.
- **Grid `NOx` value:** set to `20` ppm (`< 30` ppm per `06b:111`); `NOx` is not checked by `triangle_gate`, `dilution_gate`, or `coolant_intrusion_rule`.
- **Corpus matching breadth:** included `EXP-N030` (the only row matching `expected_fault_code=MW-003`) plus the 5 `Head_Gasket_Failure*` rows matching `library_conclusion`, and evaluated each at both `block_test_passed=True` (R2) and CSV `gas_block_test_passed=false`.
- **Wiki `06a:109` omitted `CO2`:** tested across `< 11.5 %` (`9.5`, `10.5`, `11.4`) and dry-exhaust Brettschneider `CO2` (`12.4 %` idle, `12.6 %` 2500 RPM).
- **Wiki `04_inter_gas_grammar_validity_gates.md §8.7`:** noted that v2 `04_inter_gas_grammar_validity_gates.md` has `§4.1` (`#GATE_TRIANGLE`) rather than `§8.7` (v1 citation).

## Pre-existing changes preserved
None (worktree started clean at `508e0b41`).

## Rollback
Delete the three newly created files (`audit/logic_20261213/probes/T-AUD-1019/reach.py`, `apps/wired/audit_tasks/progress_notes/T-AUD-1019.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-1019.md`).

## Remaining risks or uncertainties
- `gaslab.process()`'s uncached `load_ontology()` is a runtime bottleneck for multi-thousand-point sweeps; addressed locally in `reach.py` without touching app code.
- In `cases_petrol_v7.csv`, all 6 head-gasket / coolant-leak rows currently have `gas_block_test_passed=false`, and 5 of 6 have `expected_fault_code=MF-001` rather than a coolant-leak code; Cowork's ruling will govern any downstream fix row.
