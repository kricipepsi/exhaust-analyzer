# Survey: EL-001, C4 LEAK, and excess-air edges (`T-AUD-1136`)

Base commit: `826d2f40` (worktree branch `agy/T-AUD-1136`). Pinned value P1 cites `c5930e09`.
`git diff --stat c5930e09..HEAD` is empty on `labs/comlab/registry/integration_shim.py`, `labs/gaslab/gaslab/rule_engine.py`, `labs/gaslab/gaslab/data/gas_lab_ontology.yaml`, `labs/comlab/registry/rules/exhaust_leak.json`, and `labs/comlab/registry/rules/lean_condition.json`.
P1 reproduces verbatim: `A12 STFT falls   EL-001 0.95 banner=warning` (exact score `0.951`).

## Q1

### The C4 LEAK gate

`_c4_signal_state` (`labs/comlab/registry/integration_shim.py:940-975`) activates if any one of three columns is not `None`:

```python
has_c4_distinct_data = any(
    x is not None
    for x in (co2_val, o2_elev_val, propane_val)  # T-AUD-672 D4: downstream_o2_v is read by no C4 check (T-AUD-327)
)
```

When active, missing inputs fall back to defaults (`delta_stft = 0.0`, `co2 = 15.0`, `o2_elev = 0.0` at lines `959-961`).
Lines `963-965` then evaluate:

```python
is_leak = (delta_stft <= -8.0) or (co2 < 12.0) or (o2_elev > 2.5)
if is_leak:
    return C4SignalState.LEAK
```

Lines `968-973` check `propane_trim_shift_pct` (`> -15.0` gives `PERSIST_BIAS`, `<= -15.0` gives `PERSIST_LEAN`) only after `is_leak` is false.
In `_score_rule` (`labs/comlab/registry/integration_shim.py:1296-1323`):

- When both C5 and C4 are decisive, `C4SignalState.LEAK` clears `c5_active_decisive` (lines `1297-1299`).
  Note: the comment at line `1306` still contradicts line `1298` by claiming C5 suppresses C4 `LEAK`.
- Under `C4SignalState.LEAK`, `EL-001` and `EL-003` receive `_override_boost` (`base_weight 0.851 + 0.10 = 0.951` for `EL-001`, lines `1132-1135`, `1319-1320`).
  `LC-001`, `LC-002`, `SF-001`, `SF-002`, and `SF-008` return `None` (lines `1321-1322`).

### GASLab excess-air boundaries

- `EXHAUST_AIR_LEAK` (`labs/gaslab/gaslab/data/gas_lab_ontology.yaml:185-196`): `hc` `0..100`, `co` `0.1..0.5`, `co2` `0.0..13.0`, `o2` `2.0..22.0`, `nox` `0..100`, `lambda` `1.05..2.5`.
- `LEAN_MIXTURE` (`labs/gaslab/gaslab/data/gas_lab_ontology.yaml:138-149`): `hc` `0..300`, `co` `0.0..0.5`, `co2` `0.0..13.6`, `o2` `2.5..22.0`, `nox` `0..5000`, `lambda` `1.05..2.5`.
- CO floor waiver (`labs/gaslab/gaslab/rule_engine.py:70-79`, `356-357`): when `co + co2 < 12.0`, the `EXHAUST_AIR_LEAK` CO floor drops from `0.1` to `0.0`.
- Specificity tie-break (`labs/gaslab/gaslab/rule_engine.py:41-66`, `810`): when both boxes match, `min(candidates, key=_candidate_rank)` selects `EXHAUST_AIR_LEAK` (`27.151`) over `LEAN_MIXTURE` (`76.593`).
- External O2 validity (`labs/gaslab/gaslab/validity_gates.py:26-34`, `labs/gaslab/gaslab/rule_engine.py:770-773`): `co + co2 + o2` in `(17.5, 18.0]` yields `EXTERNAL_O2_SUSPECT`. In `(16.0, 17.5]` with `fuel_trim` present and `co + co2 < 15.0`, `classify` also upgrades `VALID` to `EXTERNAL_O2_SUSPECT`.

### Input verdicts at `826d2f40` (same code as `c5930e09`)

| input | verdict | score | abst. | banner | GASLab state / validity | `lam` | `co+co2` | `sum` | C4 | C5 |
|---|---|---:|---|---|---|---:|---:|---:|---|---|
| `A12 STFT falls` | `EL-001` | `0.951` | `False` | `warning` | `NORMAL_OPERATION` / `VALID` | `1.007` | `15.25` | `15.45` | `LEAK` | `SENSOR_HEALTH_UNPROVEN_ABSTAIN` |
| `A12 w/o co2_idle_pct` | `NF-001` | `0.930` | `False` | `success` | `NORMAL_OPERATION` / `VALID` | `1.007` | `15.25` | `15.45` | `None` | `SENSOR_HEALTH_UNPROVEN_ABSTAIN` |
| `A12 ltft_idle=12,stft_idle=9` | `EL-001` | `0.951` | `False` | `warning` | `NORMAL_OPERATION` / `VALID` | `1.007` | `15.25` | `15.45` | `LEAK` | `VACUUM_LEAK_TRIM_PATTERN` |
| `A12 w/o trims co2_idle=11.9` | `EL-001` | `0.951` | `False` | `warning` | `NORMAL_OPERATION` / `VALID` | `1.007` | `15.25` | `15.45` | `LEAK` | `None` |
| `A12 w/o trims o2_elev=2.6` | `EL-001` | `0.951` | `False` | `warning` | `NORMAL_OPERATION` / `VALID` | `1.007` | `15.25` | `15.45` | `LEAK` | `None` |
| `G5 CO .09` | `LC-001` | `0.950` | `False` | `warning` | `LEAN_MIXTURE` / `VALID` | `1.157` | `13.09` | `16.09` | `None` | `None` |
| `G5 CO .10` | `EL-001` | `0.951` | `False` | `warning` | `EXHAUST_AIR_LEAK` / `VALID` | `1.156` | `13.10` | `16.10` | `None` | `None` |
| `G5 NOx 100` | `EL-001` | `0.951` | `False` | `warning` | `EXHAUST_AIR_LEAK` / `VALID` | `1.156` | `13.10` | `16.10` | `None` | `None` |
| `G5 NOx 101` | `LC-001` | `0.950` | `False` | `warning` | `LEAN_MIXTURE` / `VALID` | `1.156` | `13.10` | `16.10` | `None` | `None` |
| `G03 20% air` | `LC-001` | `0.950` | `False` | `warning` | `LEAN_MIXTURE` / `VALID` | `1.247` | `12.24` | `16.58` | `None` | `None` |
| `G03 40% air` | `EL-001` | `0.951` | `False` | `warning` | `EXHAUST_AIR_LEAK` / `EXTERNAL_O2_SUSPECT` | `1.650` | `9.13` | `17.61` | `None` | `None` |

Why each flips:

- **A12 (`co2_idle_pct=15.2`):** the healthy `co2_idle_pct` turns on `_c4_signal_state`, and `delta_stft = 0 - 9 = -9.0 <= -8.0` triggers `C4SignalState.LEAK`.
  Removing `co2_idle_pct` turns off C4 and flips `EL-001 0.951` warning to `NF-001 0.930` success.
- **G5 CO `.09` vs `.10`:** `co + co2` is `13.09 >= 12.0`, so the CO floor `0.1` is active.
  At `.09`, `EXHAUST_AIR_LEAK` fails and `LEAN_MIXTURE` wins (`LC-001`). At `.10`, both match and `EXHAUST_AIR_LEAK` wins (`EL-001`).
- **G5 NOx `100` vs `101`:** at `100`, both match and `EXHAUST_AIR_LEAK` wins (`EL-001`).
  At `101`, `EXHAUST_AIR_LEAK` exceeds its `nox` max (`100`) and `LEAN_MIXTURE` wins (`LC-001`).
- **G03 `20%` vs `40%` ambient air:** at `20%`, `co + co2 = 12.24 >= 12.0` keeps the CO floor `0.1`. `CO = 0.04` misses `EXHAUST_AIR_LEAK` and gives `LC-001`.
  At `40%`, `co + co2 = 9.13 < 12.0` waives the CO floor to `0.0`. Both match and `EXHAUST_AIR_LEAK` wins (`EL-001`, `EXTERNAL_O2_SUSPECT`, `sum = 17.61`).

Command (run from repository root):

```powershell
$env:PYTHONDONTWRITEBYTECODE="1"
$R=(Get-Location).Path -replace '\\','/'
$env:PYTHONPATH="$R/labs/comlab;$R/labs/obdlab;$R/labs/gaslab;$R/labs/dtclab;$R/labs/dnalab;$R/labs/vinlab;$R/labs/symptomlab;$R/apps/wired;$R/apps/wired/v7;$R/apps/ui"
@'
import logging, sys, yaml
logging.disable(50)
import ui_payload as u
from wired import composition as c
import registry.integration_shim as shim
from gaslab import rule_engine as gre
ont = yaml.safe_load(open('labs/gaslab/gaslab/data/gas_lab_ontology.yaml', encoding='utf-8'))
for n in ('EXHAUST_AIR_LEAK', 'LEAN_MIXTURE', 'EXHAUST_AIR_LEAK_UPSTREAM'):
    print('rank', n, gre._candidate_rank(n, ont['faults']), 'raw:', gre._specificity(n, ont['faults']))
B = dict(vin='', dna_module=False, use_decoded_dna=False, vin_confidence='NONE', gas_module=True, obd_module=True, dtc_module=False,
         active_number_of_banks=1, active_upstream_o2_type='NARROWBAND', triage_occurs_during='Always', triage_engine_state='Running',
         gas_hc=15, gas_co=.05, gas_co2=15.2, gas_o2=.2, gas_nox=20, gas_lambda_measured=1.0, gas_hc_high=10, gas_co_high=.05,
         gas_co2_high=15.3, gas_o2_high=.1, gas_nox_high=20, obd_upstream_o2_val=.45, obd_shrtft1=0, obd_longft1=0,
         obd_engine_rpm=800, obd_coolant_temp_c=90, obd_fuel_sys_status='CL')
NOHI = dict(gas_hc_high=None, gas_co_high=None, gas_co2_high=None, gas_o2_high=None, gas_nox_high=None)
g = lambda hc, co, co2, o2, nox, **k: dict(gas_hc=hc, gas_co=co, gas_co2=co2, gas_o2=o2, gas_nox=nox, **k)
cases = [
    ('A12 STFT falls', dict(obd_shrtft1=9, stft_idle_pct=9, stft_2500_pct=0, co2_idle_pct=15.2)),
    ('A12 w/o co2_idle_pct', dict(obd_shrtft1=9, stft_idle_pct=9, stft_2500_pct=0)),
    ('A12 ltft_idle=12,stft_idle=9', dict(obd_shrtft1=9, obd_longft1=12, stft_idle_pct=9, ltft_idle_pct=12, stft_2500_pct=0, ltft_2500_pct=0, co2_idle_pct=15.2)),
    ('A12 w/o trims co2_idle=11.9', dict(co2_idle_pct=11.9)),
    ('A12 w/o trims o2_elev=2.6', dict(tailpipe_o2_elevation_pct=2.6)),
    ('G5 CO .09', g(30, .09, 13.0, 3.0, 60, gas_lambda_measured=None, **NOHI)),
    ('G5 CO .10', g(30, .10, 13.0, 3.0, 60, gas_lambda_measured=None, **NOHI)),
    ('G5 NOx 100', g(30, .10, 13.0, 3.0, 100, gas_lambda_measured=None, **NOHI)),
    ('G5 NOx 101', g(30, .10, 13.0, 3.0, 101, gas_lambda_measured=None, **NOHI)),
    ('G03 20% air', g(12, .04, 12.2, 4.34, 16, gas_lambda_measured=1.247, **NOHI)),
    ('G03 40% air', g(9, .03, 9.1, 8.48, 12, gas_lambda_measured=1.65, **NOHI)),
]
LAST = {}
_rg = c._run_gaslab
def spy_gas(*a, **k):
    res = _rg(*a, **k)
    if res is not None:
        st = res.get('chemical_state') if isinstance(res, dict) else getattr(res, 'chemical_state', None)
        gv = res.get('sample_validity') if isinstance(res, dict) else getattr(res, 'sample_validity', None)
        lm = res.get('lambda_chem') if isinstance(res, dict) else getattr(res, 'lambda_chem', None)
        LAST.update(g_st=st.value if hasattr(st, 'value') else st, g_val=gv.value if hasattr(gv, 'value') else gv, g_lam=round(lm, 3) if lm is not None else None)
    return res
c._run_gaslab = spy_gas
_c4, _c5 = shim._c4_signal_state, shim._lean_root_cause_state
shim._c4_signal_state = lambda o: (r := _c4(o), LAST.__setitem__('c4', r.value if r else None))[0]
shim._lean_root_cause_state = lambda o: (r := _c5(o), LAST.__setitem__('c5', r.value if r else None))[0]
for name, o in cases:
    w = {k: v for k, v in {**B, **o}.items() if v is not None}
    assert not u.validate_widgets(w)
    LAST.clear(); r = c.diagnose(u.build_diagnose_payload(w)); v = r.diagnostic_verdict
    bn = u.severity_banner(r.performance_analytics.severity_level)[0]
    csum = round(w['gas_co'] + w['gas_co2'], 2)
    gsum = round(csum + w['gas_o2'], 2)
    print(f'{name:30} | {v.fault_code:8} {v.confidence_score:.3f} abst={str(v.abstained):5} banner={bn:7} | g={LAST.get("g_st")}/{LAST.get("g_val")} lam={LAST.get("g_lam")} sum={gsum} csum={csum} | c4={LAST.get("c4")} c5={LAST.get("c5")}')
'@ | C:/4DApp/.venv/Scripts/python.exe -
```

## Q2

Nothing in the app's inputs separates an intake leak from a pre-cat exhaust leak.
Two extra leaks share the same gas pattern: a post-cat exhaust leak and a sample-probe leak.

| input in app | what it separates | why it does not isolate intake vs exhaust leak | source |
|---|---|---|---|
| Five-gas (`hc`, `co`, `co2`, `o2`, `nox`) | Excess air from rich or stoichiometric gas | Physical exhaust leak and probe leak inject the same ~20.9% O2 air. `EXHAUST_AIR_LEAK` and `LEAN_MIXTURE` overlap except `co < 0.1` (unwaived) and `nox > 100`. | `labs/gaslab/wiki/04_inter_gas_grammar_validity_gates.md:65-68`, `labs/gaslab/gaslab/data/gas_lab_ontology.yaml:138-196` |
| `stft_idle_pct`, `stft_2500_pct` (`delta_stft`) | Idle-biased trim drop from steady high-rpm lean | `delta_stft <= -8.0` triggers C4 `LEAK`, yet falling trim across rpm is also C5 `VACUUM_LEAK_TRIM_PATTERN` (`tft_idle >= 15`, `tft_2500 <= 10`, drop `>= 15`). `NO LOCAL SOURCE` selects exhaust leak over intake leak from `delta_stft <= -8.0`. | `labs/comlab/registry/integration_shim.py:920-924`, `962-964` |
| `obd_shrtft1`, `obd_longft1` | Pre-O2 or intake or fuel fault (positive trim) from post-O2 or probe leak (trim near 0) | Positive trims fit intake leak, pre-cat exhaust leak, and too little fuel equally. Also `ft=None` on A12, G5, and G03 because GASLab receives trims only from optional idle fields. | `labs/gaslab/wiki/04_inter_gas_grammar_validity_gates.md:76`, `apps/wired/wired/composition.py` (see G4 in `gaslab_20261224/REPORT.md`) |
| `co2_idle_pct`, `tailpipe_o2_elevation_pct` | Confirms dilution or elevated tailpipe O2 | Does not locate where air enters. A healthy `co2_idle_pct=15.2` also enables `_c4_signal_state` and activates `delta_stft <= -8.0`. | `apps/ui/ui_payload.py:699-710`, `labs/comlab/registry/integration_shim.py:951-965` |
| `propane_trim_shift_pct` | Sensor bias (`> -15.0`) from real lean or pre-O2 air (`<= -15.0`) | `_c4_signal_state` returns `LEAK` at line `964` before reading `propane_trim_shift_pct`. Even `<= -15.0` fits intake leak, fuel shortfall, and pre-O2 leak. | `labs/comlab/registry/integration_shim.py:963-973` |
| `downstream_o2_v` | Post-cat lean (`< 0.45 V`) as suggestive evidence for `EL-002` | Read by no check in `_c4_signal_state` (`T-AUD-672 D4`). Cannot distinguish intake leak from pre-cat exhaust leak. | `labs/comlab/registry/integration_shim.py:953`, `labs/comlab/registry/rules/exhaust_leak.json:68-75` |
| C5 rail pressure and wideband WOT | `FUEL_DELIVERY_SHORTFALL` (too little fuel) from leaks | Optional fields absent on A12, G5, and G03. When C4 `LEAK` fires, lines `1297-1299` suppress C5 anyway. | `labs/comlab/registry/integration_shim.py:927-929`, `1297-1299` |
| `P0411` DTC | Secondary air injection fault (extra air in exhaust) | `CSV-129`, `CSV-130`, `EXT-238`, and `EXT-239` carry `P0411` with `0/0` trims, yet still report `EL-001` (pre-cat exhaust leak). | `apps/wired/v7/data/cases_petrol_v7.csv` (command in Q3) |

Physical tests outside the current app inputs separate the causes:

- **Probe-occlusion test** (`labs/gaslab/wiki/08_diagnostic_tactics.md:78-80`): separates a probe/hose leak from an exhaust or engine fault.
  Note: line `105` of that wiki file erroneously cites `block_test_passed` as its consumer. That flag is the coolant block test (`labs/gaslab/gaslab/rule_engine.py:474-478`).
- **Intake smoke test** (`NO LOCAL SOURCE`): locates an intake vacuum leak.
- **Exhaust leak check (smoke or pressure)** (`NO LOCAL SOURCE`): locates a pre-cat or post-cat exhaust leak.
- **Fuel-pressure test** (`NO LOCAL SOURCE`, partially covered by C5 `FUEL_DELIVERY_SHORTFALL`): separates too little fuel from air leaks.

## Q3

### The single excess-air answer

When gas shows excess air or C4 `LEAK` fires without disambiguation, return one excess-air verdict.
Abstain from naming a specific failed part.
That answer lists all four causes and the workshop test for each:

1. **Intake leak** — unmetered air after the airflow sensor. Check with an intake smoke test. Idle trims fall at 2500 rpm.
2. **Too little fuel** — weak pump, filter, or injectors. Check fuel pressure and trims under load.
3. **Exhaust leak** — air enters before or after the front O2 sensor. Pre-O2 leaks show positive trims. Post-O2 leaks show trims near 0. Check exhaust joints with smoke or backpressure.
4. **Probe or hose leak** — ambient air enters the sample. Trims stay near 0. Confirm with the probe-occlusion test.

### Corpus impact (`293` viable v7 cases)

Total viable rows: `293`.
`expected_fault_family` counts: `10` `exhaust_leak` (`10` scored), `52` `lean_condition` (`42` scored).

#### 1. The `10` `EXHAUST_AIR_LEAK` cases (all currently `EL-001`, `exhaust_leak`, `accuracy_excluded=false`)

All `10` have `co + co2 < 12.0` (`waived=True`), so the CO floor `0.1` is waived on all `10`.
`EL-002`, `EL-003`, `VL-001`, `VL-002`, and `VL-003` win `0` of `293` viable cases.
Zero viable cases emit `EXHAUST_AIR_LEAK_UPSTREAM`.

| case_id | verdict | abst. | validity | `CO+CO2` | `sum` | `NOx` | trims (`stft`/`ltft`) | DTC | C4 | C5 | `propane` |
|---|---|---|---|---:|---:|---:|---|---|---|---|---:|
| `era1_016` | `EL-001` | `True` | `VALID` | `11.52` | `17.02` | `25` | `20.0`/`18.0` | `P0171` | `None` | `None` | — |
| `era3_019` | `EL-001` | `True` | `VALID` | `11.52` | `16.52` | `25` | `20.0`/`18.0` | `P0171` | `None` | `None` | — |
| `CSV-095` | `EL-001` | `True` | `VALID` | `10.90` | `16.90` | `20` | `20.0`/`10.0` | `P0171` | `None` | `None` | — |
| `CSV-129` | `EL-001` | `False` | `EXTERNAL_O2_SUSPECT` | `9.05` | `17.55` | `25` | `0.0`/`0.0` | `P0411` | `LEAK` | `None` | `-22.2` |
| `CSV-130` | `EL-001` | `False` | `EXTERNAL_O2_SUSPECT` | `8.76` | `17.76` | `22` | `0.0`/`0.0` | `P0411` | `LEAK` | `None` | `-16.0` |
| `EXT-238` | `EL-001` | `False` | `EXTERNAL_O2_SUSPECT` | `9.06` | `17.56` | `25` | `0.0`/`0.0` | `P0411` | `LEAK` | `None` | `-23.1` |
| `EXT-239` | `EL-001` | `False` | `EXTERNAL_O2_SUSPECT` | `8.75` | `17.75` | `22` | `0.0`/`0.0` | `P0411` | `LEAK` | `None` | `-18.2` |
| `PDF-HI-007` | `EL-001` | `False` | `VALID` | `11.02` | `14.52` | `0` | `8.8`/`14.5` | — | `LEAK` | `VACUUM_LEAK_TRIM_PATTERN` | `-19.4` |
| `TC-048` | `EL-001` | `False` | `EXTERNAL_O2_SUSPECT` | `10.90` | `16.90` | `0` | `9.0`/`15.3` | `P0171` | `LEAK` | `VACUUM_LEAK_TRIM_PATTERN` | `-16.2` |
| `YAML-CSV95` | `EL-001` | `False` | `EXTERNAL_O2_SUSPECT` | `10.90` | `16.90` | `20` | — / — (idle `9.3`) | `P0171` | `LEAK` | `VACUUM_LEAK_TRIM_PATTERN` | `-15.8` |

Observations on those `10` rows:

- `7` of `10` trigger `C4SignalState.LEAK`. All `7` also have `propane_trim_shift_pct <= -15.0` (masked by `integration_shim.py:964`).
- `4` (`CSV-129`, `CSV-130`, `EXT-238`, `EXT-239`) carry `P0411` with `0/0` trims.
- `3` (`PDF-HI-007`, `TC-048`, `YAML-CSV95`) also trigger C5 `VACUUM_LEAK_TRIM_PATTERN` (overridden by C4 `LEAK`).
- `2` (`PDF-HI-007`, `TC-048`) carry synthetic `gas_nox == 0` (flagged by `T-AUD-1141` for exclusion under `T-AUD-1265`).
- `1` additional `EL-001` verdict exists outside excess air: `EXP-N030` (`expected_fault_family=mechanical_wear`, `POA_SIGNATURE`, `EL-001 0.951` via rich-gas false-lean rule `T-AUD-1085`). It does not move under an excess-air change.

#### 2. The `11` viable rows with any C4 column

- `7` emit `C4SignalState.LEAK`: the `7` `exhaust_leak` rows above (`CSV-129`, `CSV-130`, `EXT-238`, `EXT-239`, `PDF-HI-007`, `TC-048`, `YAML-CSV95`).
- `3` emit `C4SignalState.PERSIST_LEAN`: `CASE-020`, `EXT-211`, `EXT-212` (all `misfire` / `MF-001`).
- `1` emits `C4SignalState.PERSIST_BIAS`: `CASE-022` (`sensor_fault` / `LC-002`, where C5 `VACUUM_LEAK_TRIM_PATTERN` suppresses C4).

#### 3. The `28` `LEAN_MIXTURE` cases (overlap risk with `EXHAUST_AIR_LEAK`)

Of `28` viable `LEAN_MIXTURE` cases, `24` emit `LC-001`, `2` emit `LC-002` (`CASE-022`, `case_003`), and `2` emit `EF-002` (`CSV-123`, `CSV-124`).
Reasons those `28` rows miss `EXHAUST_AIR_LEAK`:

- `12`: `co < 0.1` (unwaived) and `nox > 100`.
- `12`: `nox > 100` only (including `CSV-123`, where `co + co2 = 11.84` waives the CO floor).
- `1`: `co < 0.1` (unwaived) only (`CASE-022`, `co=0.01`, `nox=60`).
- `1`: `hc > 100`, `co2 > 13.0`, and `nox > 100` (`MECH-003`).
- `1`: `co < 0.1` (unwaived), `co2 > 13.0`, and `nox > 100` (`case_003`).
- `1`: `hc > 100`, `co < 0.1` (unwaived), and `nox > 100`.

Summary of moved cases:

- **If only `EXHAUST_AIR_LEAK` and C4 `LEAK` move:** **`10` cases move** (all `10` `exhaust_leak` rows above). `EXP-N030` stays `EL-001`.
- **If uncorroborated `LEAN_MIXTURE` (`LC-001` or `LC-002`) also moves:** **`36` cases move** (`10` `exhaust_leak`, `25` `lean_condition`, `1` `sensor_fault`). `CSV-123` and `CSV-124` stay `EF-002`.
- Review all `36` moved cases against `expected_fault_family` in `cases_petrol_v7.csv`. Otherwise honest excess-air answers become test failures.

Command (run from repository root):

```powershell
$env:PYTHONDONTWRITEBYTECODE="1"
$R=(Get-Location).Path -replace '\\','/'
$env:PYTHONPATH="$R/labs/comlab;$R/labs/obdlab;$R/labs/gaslab;$R/labs/dtclab;$R/labs/dnalab;$R/labs/vinlab;$R/labs/symptomlab;$R/apps/wired;$R/apps/wired/v7;$R/apps/ui"
@'
import csv, copy, logging
from collections import Counter
logging.disable(50)
from wired import composition as w
import load_corpus as lc
import registry.integration_shim as shim
LAST = {}
_rg = w._run_gaslab
def spy_gas(*a, **k):
    res = _rg(*a, **k)
    if res is not None:
        st = res.get('chemical_state') if isinstance(res, dict) else getattr(res, 'chemical_state', None)
        gv = res.get('sample_validity') if isinstance(res, dict) else getattr(res, 'sample_validity', None)
        LAST['gs'] = st.value if hasattr(st, 'value') else st
        LAST['gv'] = gv.value if hasattr(gv, 'value') else gv
    return res
w._run_gaslab = spy_gas
_c4, _c5 = shim._c4_signal_state, shim._lean_root_cause_state
shim._c4_signal_state = lambda o: (r := _c4(o), LAST.__setitem__('c4', r.value if r else None))[0]
shim._lean_root_cause_state = lambda o: (r := _c5(o), LAST.__setitem__('c5', r.value if r else None))[0]
rows = [r for r in csv.DictReader(open('apps/wired/v7/data/cases_petrol_v7.csv', encoding='utf-8', newline='')) if r['tag'] == 'viable']
print('viable:', len(rows), 'families:', dict(Counter(r['expected_fault_family'] for r in rows)))
el, lm, c4a, elv, lcv, vlv, reasons = [], [], [], [], [], [], Counter()
for r in rows:
    LAST.clear(); res = w.diagnose(copy.deepcopy(lc.row_to_raw_inputs(r))); v = res.diagnostic_verdict
    gs, gv, c4, c5, fc = LAST.get('gs'), LAST.get('gv'), LAST.get('c4'), LAST.get('c5'), v.fault_code
    if gs in ('EXHAUST_AIR_LEAK', 'EXHAUST_AIR_LEAK_UPSTREAM'): el.append((r['case_id'], fc, v.abstained, gv, c4, c5, r['obd_shrtft1'], r['obd_longft1'], r['dtc_confirmed_json'], r['propane_trim_shift_pct']))
    if c4 is not None: c4a.append((r['case_id'], r['expected_fault_family'], fc, c4))
    if fc in ('EL-001', 'EL-002', 'EL-003'): elv.append((r['case_id'], r['expected_fault_family'], fc, gs))
    if gs == 'LEAN_MIXTURE':
        lm.append((r['case_id'], r['expected_fault_family'], fc))
        co, co2, nox, hc = float(r['gas_co']), float(r['gas_co2']), float(r['gas_nox']), float(r['gas_hc'])
        rs = tuple(k for k, ok in [('hc>100', hc > 100), ('co<0.1(unwaived)', co + co2 >= 12.0 and co < 0.1), ('co2>13', co2 > 13.0), ('nox>100', nox > 100)] if ok)
        reasons[rs] += 1
    if fc in ('LC-001', 'LC-002', 'LC-003'): lcv.append(r['case_id'])
    if fc in ('VL-001', 'VL-002', 'VL-003'): vlv.append(r['case_id'])
print('EXHAUST_AIR_LEAK*:', len(el)); [print(' ', x) for x in el]
print('C4 non-None:', len(c4a)); [print(' ', x) for x in c4a]
print('EL verdicts:', len(elv), elv)
print('LEAN_MIXTURE:', len(lm), 'by_fc:', dict(Counter(x[2] for x in lm)), 'reasons:', dict(reasons))
print('LC verdicts:', len(lcv), 'VL verdicts:', len(vlv))
'@ | C:/4DApp/.venv/Scripts/python.exe -
```

## Q4

This fix row replaces the `T-AUD-1163` scope and combines `T-AUD-1136` with GASLab `G5` (`T-AUD-1152`) and `G03` (`gaslab_astra_20261224`).

Proposed row:
- **Goal:** Replace located `EL-001` and uncorroborated `LC-001` excess-air verdicts with one excess-air verdict. Abstain from naming one failed part when data cannot separate the four causes. Name intake leak, too little fuel, exhaust leak, and probe leak. Name the workshop test for each cause. Gate `_c4_signal_state` so a healthy `co2_idle_pct` cannot activate `delta_stft <= -8.0` alone. Check `propane_trim_shift_pct` before overriding C5 `VACUUM_LEAK_TRIM_PATTERN`. Fix the comment at `labs/comlab/registry/integration_shim.py:1306` and the `block_test_passed` reference at `labs/gaslab/wiki/08_diagnostic_tactics.md:105`. Keep `EXP-N030` and `CSV-123`/`CSV-124` unchanged.
- **Pass line:**
  1. `A12 STFT falls` (`stft_idle_pct=9`, `stft_2500_pct=0`, `co2_idle_pct=15.2`) returns no `EL-001 0.95` verdict. It returns the shared excess-air answer.
  2. `G5` `CO .09` and `.10`, and `NOx 100` and `101`, return the same excess-air answer in basic and full mode.
  3. `G03` `20%` and `40%` dilutions return the same excess-air answer. `40%` keeps `EXTERNAL_O2_SUSPECT` validity.
  4. The answer text names intake leak, too little fuel, exhaust leak, and probe leak.
  5. Account for all `10` `EXHAUST_AIR_LEAK` cases (`era1_016`, `era3_019`, `CSV-095`, `CSV-129`, `CSV-130`, `EXT-238`, `EXT-239`, `PDF-HI-007`, `TC-048`, `YAML-CSV95`). Account for the `26` moved `LEAN_MIXTURE` `LC-001`/`LC-002` cases. No unrelated v7 verdict changes to a wrong family.
  6. `EXP-N030` (`POA_SIGNATURE`) and `CSV-123`/`CSV-124` (`EF-002`) stay unchanged.
- **Files:** `labs/gaslab/gaslab/rule_engine.py`, `labs/gaslab/gaslab/data/gas_lab_ontology.yaml`, `labs/comlab/registry/integration_shim.py`, `labs/comlab/registry/rules/exhaust_leak.json`, `labs/comlab/registry/rules/lean_condition.json`, `labs/gaslab/wiki/08_diagnostic_tactics.md`, and their unit tests. Do not run in parallel with another registry or GASLab row. Update `apps/wired/v7/data/cases_petrol_v7.csv` only in a Cowork-approved step if needed.
- **Tier:** 3.
