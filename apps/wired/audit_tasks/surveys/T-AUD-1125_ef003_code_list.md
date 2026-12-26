# T-AUD-1125: EF-003 code list survey

Branch `agy/T-AUD-1125`, base `826d2f40`.
P1 reproduces at `apps/wired/audit_tasks/PROGRESS.md:49` and `C:/4DApp/recheck/scratch/audit_20261224/REPORT.md:15`.
All probes ran inline via `C:/4DApp/.venv/Scripts/python.exe -` with `registry.integration_shim.__file__` resolving to `C:/4DApp/.agy/T-AUD-1125/labs/comlab/registry/integration_shim.py`.
No throwaway files were written outside `C:/4DApp/.agy/T-AUD-1125`.

## Q1

`EF-003` lives in `labs/comlab/registry/rules/ecu_fault.json:125-213`:

- `fault_family`: `"ecu_fault"` (`ecu_fault.json:126`)
- `display_name`: `"Closed-loop fuel control off: fuel trims frozen"` (`ecu_fault.json:128`)
- `description`: `"Closed-loop fuel control disabled / trims frozen: ECU has disabled closed-loop fuel control — both long-term and short-term fuel trims are frozen at or near zero because the ECU cannot trust its sensor inputs. Accompanied by DTCs indicating ECU-level faults (P0606 ECU internal), sensor circuit faults that force open-loop (P0113 IAT circuit high, P0118 ECT circuit high), injector driver faults (P0201-P0206), or coolant thermostat faults (P0128). The ECU has given up adapting — the trims tell the story. v1 orphan ERR-EF-002 (closed_loop_fuel_control_disabled) reactivated"` (`ecu_fault.json:127`)
- `obd_evidence`: `lambda_perception_delta > 0.05` (`DEFINITIVE`, lines `131-138`), `lambda_perception_delta < -0.05` (`DEFINITIVE`, lines `139-146`), `longft1` in `[-1.0, 1.0]` % (`GATING`, lines `147-155`), `shrtft1` in `[-1.0, 1.0]` % (`GATING`, lines `156-164`)
- `dtc_evidence`: 10 codes, `strategy: "any_match"`, `tier: "SUGGESTIVE"`, `wiki_ref: "DTC_VOCABULARY §4"` (`ecu_fault.json:166-184`)
- `base_weight`: `0.75` (`ecu_fault.json:185`), `confidence_ceiling`: `0.85` (`ecu_fault.json:188`), `shim_conditions`: `["_c3_ef_gates", "_zero_trims_alone"]` (`ecu_fault.json:186`)

Count command (10 codes):

```powershell
C:/4DApp/.venv/Scripts/python.exe -c "import json; d=json.load(open('labs/comlab/registry/rules/ecu_fault.json',encoding='utf-8')); r=[x for x in d['rules'] if x['rule_id']=='EF-003'][0]; cs=r['dtc_evidence'][0]['dtc_codes']; print(len(cs), cs)"
```

All 10 codes have local SAE J2012 titles in `labs/semantic/SAE.md` (identified as `J2012 REV. DEC2007` at `labs/semantic/SAE.md:14`).
The local library holds the same standard at `standards/SAE.md` (queried via `C:/4DApp/.venv-loop/Scripts/python.exe C:/4DApp/ops/lib_search.py query "SAE J2012 P0201 P0202 P0203 P0204 P0205 P0206"`).

| # | Code | Local SAE J2012 title | Source (`path:line`) | Other registry rules |
|---|---|---|---|---|
| 1 | `P0113` | `Intake Air Temperature Sensor 1 Circuit High Bank 1` | `labs/semantic/SAE.md:1313` | none |
| 2 | `P0118` | `Engine Coolant Temperature Sensor 1 Circuit High` | `labs/semantic/SAE.md:1318` | none |
| 3 | `P0201` | `Injector Circuit/Open - Cylinder 1` | `labs/semantic/SAE.md:1473` | none |
| 4 | `P0202` | `Injector Circuit/Open - Cylinder 2` | `labs/semantic/SAE.md:1474` | none |
| 5 | `P0203` | `Injector Circuit/Open - Cylinder 3` | `labs/semantic/SAE.md:1475` | none |
| 6 | `P0204` | `Injector Circuit/Open - Cylinder 4` | `labs/semantic/SAE.md:1476` | none |
| 7 | `P0205` | `Injector Circuit/Open - Cylinder 5` | `labs/semantic/SAE.md:1477` | none |
| 8 | `P0206` | `Injector Circuit/Open - Cylinder 6` | `labs/semantic/SAE.md:1478` | none |
| 9 | `P0606` | `Control Module Processor` | `labs/semantic/SAE.md:2346` | `EF-004` (`GATING`, `ecu_fault.json:229-233`), `EF-005` (`SUGGESTIVE`) |
| 10 | `P0128` | `Coolant Thermostat (Coolant Temperature Below Thermostat Regulating Temperature)` | `labs/semantic/SAE.md:1338-1339` | none (`OV-002` carries only `P0217`, `overheating.json:68-73`) |

Other-rules command (returns only `EF-003`, `EF-004`, `EF-005`):

```powershell
C:/4DApp/.venv/Scripts/python.exe -c "import glob,json; codes={'P0113','P0118','P0201','P0202','P0203','P0204','P0205','P0206','P0606','P0128'}; [print(p,r['rule_id'],[c for ev in r.get('dtc_evidence',[]) for c in ev.get('dtc_codes',[]) if c in codes]) for p in sorted(glob.glob('labs/comlab/registry/rules/*.json')) for r in json.load(open(p,encoding='utf-8')).get('rules',[]) if any(c in codes for ev in r.get('dtc_evidence',[]) for c in ev.get('dtc_codes',[]))]"
```

## Q2

Only 1 of the 10 codes (`P0606`) names the Engine Control Unit (ECU).
The other 9 codes name a sensor circuit (2 codes), an injector circuit (6 codes), or a coolant thermostat (1 code).
`EF-003`'s `display_name` (`"Closed-loop fuel control off: fuel trims frozen"`, `ecu_fault.json:128`) and `fault_family` (`"ecu_fault"`, `ecu_fault.json:126`) do not fit any of those 9 codes.

| Code | What the code names | DTCLab routing tag (`routing_tag_map.yaml`) | Does `EF-003` text fit? |
|---|---|---|---|
| `P0113` | Sensor circuit (IAT sensor 1 circuit high, bank 1) | `LEAN_HISTORY` (`routing_tag_map.yaml:22-24`) | **No.** It names an intake air temperature circuit, not an ECU fault. Trims at `0` with `CL` status do not prove closed loop is off. |
| `P0118` | Sensor circuit (ECT sensor 1 circuit high) | `THERMAL_HISTORY` (`routing_tag_map.yaml:27-29`) | **No.** It names a coolant temperature sensor circuit, not an ECU fault. A high ECT reading can trigger open loop on some cars, but the code alone does not prove it when fuel status says `CL`. |
| `P0128` | Component (coolant thermostat below regulating temperature) | `THERMAL_HISTORY` (`routing_tag_map.yaml:27-29`) | **No.** It names a thermostat or slow warm-up, not an ECU fault. |
| `P0201` | Circuit (injector circuit/open, cylinder 1) | `INJECTOR_HISTORY` (`routing_tag_map.yaml:62-64`) | **No.** An open injector circuit can be wiring, connector, injector coil, or ECU driver. Calling it an ECU fault blames the most expensive part first. |
| `P0202` | Circuit (injector circuit/open, cylinder 2) | `INJECTOR_HISTORY` (`routing_tag_map.yaml:62-64`) | **No.** Same reason as `P0201`. |
| `P0203` | Circuit (injector circuit/open, cylinder 3) | `INJECTOR_HISTORY` (`routing_tag_map.yaml:62-64`) | **No.** Same reason as `P0201`. |
| `P0204` | Circuit (injector circuit/open, cylinder 4) | `INJECTOR_HISTORY` (`routing_tag_map.yaml:62-64`) | **No.** Same reason as `P0201`. |
| `P0205` | Circuit (injector circuit/open, cylinder 5) | `INJECTOR_HISTORY` (`routing_tag_map.yaml:62-64`) | **No.** Same reason as `P0201`. |
| `P0206` | Circuit (injector circuit/open, cylinder 6) | `INJECTOR_HISTORY` (`routing_tag_map.yaml:62-64`) | **No.** Same reason as `P0201`. |
| `P0606` | ECU (control module processor) | `ECU_INTERNAL_HISTORY` (`routing_tag_map.yaml:150-152`) | **Partly.** It names the ECU, but `EF-004` already gates directly on `P0606` (`ecu_fault.json:229-233`). Frozen trims and closed loop off are not required to report `P0606`. |

**Runtime probe behaviour.** The probe uses the healthy base from `C:/4DApp/recheck/scratch/preauth/probe.py`.
Its inputs are `hc=15`, `co=0.05`, `co2=15.2`, `o2=0.2`, `nox=20`, `lambda=1.0`, `rpm=800`, `ect=90`, `stft=0`, `ltft=0`, and `fuel_status="CL"`.
Freeze-frame `fuel_system_status` also uses `"CL"`.

| Code | Live `obd_fuel_sys_status` | Freeze-frame `fuel_system_status` | Verdict | Confidence | Headline |
|---|---|---|---|---|---|
| none | `CL` | absent | `NF-001` | `0.93` | `No fault found: clean combustion` |
| `P0113` | `CL` | `CL` | `EF-003` | `0.80` | `Closed-loop fuel control off: fuel trims frozen` |
| `P0118` | `CL` | `CL` | `EF-003` | `0.80` | `Closed-loop fuel control off: fuel trims frozen` |
| `P0128` | `CL` | `CL` | `EF-003` | `0.80` | `Closed-loop fuel control off: fuel trims frozen` |
| `P0201`–`P0206` (each) | `CL` | `CL` | `EF-003` | `0.80` | `Closed-loop fuel control off: fuel trims frozen` |
| `P0606` | `CL` | `CL` | `EF-004` | `0.95` | `Engine control unit internal fault` |
| `P0113`, `P0118`, `P0128`, `P0201` | `OL_FAULT` | `OL_FAULT` | `OPTIMAL_HEALTH` (abstained) | `0.00` | `The readings match no known fault or healthy pattern, but the ECU stored <code>` |
| `P0128` | `OL_FAULT` | `CL` | `EF-003` | `0.80` | `Closed-loop fuel control off: fuel trims frozen` |
| `P0128` | `CL` | `OL_FAULT` | `EF-003` | `0.80` | `Closed-loop fuel control off: fuel trims frozen` |
| `P0606` | `OL_FAULT` | `OL_FAULT` | `EF-004` | `0.95` | `Engine control unit internal fault` |

The confidence `0.80` equals `EF-003`'s `base_weight` (`0.75`) plus one `SUGGESTIVE` DTC row (`0.05`).
In `labs/comlab/registry/integration_shim.py:487-518`, `_open_loop()` returns `True` for `{"OL", "OL_DRIVE", "OL_FAULT"}`.
That guard blocks live trims only.
It falls back to freeze-frame trims.
So `EF-003` abstains when both statuses say `OL_FAULT`.
It fires whenever either status says `CL` with trims in `[-1.0, 1.0]`.
It never checks that `fuel_system_status` is open loop.
At `labs/comlab/registry/integration_shim.py:1417-1423`, `_zero_trims_alone` blocks `EF-003` only when no DTC or `lambda_perception_delta` row matches.
At `labs/comlab/registry/integration_shim.py:1446-1462`, `_strict_support` exempts `EF-004` on `NORMAL_OPERATION`.

Probe command: inline Python importing `ui_payload` and `wired.composition` from `C:/4DApp/.agy/T-AUD-1125` (same setup as `C:/4DApp/recheck/scratch/preauth/probe.py`), looping over `[None, "P0113", "P0118", "P0128", "P0201", "P0202", "P0203", "P0204", "P0205", "P0206", "P0606"]` in `CL` and `OL_FAULT`.

## Q3

The three sources disagree on the set of `EF-003` cases:

- `apps/wired/v7/data/cases_petrol_v7.csv` has **314** rows (**293** `viable`), **31** with `expected_fault_family == "ecu_fault"`, **17** with `expected_fault_code == "EF-003"`, and **4** with `expected_fault_code == "EF-004"`.
- `labs/comlab/registry/rules/ecu_fault.json:190-208` lists **17** IDs in `EF-003.passes_cases`, but 4 differ from `v7`.
- `labs/comlab/registry/corpus_curated.csv` has **252** rows (**28** with `expected_top_fault_family == "ecu_fault"`) and has no `expected_fault_code` column.

Count command:

```powershell
C:/4DApp/.venv/Scripts/python.exe -c "import csv,json; cur=list(csv.DictReader(open('labs/comlab/registry/corpus_curated.csv',encoding='utf-8'))); v7=list(csv.DictReader(open('apps/wired/v7/data/cases_petrol_v7.csv',encoding='utf-8'))); p=json.load(open('labs/comlab/registry/rules/ecu_fault.json',encoding='utf-8'))['rules'][2]['passes_cases']; v3={r['case_id'] for r in v7 if r.get('expected_fault_code')=='EF-003'}; print('cur',len(cur),'cur_ef',sum(r.get('expected_top_fault_family')=='ecu_fault' for r in cur),'v7',len(v7),'viable',sum(r.get('tag')=='viable' for r in v7),'v7_ef',sum(r.get('expected_fault_family')=='ecu_fault' for r in v7),'v7_ef3',len(v3),'v7_ef4',sum(r.get('expected_fault_code')=='EF-004' for r in v7),'passes',len(p),'only_passes',sorted(set(p)-v3),'only_v7',sorted(v3-set(p)))"
```

Every `v7` row in the table below carries `"synthetic"` as its sole `provenance_flags_json` value (pointing to absent `cases/cases_petrol_master_v5.csv`), except `era3_020` which is `"observed"` (`cases_petrol_era_v1.csv:era3_020`).

### Corpus rows labelled `EF-003` in `cases_petrol_v7.csv` (17 rows)

Code breakdown across those 17 rows: 6 empty (`[]`), 6 `P0201`, 4 `P0113`, 1 `P0171`.
Zero rows carry `P0118`, `P0128`, `P0202`–`P0206`, or `P0606`.

| Case ID | `v7` line | `curated` line | DTCs | `stft/ltft` | `gas_λ/obd_λ` | `ff` status | In `passes_cases`? | Provenance |
|---|---|---|---|---|---|---|---|---|
| `CASE-039` | 87 | absent | `[]` | `-10.0/5.0` | `0.9/` | blank | no | `synthetic` |
| `CSV-043` | 102 | 9 | `["P0113"]` | `0.0/0.0` | `1.0/1.0` | `CL` | yes | `synthetic` |
| `CSV-045` | 103 | 10 | `["P0201"]` | `0.0/0.0` | `1.05/1.0` | `CL` | yes | `synthetic` |
| `CSV-125` | 136 | 106 | `["P0201"]` | `-8.0/-5.0` | `0.95/0.96` | `CL` | yes | `synthetic` |
| `CSV-126` | 137 | 107 | `["P0201"]` | `-10.0/-7.0` | `0.94/0.95` | `CL` | yes | `synthetic` |
| `ECU-002` | 143 | 30 | `["P0113"]` | `0.0/0.0` | `1.01/1.0` | `CL` | yes | `synthetic` |
| `ECU-003` | 144 | 31 | `["P0201"]` | `0.0/0.0` | `1.02/1.0` | `CL` | yes | `synthetic` |
| `ECU-009` | 147 | 34 | `[]` | `0.0/0.0` | `0.91/1.0` | blank | yes | `synthetic` |
| `EXP-N005` | 152 | 114 | `[]` | `0.0/0.0` | `1.0/1.0` | blank | yes | `synthetic` |
| `EXP-N018` | 165 | absent | `[]` | `0.0/0.0` | `0.88/` | blank | no | `synthetic` |
| `EXP-N019` | 166 | absent | `[]` | `0.0/0.0` | `1.15/` | blank | no | `synthetic` |
| `TC-021` | 243 | 36 | `["P0171"]` | `0.0/0.0` | `0.916/1.15` | `CL` | yes | `synthetic` |
| `YAML-CSV43` | 253 | 64 | `["P0113"]` | blank | `1.0/1.0` | `CL` | yes | `synthetic` |
| `YAML-CSV45` | 254 | 65 | `["P0201"]` | blank | `1.05/1.0` | `CL` | yes | `synthetic` |
| `YAML-RULE_NOx_1` | 277 | absent | `[]` | blank | `1.0/` | blank | no | `synthetic` |
| `YAML-TC22` | 282 | 54 | `["P0113"]` | blank | `1.0/` | `CL` | yes | `synthetic` |
| `YAML-TC47` | 286 | 58 | `["P0201"]` | blank | `1.0/` | `CL` | yes | `synthetic` |

Note two label anomalies in those 17 rows:
- `CSV-125` (`-8.0/-5.0`) and `CSV-126` (`-10.0/-7.0`) do not have trims near zero, yet both sit in `EF-003.passes_cases`.
- `YAML-RULE_NOx_1` carries no DTC, no trims, and a rule-text note (`NOx Rule: IF NOx > 300 ppm AT LOAD AND λ > 1.05`).

### Other rows in `EF-003.passes_cases` or carrying an EF-003 DTC (7 rows)

| Case ID | `v7` line | `curated` line | `v7` family/code | `curated` family | DTCs | `stft/ltft` | In `passes_cases`? |
|---|---|---|---|---|---|---|---|
| `CSV-072` | 107 | 14 | `ecu_fault/EF-004` | `ecu_fault` | `["P0606"]` | `0.0/0.0` | yes |
| `YAML-CSV72` | 259 | 69 | `ecu_fault/EF-004` | `ecu_fault` | `["P0606"]` | blank | yes |
| `case_027` | 310 | 222 | `ecu_fault/EF-004` | `ecu_fault` | `["P0606"]` | `2.0/1.0` | yes |
| `EXP-N027` | 173 | 131 | `rich_mixture/RM-001` | `ecu_fault` (`Electric_Thermostat_Stuck_Open`) | `["P0128"]` | `-10.0/-5.0` | yes |
| `era3_020` | 56 | absent | `ecu_fault/EF-004` | absent | `["P0606"]` | `0.0/0.0` | no |
| `CASE-023` | 71 | 183 | `rich_mixture/RM-001` | `rich_mixture` | `["P0128"]` | `-8.0/-5.0` | no |
| `EXT-217` | 193 | 149 | `rich_mixture/RM-001` | `rich_mixture` | `["P0128"]` | `-10.0/-8.0` | no |

Across all 314 `v7` rows, the EF-003 code counts are: `P0113`: 4, `P0118`: 0, `P0128`: 3, `P0201`: 6, `P0202`–`P0206`: 0 each, `P0606`: 4.

## Q4

### Proposed `EF-003` DTC list

Set `EF-003`'s `dtc_evidence` to **`[]`** (remove all 10 codes).
`EF-003` then stays reserved for frozen trims with a `lambda_perception_delta` contradiction (`ecu_fault.json:130-165`) or the C3 `processor_reference_fault` gate (`integration_shim.py:831-837`).
`P0606` does not need to stay in `EF-003`, because `EF-004` already gates on `P0606` (`ecu_fault.json:229-233`).

### Destination for each removed code

Follow the `SF-010` precedent (`labs/comlab/registry/rules/sensor_fault.json:523-552`).
A code-backed rule has empty `chemistry_evidence`, empty `obd_evidence`, and `GATING` `any_match` on its DTC list.
It names only what the code measures.
Until a new rule exists, the fallback no-rule text names the stored code and its circuit or component.
It does not claim an ECU fault or closed loop off.

| Removed code(s) | Destination rule | Current rule exists? | Fallback no-rule text (if no rule yet) |
|---|---|---|---|
| `P0606` | `EF-004` (`ecu_fault.json:215-248`) | **Yes** (`GATING`, `0.95` on healthy gas) | not needed |
| `P0113` | New `SF-011` in `sensor_fault.json` (IAT sensor 1 circuit high, bank 1) | No | `"The ECU stored P0113 (intake air temperature sensor 1 circuit high, bank 1). Check sensor, wiring, and connector. This code does not prove an ECU fault."` |
| `P0118` | New `SF-012` in `sensor_fault.json` (ECT sensor 1 circuit high) | No | `"The ECU stored P0118 (engine coolant temperature sensor 1 circuit high). Check sensor, wiring, and connector. This code does not prove an ECU fault."` |
| `P0128` | New `OV-005` in `overheating.json` or cooling/thermal rule (coolant temperature below regulating temperature) | No | `"The ECU stored P0128 (coolant thermostat: temperature below regulating temperature). Check thermostat, coolant level, and ECT reading. This code does not prove an ECU fault."` |
| `P0201`–`P0206` | New `IF-005` (or injector-circuit rule family) covering `P0201`–`P0206` (cylinder 1–6 injector circuit/open) | No | `"The ECU stored P020x (injector circuit/open, cylinder x). Check injector coil, wiring, connector, and ECU driver. The code alone does not isolate the ECU."` |

The total count is 10 codes (below the ~20-code slice cap), so the fix splits cleanly by change type instead of code count.

Proposed row:
- **Goal:** Remove all 10 DTC codes from `EF-003` in `ecu_fault.json`. Then `P0113`, `P0118`, `P0128`, and `P0201`–`P0206` stop emitting `EF-003` (`"Closed-loop fuel control off: fuel trims frozen"`) in `CL`. Update `EF-003`'s `description` to remove those code claims. Gate `EF-003` so it does not claim closed loop is off when `fuel_system_status` is `CL`.
- **Pass line:** On the `preauth/probe.py` healthy base with `CL` and trims `0`, none of `P0113`, `P0118`, `P0128`, or `P0201`–`P0206` returns `EF-003`. `P0606` still returns `EF-004`. `TC-021` (with `lambda_perception_delta`) and `ECU-009` still pass `EF-003` tests.
- **Files:** `labs/comlab/registry/rules/ecu_fault.json`, `labs/comlab/registry/integration_shim.py`, `labs/comlab/registry/tests/test_ecu_fault_rules.py`, and one new regression test file.
- **Tier:** 2

Proposed row:
- **Goal:** Add code-backed rules (following `SF-010` in `sensor_fault.json:523-552`) for the 9 removed non-ECU codes. Those codes are `P0113` (IAT sensor circuit high), `P0118` (ECT sensor circuit high), `P0128` (coolant thermostat below regulating temperature), and `P0201`–`P0206` (injector circuit/open, cylinders 1–6). Each rule names only the circuit or component that the code measures.
- **Pass line:** On the `preauth/probe.py` healthy base in `CL`, each of the 9 codes returns its own code-backed rule. None returns `OPTIMAL_HEALTH` or `EF-003`. Each `display_name` names the sensor circuit, thermostat, or injector circuit.
- **Files:** `labs/comlab/registry/rules/sensor_fault.json`, `labs/comlab/registry/rules/overheating.json`, `labs/comlab/registry/rules/ignition_fault.json` (or new `injector_circuit` rule file if Cowork prefers a separate family), and matching rule tests.
- **Tier:** 2

Proposed row:
- **Goal:** Realign `EF-003.passes_cases` and corpus labels for the mismatched synthetic rows found in Q3. Those rows are `CSV-072`, `YAML-CSV72`, `case_027` (`EF-004` in `v7`), and `EXP-N027` (`RM-001` in `v7` vs `ecu_fault` in `corpus_curated.csv`). Also realign `CSV-125` and `CSV-126` (non-zero trims in `EF-003.passes_cases`) and `YAML-RULE_NOx_1` (no DTC, no trims).
- **Pass line:** Every case ID in `EF-003.passes_cases` matches an `EF-003` row in `cases_petrol_v7.csv` with trims in `[-1.0, 1.0]` (or blank). `EXP-N027` carries consistent family labels across `cases_petrol_v7.csv` and `corpus_curated.csv`.
- **Files:** `labs/comlab/registry/rules/ecu_fault.json`, `apps/wired/v7/data/cases_petrol_v7.csv`, `labs/comlab/registry/corpus_curated.csv`.
- **Tier:** 1
