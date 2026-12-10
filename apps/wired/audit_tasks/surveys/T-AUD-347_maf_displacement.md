# T-AUD-347 — MAF per-displacement survey (CK0646, CK0447)

Read-only survey on branch `audit-T-AUD-347` (HEAD `513279af`). All paths are from `C:/4DApp/repo`. All Python ran
with `C:/4DApp/.venv/Scripts/python -I`.

Headline: **no engine displacement reaches the rule engine today.** VINLab decodes it and the wired composition
holds it in `vin_dna`, but `SessionMetadata`, the sanitized payload and `_Observation` carry no displacement field.
The build must open that path before any per-litre gate can work.

## Q1 Source

| source | evidence | default when unknown |
|---|---|---|
| VINLab `VinDNA` dataclass | `labs/vinlab/vinlab/models.py:193`: `engine_displacement_liters: float = 0.0` | `0.0` |
| VINLab decoder, CSV engine row | `labs/vinlab/vinlab/decoder.py:299`: `displacement = 0.0`; `:304`: `csv_disp = engine_row.get("engine_displacement", "").strip()` | `0.0` when no row or no value |
| VINLab decoder, vref.db (wins) | `labs/vinlab/vinlab/decoder.py:382-386`: `# displacement — vref.db is authoritative (displacement_cc)` … `displacement = disp_cc / 1000.0` | keeps the CSV value |
| decoder assembly | `labs/vinlab/vinlab/decoder.py:736`: `engine_displacement_liters=_engine_displacement_liters,` | — |
| DNALab | `labs/dnalab/dnalab/models.py:74`: `"vin_dna": self.vin_dna.to_json_payload(),` — it wraps VINLab's `VinDNA` and adds no displacement logic (`git grep -n "engine_displacement" -- labs/dnalab/dnalab` prints nothing outside the wrapper) | inherits `0.0` |
| COMLab inbound schema | `labs/comlab/comlab/schemas/ingestion.py:92`: `engine_displacement_liters: float = Field(gt=0, le=10.0)  # lld: §3.2` — on COMLab's `VinDNA`, inside `VehicleDNA` | none: a `0.0` fails validation (`gt=0`) |
| wired fallback (VIN undecodable) | `apps/wired/wired/composition.py:753`: `"engine_displacement_liters": 2.0,` in `_build_fallback_vin_dna` | **fabricated `2.0`** |
| wired GASLab view | `apps/wired/wired/composition.py:536`: `engine_displacement_liters=float(vin_dna.get("engine_displacement_liters") or 2.0),` | **fabricated `2.0`** |
| wired OBDLab view | `apps/wired/wired/composition.py:667-668`: `float(vin_dna.get("engine_displacement_liters") or 0.0)` / `or None,` | `None` (correct absence) |

The UI does not send a displacement; it only displays the decode (`apps/ui/app.py:342`:
`f"{dna.engine_displacement_liters}L {dna.cylinder_count}cyl "`). `diagnose()` decodes the VIN itself
(`apps/wired/wired/composition.py:175`: `vin_dna = _as_dict(decode_vin(vin).to_json_payload())`).

Consequence for the build: a displacement of `0.0` (decoder unknown) and `2.0` (wired fallback) are both "unknown".
Only the decoder value from a successful decode, when `> 0`, is a measurement.

Cylinder count (for T-AUD-356, note only): yes, it is available and it already reaches COMLab —
`labs/vinlab/vinlab/models.py:194`: `cylinder_count: int = 0`; `apps/wired/wired/composition.py:431`:
`cylinder_count=int(vin_dna.get("cylinder_count") or 4),`;
`labs/comlab/comlab/core/lab_pipeline_aggregator.py:554`: `"cylinder_count": request.metadata.cylinder_count,`.

## Q2 Path

Functions on the path, in call order:

1. `apps/wired/wired/composition.py:142` `diagnose()` → `:158` `_diagnose()`: `vin_dna` holds
   `engine_displacement_liters` (from `decode_vin` at `:175`, `build_vehicle_dna` at `:178-180`, or
   `_build_fallback_vin_dna` at `:183`).
2. `apps/wired/wired/composition.py:421` `_build_metadata(vin_dna)` → `SessionMetadata(...)` at `:427-435`. It copies
   `cylinder_count` and `fuel_delivery_type`, **not displacement**. `SessionMetadata` has no displacement field
   (`labs/comlab/comlab/schemas/ingestion.py:147-153`: `session_id`, `vin_dna_string`, `resolved_horizon`,
   `cylinder_count`, …).
3. `apps/wired/wired/composition.py:234-245` builds `OrchestratorInboundRequest(metadata=metadata, …)` and does not
   set `vehicle_dna` (the field exists: `labs/comlab/comlab/schemas/ingestion.py:518`:
   `vehicle_dna: VehicleDNA | None = None`). So `request.vehicle_dna` is `None` on the wired path.
4. `labs/comlab/comlab/core/lab_pipeline_aggregator.py:480` → `_build_sanitized_payload` (`:535-565`). Its
   `"metadata"` dict holds `session_id`, `resolved_horizon`, `cylinder_count`, `degradation_mode`,
   `fuel_delivery_type` — **no displacement**.
5. `:486` `self._router.route(sanitized)` → `labs/comlab/comlab/core/fault_atlas_router.py:307` `route()` →
   `:316` `_v2_route_case_with_diagnostics(sanitized)`.
6. `labs/comlab/registry/integration_shim.py:1567` `route_case_with_diagnostics()` →
   `RegistryV2Router.route_case_with_diagnostics` (`:1467`) → `:1470` `obs = _build_observation(payload)`.
7. `labs/comlab/registry/integration_shim.py:540` `_build_observation` builds `_Observation` (`:569-574`) from
   `chemistry_state`, `dtcs`, `dtc_routing_tags`, and `obd_pids` = `_resolve_pid_from_payload(payload, pid)` for every
   pid in `_PID_DISPATCH` (`:565-567`). `_Observation` (`:260-274`) has only those four fields.

Answer: **no displacement value reaches `obs` today.** `git grep -n "displacement" -- labs/comlab/registry/integration_shim.py labs/comlab/comlab/core/lab_pipeline_aggregator.py`
prints nothing.

The `maf` pid itself resolves from the freeze frame:
`labs/comlab/registry/integration_shim.py:359`: `"maf": (("ff", "maf_gps"),),  # wiki: FreezeFrameRecord.maf_gps (g/s)`,
read by `_resolve_single_source` at `:447-453` (`ff = dtc.get("freeze_frame") or {}` … `val = ff.get(field)`).

## Q3 Consumers

Command: `git grep -n -i "maf" -- 'labs/comlab/registry/*.py' 'labs/comlab/registry/rules/*.json'` (tests and docs
excluded). Rule rows that read pid `maf` are exactly P0:

| rule | location | pid | operator | value | tier | register claim |
|---|---|---|---|---|---|---|
| LC-003 | `labs/comlab/registry/rules/lean_condition.json:121-124`: `"pid": "maf",` `"operator": "lt",` `"value": 3.5,` | `maf` | `lt` | 3.5 g/s | SUGGESTIVE | CK0447 (`claims_comlab.csv:349`, line 123) |
| SF-004 | `labs/comlab/registry/rules/sensor_fault.json:179-182`: `"pid": "maf",` `"operator": "ge",` `"value": 3.5,` | `maf` | `ge` | 3.5 g/s | SUGGESTIVE | CK0646 (`claims_comlab.csv:534`, line 181) |

Code that reads a MAF value (not pid `maf`; these read separate OBD channels and are **not** displacement gates):

| location | reads | operator / value | register claim |
|---|---|---|---|
| `integration_shim.py:320-323` | `_PID_DISPATCH` entries `maf_actual_calc_delta_pct_idle/_2500`, `maf_gps_idle/_2500` (source `obd`) | dispatch only | — |
| `integration_shim.py:692-717` `_sensor_dynamics_state` | `maf_delta_idle <= -15.0 and maf_delta_2500 <= -15.0` → `MAF_UNDERREAD`; `maf_gps_idle/_2500` only as presence | `le -15.0` % | CK0242, CK0243 |
| `integration_shim.py:750-754` `_lean_root_cause_state` | calc load, not MAF g/s: `if calc_load < 80.0 and tft_load > 0.0:` | `lt 80.0` % | CK0251 |
| `integration_shim.py:884`, `:890` | enum members `MAF_UNDERREAD` in a scoring set | — | — |
| `labs/comlab/registry/tools/render_case_library.py:611`, `:666-667` | `maf = case.get("maf", "")` for HTML display | none | — |

No rule row reads `maf_gps_idle` or `maf_gps_2500` as an `obd_evidence` pid (the grep above shows only the two
`"pid": "maf"` lines in `rules/*.json`).

Related register row: `apps/wired/audit_tasks/codeaudit/claims_comlab.csv:531`:
`CK0643,K3646,labs/comlab/registry/rules/sensor_fault.json,159,MAF idle baseline,~1,g/s per litre,curb idle,TYPICAL_RANGE,…`
— the SF-004 description already states the per-litre baseline that its gate does not use.

## Q4 Corpus

Case file: `apps/wired/v7/data/cases_petrol_v7.csv` (the only file in `apps/wired/v7/data/`; `run_suite.py:217`
reads `csv_path` with `csv.DictReader`). It has no displacement or cylinder-count column (column scan below).
The shim's `maf` comes from `dtc_raw_freeze_frame_json` → `maf_gps` (`apps/wired/v7/load_corpus.py:332-335`).

Command 1 (MAF fields):
```bash
C:/4DApp/.venv/Scripts/python -I -c "import csv,json,collections; rows=list(csv.DictReader(open('apps/wired/v7/data/cases_petrol_v7.csv',encoding='utf-8',newline=''))); ..."
```
Output:
```
rows 314
ff_rows 207            # rows with dtc_raw_freeze_frame_json; every one has maf_gps (ff_keys maf_gps: 207)
maf_gps_idle 24
maf_gps_2500 24
maf_actual_calc_delta_pct_idle 14
maf_actual_calc_delta_pct_2500 14
obd_ff_keys {}
displ_cols ['obd_per_cylinder_misfire_counts_json']   # no displacement column
```

Command 2 (displacement, decoded from each row's `vin` with `vinlab.decode`, as `composition.py:175` does):
```
displacement {'disp>0': 305, 'disp=0': 1, 'decode_error': 8}
confidence {'PARTIAL': 306}
cyl>0 305
ff_maf_by_displacement {'disp>0': 198, 'disp=0': 1, 'decode_error': 8}
ff_maf n 207 min 2.0 max 20.0 lt3.5 178 ge3.5 29
```
Breakdown by decode (`(litres, make, WMI, cylinders) count`):
```
(0.0, 'Volkswagen', 'WVW', 0) 1
(0.6, 'smart', 'WME', 3) 19
(1.5, 'Mercedes-Benz', 'WDD', 4) 17
(2.0, 'Mercedes-Benz', 'WDD', 4) 10
(3.0, 'BMW', 'WBA', 6) 259
```

Answer: 207 of 314 cases carry the MAF value the gates read (freeze-frame `maf_gps`); 24 also carry live
`maf_gps_idle`. No case carries a displacement column; 305 of 314 get a displacement `> 0` from the VIN decode
(1 decodes to `0.0`, 8 raise `VINDecodeError` and today get the fabricated `2.0`). 198 cases have both a freeze-frame
MAF and a decoded displacement `> 0`: that is the population the new gate runs over. All 306 decodes are `PARTIAL`
confidence. Of 207 MAF cases, 178 read `< 3.5` (LC-003's MAF leg true) and 29 read `>= 3.5` (SF-004's MAF leg true).

## Q5 Design

Sources (R4), rows of `labs/gaslab/audit_tasks/wikiaudit/sources.csv`:
- `sources.csv:17`: `S019,https://gearsmagazine.com/magazine/mass-air-flow-misconceptions/,Mass Air Flow Misconceptions!,Gears Magazine (ATRA),TRADE,sources/S019.md,2026-11-15`
  — `sources/S019.md:109`: "A common rule of thumb is that the MAF sensor’s grams of airflow per second (g/s) roughly
  equal the engine’s liter size." and `:112`: "On average, the rule of thumb was about 27% off the engine liter size.
  With two of the nine vehicles, the MAF was less than the liter size, and on seven of the nine, the MAF was more than
  the liter size."
- `sources.csv:18`: `S020,https://www.alldata.com/sites/default/files/file-attachments/maf_sensor_testing_110918.pdf,MAF Sensor Testing,ALLDATA,TRADE,sources/S020.md,2026-11-15`
  — `sources/S020.md:7`: "With the engine at idle, the MAF’s PID value should read anywhere from 2 to 7 grams/second
  (g/s) at idle and rise to between 15 to 25 g/s at 2500 rpm, depending on engine size."

**Formula.** `expected_idle_maf_gps = 1.0 g/s/L × displacement_L` (S019:109). The gate compares the ratio
`maf_per_litre = maf_gps / displacement_L` with fixed factors, so the rule JSON stays a scalar `OBDEvidence`
(`labs/comlab/registry/schema_v2.py:162-167`: `operator: Literal["lt", "le", "gt", "ge", "eq", "in_range"]`,
`value: float | None`) and needs no schema change.

**Factors (proposal).** Low `0.73`, high `1.27` = 1 ∓ 0.27, from S019:112 "about 27% off".
- LC-003 (under-read): `maf_per_litre lt 0.73` replaces `maf lt 3.5`.
- SF-004 (reading error): `maf_per_litre gt 1.27` replaces `maf ge 3.5`.
- Caveat for Cowork: 27 % is S019's **average** error over nine vehicles, not a bound; S019 says the rule of thumb
  "isn’t very useful". S020's 2-7 g/s span gives no per-litre factor. Choosing 0.73/1.27 is a ruling, not a measured
  value; if Cowork wants S020's span as a floor/ceiling too, that is an extra decision (`OPEN:` settle by a ruling row
  in `RULINGS.csv`).

What the proposal does on the 198-case population (command: same decode loop, counting both gates):
```
displacement L: {0.6: 19, 1.5: 17, 2.0: 10, 3.0: 152}
LC-003 maf<3.5: 170  maf<0.73*L: 109
SF-004 maf>=3.5: 28  maf>1.27*L: 41 {'lean_condition': 11, 'misfire': 9, 'rich_mixture': 9, 'sensor_fault': 6, 'catalyst_failure': 3, 'cam_timing': 2, 'exhaust_leak': 1}
```
So the MAF leg changes on many cases; the suite delta on the v7 run is `OPEN:` settle with
`cd apps/wired/v7 && C:/4DApp/.venv/Scripts/python run_suite.py` before and after the build.

**Where the computation lives.**
- Pure function in `labs/comlab/registry/integration_shim.py`:
  `def _maf_per_litre(maf_gps: float | None, displacement_l: float | None) -> float | None` — returns `None` when
  either input is `None`, or `displacement_l <= 0.0`; else `maf_gps / displacement_l`.
- Caller: `_build_observation` (`integration_shim.py:540`) adds `obd_pids["maf_per_litre"]` from
  `obd_pids["maf"]` and `payload["metadata"].get("engine_displacement_liters")`. `_audit_pid_coverage`
  (`:518-533`) raises for a rule pid missing from `_PID_DISPATCH`, so the build either adds a derived-source entry to
  `_PID_DISPATCH` or exempts derived pids in that audit — the build row must name one.
- Plumbing (Q2 gaps), each a one-field add:
  1. `SessionMetadata` (`labs/comlab/comlab/schemas/ingestion.py:147`): `engine_displacement_liters: float | None = Field(default=None, gt=0, le=10.0)`.
  2. `_build_metadata` (`apps/wired/wired/composition.py:421`): pass the decoder value, `None` when `<= 0`, and
     `None` when `vin_dna` came from `_build_fallback_vin_dna` (its `2.0` at `:753` is fabricated).
  3. `_build_sanitized_payload` (`labs/comlab/comlab/core/lab_pipeline_aggregator.py:551-557`): add
     `"engine_displacement_liters": request.metadata.engine_displacement_liters` to `"metadata"`.

**Absent or `0.0`.** `_maf_per_litre` returns `None`; `_check_obd_evidence` already returns `False` for `None`
(`integration_shim.py:607-614`: "Missing PID (`None`) is never satisfied — hard absence."). The MAF leg abstains;
no default litre value is ever used. The 8 `VINDecodeError` cases and the 1 `0.0` case of Q4 take this path.

`OPEN:` the freeze frame is captured at fault time, not necessarily at warm idle, and S019/S020 state the expectation
at idle. Whether the gate also needs a warm-idle check on `ff engine_rpm` / `coolant_temp_c` (and against which
idle-rpm source, e.g. `vin_dna` `idle_rpm_low/high`, `composition.py:670-671`) is a ruling for Cowork; settle by a
`RULINGS.csv` row. No number is proposed here (R4).

## Q6 Tests and register

Tests the build must add (all NEW, in `labs/comlab/registry/tests/test_t_aud_<build>_maf_per_litre.py`):

| test | asserts | mutant it kills |
|---|---|---|
| `test_maf_per_litre_ratio` | `_maf_per_litre(3.0, 2.0) == 1.5` | ratio inverted (`d / m`) or multiplied |
| `test_maf_per_litre_absent_displacement` | `_maf_per_litre(3.0, None) is None` | silent default litre (e.g. `or 2.0`) |
| `test_maf_per_litre_zero_displacement` | `_maf_per_litre(3.0, 0.0) is None` | `ZeroDivisionError`, or `> 0` check dropped |
| `test_maf_per_litre_absent_maf` | `_maf_per_litre(None, 2.0) is None` | `None` coerced to `0.0` (LC-003 would fire) |
| `test_lc003_small_engine_healthy_idle_not_fired` | 0.6 L, ff `maf_gps` 2.0 (ratio 3.33): LC-003 MAF leg false; under the old rule `2.0 < 3.5` was true | rule left on fixed `maf lt 3.5` |
| `test_lc003_underread_fires` | 3.0 L, `maf_gps` 2.0 (ratio 0.67 < 0.73): LC-003 MAF leg true | `lt` flipped to `gt`; factor typo |
| `test_sf004_large_engine_normal_not_fired` | 3.0 L, `maf_gps` 3.5 (ratio 1.17): SF-004 MAF leg false; old `ge 3.5` was true | rule left on fixed `maf ge 3.5` |
| `test_sf004_overreport_fires` | 1.5 L, `maf_gps` 2.0 (ratio 1.33 > 1.27): SF-004 MAF leg true | factor not applied |
| `test_maf_leg_abstains_without_displacement` | `_build_observation` with no `metadata.engine_displacement_liters`: `obs.obd_pids["maf_per_litre"] is None` | displacement read from a fallback |
| `test_metadata_carries_displacement` | `_build_metadata` on a decoded `vin_dna` (2.0 L) gives 2.0; on `_build_fallback_vin_dna(...)` gives `None` | fallback `2.0` passed through |
| `test_sanitized_payload_carries_displacement` | `_build_sanitized_payload(...)["metadata"]["engine_displacement_liters"]` equals the request value | plumbing dropped |

Existing test to update (not delete): `labs/comlab/registry/tests/test_sensor_fault_rules.py:147-155`
`test_maf_evidence` asserts `if obd.pid == "maf":`; it must accept `maf_per_litre`. No existing test pins the 3.5
value (`git grep -n '3\.5\|"maf"' -- labs/comlab/registry/tests/test_lean_condition_rules.py labs/comlab/registry/tests/test_sensor_fault_rules.py`
prints only line 153).

Register claims the build re-keys (`apps/wired/audit_tasks/codeaudit/claims_comlab.csv`):

| claim | row | today | after the build |
|---|---|---|---|
| CK0447 | `:349` `CK0447,K2954,labs/comlab/registry/rules/lean_condition.json,123,maf,< 3.5,g/s,"LC-003 LEAN_MIXTURE, SUGGESTIVE"` | fixed 3.5 g/s | `maf_per_litre < 0.73`, unit g/s per litre |
| CK0646 | `:534` `CK0646,K3651,labs/comlab/registry/rules/sensor_fault.json,181,maf,≥ 3.5,g/s,"SF-004, SUGGESTIVE"` | fixed 3.5 g/s | `maf_per_litre > 1.27`, unit g/s per litre |
| CK0643 | `:531` `MAF idle baseline,~1,g/s per litre,curb idle` | description only | becomes the claim the code now uses (line may move) |
| CK0183 | `:125` `labs/comlab/comlab/schemas/ingestion.py,352,MAF range,0.0 – 655.35,g/s,…consumer: SF-004` | consumer note | line shifts if `ingestion.py` gains the `SessionMetadata` field above line 352 |

Rulings: `labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv:25` (CK0447) and `:54` (CK0646) both read
`PARTLY,scale by displacement: about 1 g/s per litre at warm idle (S019); 2-7 g/s healthy span (S020),FIX`.
CK0242, CK0243, CK0251 (Q3) read other MAF quantities and are not re-keyed.
