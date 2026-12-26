# T-AUD-1135 — LC-002 and C5 Lean Root-Cause States Survey

Baseline: `826d2f40` (diff from `c5930e09` is empty on `labs/comlab/registry/integration_shim.py`, `labs/comlab/registry/rules/lean_condition.json`, `labs/comlab/registry/rules/vacuum_leak.json`, and `apps/wired/composition.py`; `apps/ui/ui_payload.py` differs only by a 16-line high-idle completeness check).

## Q1 — C5 states: gate, input and verdict

`_lean_root_cause_state` (`labs/comlab/registry/integration_shim.py:898-937`) returns one `LeanRootCauseState` (`integration_shim.py:249-255`) or `None`. It reads ten OBD columns mapped in `_OBS_PID_SOURCES` (`integration_shim.py:357-360`, `:376-382`): `stft_idle_pct`, `ltft_idle_pct`, `stft_2500_pct`, `ltft_2500_pct`, `stft_load_pct`, `ltft_load_pct`, `calc_load_wot_pct`, `wideband_lambda_wot`, `fuel_rail_pressure_load_kpa`, and `fuel_rail_pressure_desired_load_kpa`.

| C5 state | Gate (`integration_shim.py`) | Inputs that set it | Verdict at `c5930e09` / `826d2f40` |
|---|---|---|---|
| `None` | All ten columns are `None` (`:913-917`) | No C5 fields supplied | C5 inactive; healthy form baseline returns `NF-001 0.93` |
| `VACUUM_LEAK_TRIM_PATTERN` | All four idle/2500 trims present; `tft_idle >= 15.0 and tft_2500 <= 10.0 and (tft_idle - tft_2500) >= 15.0` (`:920-924`) | `stft_idle_pct`, `ltft_idle_pct`, `stft_2500_pct`, `ltft_2500_pct` | `LC-002 1.00` (healthy gas, lean gas, and lean gas with MAP 55 kPa); `EL-001 1.00` when `C4=LEAK` overrides C5 |
| `FUEL_DELIVERY_SHORTFALL` | `w_lambda`, `pressure`, `desired` all present; `w_lambda > 1.05 and pressure < 0.75 * desired` (`:926-929`) | `wideband_lambda_wot`, `fuel_rail_pressure_load_kpa`, `fuel_rail_pressure_desired_load_kpa` | `LC-002 1.00` (`A11 rail pressure`: 240 / 400 kPa, `wideband_lambda_wot=1.12`) |
| `MAF_UNDERREAD` | `calc_load`, `stft_load`, `ltft_load` all present; `calc_load < 80.0 and tft_load > 0.0` (`:931-935`) | `calc_load_wot_pct`, `stft_load_pct`, `ltft_load_pct` | `LC-002 1.00` (`A11 load trim +0.8`: `stft_load_pct=0.78`, `ltft_load_pct=0`, `calc_load_wot_pct=79`) |
| `SENSOR_HEALTH_UNPROVEN_ABSTAIN` | At least one C5 column present, and none of gates 1–3 pass (`:937`) | Partial or below-edge C5 inputs | C5 inactive (`c5_decisive=False`); healthy gas returns `NF-001 0.93`, or `OPTIMAL_HEALTH 0.00` when `_trims_contradict_health` blocks `NF-001` |

**Why every decisive C5 state returns `LC-002 1.00`.**

1. `c5_decisive` groups all three fault states together (`integration_shim.py:1265-1269`).
2. `c5_active_decisive` only excludes `CONTROL_REFERENCE_FAULT` and `_rich_side(obs)` (`integration_shim.py:1291-1293`), plus `C4SignalState.LEAK` (`integration_shim.py:1296-1299`).
3. The single `if c5_active_decisive:` branch (`integration_shim.py:1305-1311`) never inspects which C5 state fired. It boosts all six rules in `["LC-001", "LC-002", "LC-003", "VL-001", "VL-002", "VL-003"]` whose `GATING` OBD rows pass.
4. `_override_boost` (`integration_shim.py:1113-1128`) allows failing chemistry `GATING` rows (`:1119-1120`), blocks failing DTC `GATING` rows (`:1124-1125`), and returns `min(score_to_boost + 0.10, 1.0)` starting from `rule.base_weight` when `_score_rule_raw` returns `None` (`:1126-1128`).
5. Under healthy gas (`NORMAL_OPERATION`), `_score_rule_raw` returns `None` for all six rules, so ranking uses `base_weight + 0.10`:
   - `LC-002` (`lean_condition.json:110`, `base_weight: 0.91`, no `confidence_ceiling`): `min(0.91 + 0.10, 1.0) = 1.00` (wins).
   - `LC-001` (`lean_condition.json:62`, `base_weight: 0.85`): `0.85 + 0.10 = 0.95`.
   - `VL-001` (`vacuum_leak.json:43`, `base_weight: 0.8`, `confidence_ceiling: 0.85` at `:46`): `0.80 + 0.10 = 0.90` (report cap `0.85`).
   - `LC-003` (`lean_condition.json:164`, `base_weight: 0.75`): `0.75 + 0.10 = 0.85`.
   - `VL-002` (`vacuum_leak.json:89-94`): blocked by DTC `GATING` (`P0171`/`P0174`).
   - `VL-003` (`vacuum_leak.json:125-128`): blocked by OBD `GATING` (`map_kpa > 80.0`) at `integration_shim.py:1309`.
6. Under lean gas with `longft1=12`, `shrtft1=6`, and `map_kpa=55`, `LC-001` and `LC-002` tie at boosted score `1.00`, and `_tiebreak_key` (`integration_shim.py:1599-1607`) picks `LC-002` by higher `base_weight` (`0.91 > 0.85`).

**Corpus counts (`apps/wired/v7/data/cases_petrol_v7.csv`, 314 rows, 110 columns).**

- `None`: 278 rows.
- `SENSOR_HEALTH_UNPROVEN_ABSTAIN`: 29 rows.
- `VACUUM_LEAK_TRIM_PATTERN`: 7 rows (`PDF-HI-007`, `TC-048`, `YAML-CSV95` are `exhaust_leak` and return `EL-001 1.00` via `C4=LEAK`; `CASE-022`, `EXP-N011`, `case_003`, `case_016` return `LC-002 1.00`).
- `FUEL_DELIVERY_SHORTFALL`: 0 rows (`fuel_rail_pressure_desired_load_kpa` is absent from the CSV; 0 non-empty values).
- `MAF_UNDERREAD`: 0 rows (all 10 rows with `calc_load_wot_pct` sit in `86.4`–`94.2 %`).

Reproducing command for P1 and the C5 state verdicts (inline Python, no probe file written):

```powershell
$env:PYTHONPATH = "C:\4DApp\.agy\T-AUD-1135\labs\comlab;C:\4DApp\.agy\T-AUD-1135\labs\obdlab;C:\4DApp\.agy\T-AUD-1135\apps\wired;C:\4DApp\.agy\T-AUD-1135\apps\wired\v7;C:\4DApp\.agy\T-AUD-1135\apps\ui"
$env:PYTHONDONTWRITEBYTECODE = "1"
C:/4DApp/.venv/Scripts/python.exe -c "import glob,os,sys,logging; logging.disable(50); R='C:/4DApp/.agy/T-AUD-1135'; sys.path[:0]=[R+'/apps/ui',R+'/apps/wired/v7',R+'/apps/wired']+sorted(d for d in glob.glob(R+'/labs/*') if os.path.isdir(d)); import ui_payload as u; from wired import composition as c; import registry.integration_shim as s; B=dict(vin='',dna_module=False,use_decoded_dna=False,vin_confidence='NONE',gas_module=True,obd_module=True,dtc_module=False,active_number_of_banks=1,active_upstream_o2_type='NARROWBAND',triage_occurs_during='Always',triage_engine_state='Running',gas_hc=15,gas_co=.05,gas_co2=15.2,gas_o2=.2,gas_nox=20,gas_lambda_measured=1.0,gas_hc_high=10,gas_co_high=.05,gas_co2_high=15.3,gas_o2_high=.1,gas_nox_high=20,obd_upstream_o2_val=.45,obd_shrtft1=0,obd_longft1=0,obd_engine_rpm=800,obd_coolant_temp_c=90,obd_fuel_sys_status='CL'); cap={}; ob=s._build_observation; s._build_observation=lambda p:(cap.setdefault('o',ob(p))); cases={'healthy':{},'A11 rail pressure':dict(fuel_rail_pressure_load_kpa=240,fuel_rail_pressure_desired_load_kpa=400,wideband_lambda_wot=1.12),'A11 load trim +0.8':dict(stft_load_pct=.78,ltft_load_pct=0,calc_load_wot_pct=79),'C5 vac leak':dict(stft_idle_pct=6,ltft_idle_pct=12,stft_2500_pct=0,ltft_2500_pct=0),'load +0.01':dict(stft_load_pct=.01,ltft_load_pct=0,calc_load_wot_pct=79),'load -0.01':dict(stft_load_pct=-.01,ltft_load_pct=0,calc_load_wot_pct=79)}; [print(n, (cap.clear() or None) or '', (r:=c.diagnose(u.build_diagnose_payload({**B,**o}))).diagnostic_verdict.fault_code, round(r.diagnostic_verdict.confidence_score,2), s._lean_root_cause_state(cap['o'])) for n,o in cases.items()]"
```

Corpus count command:

```powershell
$env:PYTHONDONTWRITEBYTECODE = "1"
C:/4DApp/.venv/Scripts/python.exe -c "import csv,collections; rows=list(csv.DictReader(open('apps/wired/v7/data/cases_petrol_v7.csv',encoding='utf-8'))); f=lambda r,k: None if r.get(k) in (None,'') else float(r[k]); g=lambda r: 'None' if all(f(r,k) is None for k in ('stft_idle_pct','ltft_idle_pct','stft_2500_pct','ltft_2500_pct','stft_load_pct','ltft_load_pct','calc_load_wot_pct','wideband_lambda_wot','fuel_rail_pressure_load_kpa','fuel_rail_pressure_desired_load_kpa')) else ('VACUUM_LEAK_TRIM_PATTERN' if all(f(r,k) is not None for k in ('stft_idle_pct','ltft_idle_pct','stft_2500_pct','ltft_2500_pct')) and f(r,'stft_idle_pct')+f(r,'ltft_idle_pct')>=15 and f(r,'stft_2500_pct')+f(r,'ltft_2500_pct')<=10 and (f(r,'stft_idle_pct')+f(r,'ltft_idle_pct'))-(f(r,'stft_2500_pct')+f(r,'ltft_2500_pct'))>=15 else ('FUEL_DELIVERY_SHORTFALL' if all(f(r,k) is not None for k in ('wideband_lambda_wot','fuel_rail_pressure_load_kpa','fuel_rail_pressure_desired_load_kpa')) and f(r,'wideband_lambda_wot')>1.05 and f(r,'fuel_rail_pressure_load_kpa')<0.75*f(r,'fuel_rail_pressure_desired_load_kpa') else ('MAF_UNDERREAD' if all(f(r,k) is not None for k in ('calc_load_wot_pct','stft_load_pct','ltft_load_pct')) and f(r,'calc_load_wot_pct')<80 and f(r,'stft_load_pct')+f(r,'ltft_load_pct')>0 else 'SENSOR_HEALTH_UNPROVEN_ABSTAIN'))); print(len(rows), collections.Counter(g(r) for r in rows))"
```

## Q2 — Why load trim +0.8 % sets MAF_UNDERREAD

The `MAF_UNDERREAD` gate in `_lean_root_cause_state` (`labs/comlab/registry/integration_shim.py:931-935`) is:

```python
    # 3. MAF_UNDERREAD
    if calc_load is not None and stft_load is not None and ltft_load is not None:
        tft_load = stft_load + ltft_load
        if calc_load < 80.0 and tft_load > 0.0:
            return LeanRootCauseState.MAF_UNDERREAD
```

`A11 load trim +0.8` sends `stft_load_pct=0.78`, `ltft_load_pct=0`, and `calc_load_wot_pct=79` (`C:/4DApp/recheck/scratch/audit_20261224/astra/form_e2e.py:16`). The gate passes because `79 < 80.0` and `0.78 + 0.0 = 0.78 > 0.0`.

There is no deadband on `tft_load`: the edge is strictly `> 0.0`. Probe results on `826d2f40` confirm:

- `stft_load_pct=0.01, ltft_load_pct=0, calc_load_wot_pct=79` -> `MAF_UNDERREAD` -> `LC-002 1.00`.
- `stft_load_pct=0, ltft_load_pct=0, calc_load_wot_pct=79` -> `SENSOR_HEALTH_UNPROVEN_ABSTAIN` -> `NF-001 0.93`.
- `stft_load_pct=-0.01, ltft_load_pct=0, calc_load_wot_pct=79` -> `SENSOR_HEALTH_UNPROVEN_ABSTAIN` -> `NF-001 0.93`.
- `stft_load_pct=0.78, ltft_load_pct=0, calc_load_wot_pct=80` -> `SENSOR_HEALTH_UNPROVEN_ABSTAIN` -> `NF-001 0.93`.

No local wiki or source sets either `tft_load > 0.0` or `calc_load < 80.0`: `NO LOCAL SOURCE`. `labs/comlab/wiki/02_lab_input_contract.md:274` states that `calc_load_wot_pct` bounds (`0 – 100 %`) have `no primary source; set by design (T-AUD-749)`. By comparison, `labs/obdlab/wiki/OBDLab_KG_Wiki.md:752` puts normal LTFT inside `−10 to +10%`.

In `apps/wired/v7/data/cases_petrol_v7.csv` (10 rows with `stft_load_pct`, `ltft_load_pct`, and `calc_load_wot_pct`), `tft_load` spans `-0.7 %` to `+4.1 %` (`REAL-004` `+0.9 %`, `CSV-113` `+1.4 %`, `CSV-114` `+2.0 %`, `EXP-N022` `+2.5 %`, `EXP-N029` `+3.0 %`, `case_003` `+3.0 %`, `EXP-N011` `+4.1 %`). Those rows stay out of `MAF_UNDERREAD` only because `calc_load_wot_pct` is `86.4`–`94.2 %`.

Command for the 10 load-trim CSV rows:

```powershell
$env:PYTHONDONTWRITEBYTECODE = "1"
C:/4DApp/.venv/Scripts/python.exe -c "import csv; rows=list(csv.DictReader(open('apps/wired/v7/data/cases_petrol_v7.csv',encoding='utf-8'))); f=lambda r,k: None if r.get(k) in (None,'') else float(r[k]); hits=[(r['case_id'],round(f(r,'stft_load_pct')+f(r,'ltft_load_pct'),2),f(r,'calc_load_wot_pct')) for r in rows if f(r,'calc_load_wot_pct') is not None]; print(len(hits), hits)"
```

## Q3 — Proposed answers, carrying rules, VL-001 and the LC-002 hard gate

**Current rule inventory.**

- `vacuum_leak` (`labs/comlab/registry/rules/vacuum_leak.json`): `VL-001`, `VL-002`, `VL-003`.
- `lean_condition` (`labs/comlab/registry/rules/lean_condition.json`): `LC-001`, `LC-002`, `LC-003` (MAF under-read), `LC-004` (EGR closed), `LC-005` (high NOx), `LC-006` (`P0401`).
- `sensor_fault` (`labs/comlab/registry/rules/sensor_fault.json:162-213`): `SF-004` covers MAF over-report (`maf_per_litre > 3.5`), not under-read.
- Fuel delivery shortfall while running: **no rule exists.** `NS-004` (`labs/comlab/registry/rules/non_starter.json:167-213`) covers DTC-driven fuel-pump/rail-pressure **no-start** (`P0087` at `:192`). `RM-004` (`labs/comlab/registry/rules/rich_mixture.json:140-188`) covers a GDI HPFP seal leak into oil (`rich_mixture`). `FaultFamily` (`labs/comlab/registry/schema_v2.py:82-106`) has 16 families and no `fuel_delivery` family.

**Proposed mapping per C5 state.**

| C5 state | Proposed fault answer | Carrying rule | Change needed |
|---|---|---|---|
| `VACUUM_LEAK_TRIM_PATTERN` | Vacuum leak (unmetered air at idle) | `VL-001` (`vacuum_leak.json:6-56`) | Branch on `c5_state == VACUUM_LEAK_TRIM_PATTERN` to boost `VL-001` (or raise its ceiling above `LC-002`) and do not boost `LC-002`/`LC-003` |
| `FUEL_DELIVERY_SHORTFALL` | Fuel delivery shortfall (low rail pressure under load) | New rule `LC-007` in `lean_condition.json` (proposal; or a new `fuel_delivery` family if Cowork opens one) | Author rule `LC-007` for running-engine low rail pressure with lean wideband lambda; branch C5 to boost only `LC-007` (not `LC-002` or `VL-001`) |
| `MAF_UNDERREAD` | MAF sensor under-reading under load | `LC-003` (`lean_condition.json:124-177`) | Add a trim deadband to `tft_load` in `_lean_root_cause_state` (for example `>= 10.0 %`, matching `LC-001`/`LC-003` `longft1 >= 10.0`, pending owner ruling); branch C5 to boost only `LC-003` |

**VL-001 and the LC-002 hard gate.**

`T-AUD-1147` records `VL-001` as `UNREACHABLE` (`apps/wired/audit_tasks/surveys/T-AUD-1147_unreached_rules.md:21`, `:31`, `:48`). Both `VL-001` (`vacuum_leak.json:13`) and `LC-002` (`lean_condition.json:88`) carry the identical `LEAN_MIXTURE` `GATING` row, and neither carries an OBD or DTC `GATING` row.

- `LC-002` has `base_weight: 0.91` (`lean_condition.json:110`) and no `confidence_ceiling`.
- `VL-001` has `base_weight: 0.8` (`vacuum_leak.json:43`) and `confidence_ceiling: 0.85` (`vacuum_leak.json:46`).
- Under the current shared C5 branch (`integration_shim.py:1305-1311`), both rules receive `_override_boost`, so `LC-002` (`1.00`) beats `VL-001` (`0.90`, report cap `0.85`) on every C5 input.
- Existing tests pin the old shared boost behaviour and must be reviewed in the fix row:
  - `labs/comlab/registry/tests/test_t_aud_588_lean_boost_rich_side.py:83-84` asserts `_score_rule(rules["VL-001"], _obs(_C5)) == pytest.approx(0.9)`.
  - `labs/comlab/registry/tests/test_t_aud_736_c_branch_bodies.py:68-82` asserts `_score_rule(rules["LC-001"], obs) == pytest.approx(0.95)` under `_C5_FUEL_SHORTFALL`.
- Corpus regression check: `EXP-N011` and `case_003` are listed in `LC-002.passes_cases` (`lean_condition.json:114-116`) and hit `VACUUM_LEAK_TRIM_PATTERN`; routing `VACUUM_LEAK_TRIM_PATTERN` to `VL-001` will change both verdicts from `LC-002` to `VL-001` (and `CASE-022` from `LC-002` to `VL-001`).

## Q4 — Proposed fix row

Proposed row:
- **Title:** Split the C5 lean root-cause boost by state and add a `tft_load` deadband
- **Goal:** Dispatch each decisive C5 state (`VACUUM_LEAK_TRIM_PATTERN`, `FUEL_DELIVERY_SHORTFALL`, `MAF_UNDERREAD`) to its own rule (`VL-001`, new `LC-007`, `LC-003`) instead of boosting all six LC/VL rules to `LC-002 1.00`, and replace the zero-deadband `tft_load > 0.0` edge in `_lean_root_cause_state` with an owner-ruled trim threshold (for example `>= 10.0 %`, aligning with `OBDLab_KG_Wiki.md:752` and `LC-001`/`LC-003` `longft1 >= 10.0`).
- **Pass line:**
  1. `A11 rail pressure` (`fuel_rail_pressure_load_kpa=240`, `fuel_rail_pressure_desired_load_kpa=400`, `wideband_lambda_wot=1.12`) returns `LC-007` (not `LC-002`).
  2. `A11 load trim +0.8` (`stft_load_pct=0.78`, `ltft_load_pct=0`, `calc_load_wot_pct=79`) returns `NF-001` (does not enter `MAF_UNDERREAD`).
  3. A load trim above the ruled edge with `calc_load_wot_pct < 80.0` returns `LC-003` (not `LC-002`).
  4. `VACUUM_LEAK_TRIM_PATTERN` (without `C4=LEAK` or `CONTROL_REFERENCE_FAULT`) returns `VL-001` (not `LC-002`), and `PDF-HI-007`/`TC-048`/`YAML-CSV95` still return `EL-001`.
  5. Updated tests cover all three C5 states, the `tft_load` deadband edge, and the re-pinned assertions in `test_t_aud_588_lean_boost_rich_side.py` and `test_t_aud_736_c_branch_bodies.py`. `EXP-N011`, `case_003`, and `CASE-022` are checked against the corpus expectations (Cowork rules on `LC-002.passes_cases` and `VL-001.passes_cases`).
- **Files:**
  - `labs/comlab/registry/integration_shim.py`
  - `labs/comlab/registry/rules/lean_condition.json` (add `LC-007`; update `LC-002` `passes_cases` if ruled)
  - `labs/comlab/registry/rules/vacuum_leak.json` (update `VL-001` `passes_cases` / ceiling if ruled)
  - `labs/comlab/registry/tests/test_t_aud_588_lean_boost_rich_side.py`
  - `labs/comlab/registry/tests/test_t_aud_736_c_branch_bodies.py`
  - `labs/comlab/registry/tests/test_t_aud_<new>_c5_split.py` (new)
  - `apps/wired/v7/data/cases_petrol_v7.csv` (only if Cowork wants `fuel_rail_pressure_desired_load_kpa` added in a separate data row)
- **Tier:** 2 (behavioural rule-routing change with owner threshold ruling on `tft_load` and corpus expectation update for `EXP-N011`, `case_003`, and `CASE-022`; requires `plan: REQUIRED` before code edits).
