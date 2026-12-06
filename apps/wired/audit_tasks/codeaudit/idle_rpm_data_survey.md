# Survey T-AUD-125 (read-only)

## 1. build_vref_db.py (C:/4DApp/repo/labs/vinlab/tools/build_vref_db.py)
Input paths:
- :34-38 `DBS_ROOT_ENV = os.environ.get("DBS_ROOT")` ... `PETROL_CSV = DBS_ROOT / "docs" / "vehicles_petrol_specimens.csv"`; :39 `CSV_ENCODING = "iso-8859-1"`; :31 `OVERRIDES_YAML = ROOT / "tools" / "vref_manual_overrides.yaml"`; :32 `OUT_DB = ROOT / "vinlab" / "data" / "vref.db"`. Also TecDoc MySQL (:44-48).
- :824-825 `with open(PETROL_CSV, encoding=CSV_ENCODING) as fh: reader = csv.DictReader(fh, delimiter=";")`
Column mapping (:859-873, within `csv_fields`):
- V10 normal idle: :862 `"idle_rpm_low": "V10_idle_rpm_low",`
- V11 high idle: :861 `"target_rpm_u2": "V11_idle_rpm_high",`  (so DB field target_rpm_u2 = V11 high idle)
- U.2 noise speed: :871 `"noise_rpm": "U2_noise_rpm",`
- P.4 rated: :854 `rated_rpm = _safe_float(row.get("P14_rated_rpm", ""))`; :853 `engine_code = (row.get("P15_engine_code", "") or "").strip()`; :855-856 appended to `rated_rpm_by_engine[engine_code]` if `0 < rated_rpm < 100000`; :891-894 `entry["rated_rpm"] = int(round(_median(rated_vals)))`
- Gates: :829-831 petrol only (`P13_fuel_code` == "P"); values kept if `0 < v < 100000` (:878). Bucket key (brand D1_make, displacement P11 rounded to 100cc, euro) :851; bucket medians override entry values :917-918 `if field_name in ("target_rpm_u2", "idle_rpm_low", "noise_rpm"): entry[field_name] = int(round(_median(vals)))`
`target_rpm_u2` written:
- schema :115 `target_rpm_u2            INTEGER,`; INSERT_ROW :138; manual YAML default :675 `"target_rpm_u2": int(e.get("target_rpm_u2", 2500)),`; CSV bucket median :861/:917-918; row insert :1040 `e.get("target_rpm_u2"),`.
- Read by decoder: C:/4DApp/repo/labs/vinlab/vinlab/decoder.py:418 `target_rpm_u2 = db_dict.get("target_rpm_u2")`.
(The default 2500 at :675 means target_rpm_u2 is filled from YAML for entries without CSV data; see section 3 for actual counts.)

## 2. Source CSV statistics: NOT FOUND
Paths tried:
- `$DBS_ROOT` is empty in my shell: `echo DBS_ROOT=$DBS_ROOT` -> `DBS_ROOT=`
- `ls -la D:/4DLab/4DLabV2/DBS/docs/vehicles_petrol_specimens.csv` -> `ls: cannot access ... No such file or directory`
- `ls D:/` -> `ls: cannot access 'D:/': No such file or directory`; `ls E:/` -> `ls: cannot access 'E:/': No such file or directory` (drives D: and E: do not exist in this environment)
- `find /c/4DApp -iname "*petrol_specimens*"` -> no hits (only .md/.py files mention V10_idle_rpm_low: external_research/IDLE_RPM_SOLUTION.md, recheck/T-VINA-*/ copies of build_vref_db.py and BUILD_DATA_SOURCES.md)
So row count / fill rate / min-median-max / implausible counts on V10, V11, U2, P14 source columns: NOT FOUND (file absent). Section 3 gives the derived per-engine values only (these are bucket medians, not raw rows).

## 3. Built vref DB
Path: C:/4DApp/repo/labs/vinlab/vinlab/data/vref.db (352256 bytes, mtime Dec 6 18:25; table engine_ref). Script: C:/4DApp/recheck/scratch/t125_db.py, run `C:/4DApp/.venv/Scripts/python.exe -I t125_db.py <db>` (opened mode=ro). Output:
```
== vref.db   rows 1308 (distinct engine_code 1308)
idle_rpm_low  (V10) nonnull 45  fill% 3.44 min 600  med 704    max 1008 implausible(<400 or >1500) 0
target_rpm_u2 (V11) nonnull 72  fill% 5.5  min 2427 med 2500.0 max 3250 implausible(<1500 or >4000) 0
noise_rpm     (U.2) nonnull 55  fill% 4.2  min 2500 med 3750.0 max 4950 implausible(<1000 or >9000) 0
rated_rpm     (P.4) nonnull 28  fill% 2.14 min 4900 med 5900.0 max 7800 implausible(<1000 or >9000) 0
```
Second file C:/4DApp/repo/labs/vinlab/vinlab/data/vref_db1.db (28672 bytes, Nov 2; older, no rated_rpm column): rows 68; idle_rpm_low 41 (60.29%), target_rpm_u2 68 (100%, min 2427 med 2500 max 3250), noise_rpm 55 (80.88%, min 2500 med 3750 max 4950), rated_rpm ABSENT.
Note: the 72 non-null target_rpm_u2 in vref.db (min 2427, med 2500) match the distribution of the 68-row older file; the source of each value (YAML default 2500 vs CSV median) is not distinguishable from the DB.

## 4. DNA stress_idle_rpm_target
Definitions:
- C:/4DApp/repo/labs/comlab/comlab/schemas/ingestion.py:103: `stress_idle_rpm_target: int = Field(ge=2800, le=5000)  # lld: §3.2` (required, no default)
- C:/4DApp/repo/labs/obdlab/obdlab/schemas/dna_view.py:68: `stress_idle_rpm_target: int | None = Field(default=None)        # wiki: OBD_VOCABULARY.md §3.2 — per-vehicle stress RPM`
- C:/4DApp/repo/labs/vinlab/vinlab/models.py:215: `stress_idle_rpm_target: int = 3000` ; :297 `stress_idle_rpm_target=payload["stress_idle_rpm_target"],` (from_json reader)
Non-test writers (command: `grep -rn stress_idle_rpm_target labs apps` excluding tests):
- C:/4DApp/repo/labs/vinlab/vinlab/decoder.py:720-726 `_stress_idle_rpm_target = stress_idle_rpm(euro=..., induction=..., fuel_delivery=..., displacement=..., horizon=horizon)`; :743 `stress_idle_rpm_target=_stress_idle_rpm_target,` (the only producer)
- C:/4DApp/repo/labs/vinlab/vinlab/overlay/stress_rpm.py:19-50: fixed table by euro/induction/fuel/displacement: EURO_1 NA -> 3000; EURO_2/3 NA <2.0L -> 3500; EURO_3/4 NA >=2.0L -> 4000; EURO_4/5 turbo -> 4000; EURO_5/6 GDI -> 4500; fallback by horizon LEGACY 3000 / ADAPTIVE 3500 / else 4000.
- Is it filled today and from what: yes, always (int, default 3000); computed from euro + induction + fuel delivery + displacement + horizon only. It does not use V10, V11, U2 or P14 values (grep of stress_rpm.py: no reference to target_rpm_u2/noise_rpm/rated_rpm).
- The decoder reads vref fields (decoder.py:416-428: `rated_rpm = db_dict.get("rated_rpm")`, `target_rpm_u2 = db_dict.get("target_rpm_u2")`, `idle_rpm_low = ...`, `noise_rpm = ...`) and rated_rpm goes into VinDNA (decoder.py:746 `rated_rpm=_rated_rpm`).
Readers:
- C:/4DApp/repo/apps/wired/wired/composition.py:693 `stress_idle_rpm_target=vin_dna.get("stress_idle_rpm_target"),` (copies into ObdLabDnaView)
- C:/4DApp/repo/labs/obdlab/obdlab/core/state_bucketing.py:104-111: if cond value == "stress_idle_rpm_target", `value = getattr(dna_view, raw_value, None)`; returns False if dna_view or value is None. Docstring :46 `4. STRESS_IDLE — RPM ≈ stress_idle_rpm_target ±10%, load 10–60%`
- C:/4DApp/repo/labs/obdlab/obdlab/config/obd_translation_rules.yaml:35 `value: "stress_idle_rpm_target"`, `tolerance_pct: 10`, load BETWEEN [10.0, 60.0]
- comlab ingestion.py:103 validates range 2800-5000 on inbound DNA; models.py:297 reconstitutes from JSON.
- dnalab: only test files reference the field (labs/dnalab/tests/conftest.py:55, unit/test_assembly.py:26, unit/test_vehicledna_roundtrip.py:38); no non-test dnalab code reference.
- Docs (not code): repo/Vault/_vocabulary/OBD_VOCABULARY.md:148-151 (range 2800-5000), SEMANTIC_CONTRACT.md:382.

## 5. Coverage by engine code
Source CSV absent, so per-source-row coverage NOT FOUND. In built vref.db (each row = one distinct engine_code, 1308):
- noise_rpm (U.2) filled: 55 codes; rated_rpm (P.4) filled: 28 codes
- either filled: 62 codes; both filled: 21; neither: 1246 (of 1308)
Commands: `select count(distinct engine_code) from engine_ref where noise_rpm is not null or rated_rpm is not null` -> 62; `... noise_rpm is not null and rated_rpm is not null` -> (21,); `... both null` -> (1246,).
