# Survey: NF-002 lean-code override (T-AUD-1131)

Baseline: `5dc40b5f` (worktree branch `agy/T-AUD-1131`). Zero commits between `c5930e09` and `5dc40b5f` touch `labs/comlab/registry/rules/no_fault.json`, `labs/comlab/registry/integration_shim.py`, `labs/comlab/registry/corpus_curated.csv`, or `apps/wired/v7/data/cases_petrol_v7.csv`.

Command (baseline check):
```powershell
git merge-base --is-ancestor c5930e09 HEAD; git log --oneline c5930e09..HEAD -- labs/comlab/registry/rules/no_fault.json labs/comlab/registry/integration_shim.py labs/comlab/registry/corpus_curated.csv apps/wired/v7/data/cases_petrol_v7.csv
```

## Q1: Corpus cases whose verdict is NF-002

In `apps/wired/v7/data/cases_petrol_v7.csv`, **2 cases** of 314 rows (311 diagnosed, 3 expected-invalid loader errors) get verdict `NF-002`.

| case_id | codes | label (v7 oracle) | source_ref | trims (live / FF) | active_mil | verdict |
|---|---|---|---|---|---|---|
| `CSV-068` | confirmed `["P0171"]` | `no_fault` / `NF-002` (`library_conclusion`: `Ghost_Lean_DTC_False_Trigger`) | `cases/cases_petrol_master_v5.csv:CSV-068` | STFT `2.0`, LTFT `-2.0` / FF `2.0`, `-2.0` | `true` | `NF-002` `0.96` `abstained=True` (`margin`) `banner=success` |
| `YAML-CSV68` | confirmed `["P0171"]` | `no_fault` / `NF-002` (`library_conclusion`: `Ghost_Lean_DTC_False_Trigger`) | `cases/cases_petrol_master_v5.csv:YAML-CSV68` | blank (loader defaults `0.0`, `0.0`) / FF `0.0`, `0.0` | `true` | `NF-002` `0.96` `abstained=True` (`margin`) `banner=success` |

The 3 errors are `case_011` (`DTCFormatError`), `case_020` (`PIDValidationError`: `manifold_vacuum_kpa=999.0`), and `case_021` (`PIDValidationError`: `coolant_temp_c=999.0`).

Command (v7 corpus count):
```powershell
@'
import csv, sys, os, glob, logging
logging.disable(50)
R = r'C:/4DApp/.agy/T-AUD-1131'
sys.path[:0] = [R + '/apps/ui', R + '/apps/wired/v7', R + '/apps/wired'] + sorted(d for d in glob.glob(R + '/labs/*') if os.path.isdir(d))
from wired import composition as c
from load_corpus import load_corpus
nf, err, tot = [], 0, 0
for cid, raw, cat, ref, tag in load_corpus():
    tot += 1
    try:
        if c.diagnose(raw).diagnostic_verdict.fault_code == 'NF-002':
            nf.append((cid, ref))
    except Exception:
        err += 1
print(f'total={tot} errors={err} nf002={len(nf)} {nf}')
'@ | C:/4DApp/.venv/Scripts/python.exe -
```
Output: `total=314 errors=3 nf002=2 [('CSV-068', 'cases/cases_petrol_master_v5.csv:CSV-068'), ('YAML-CSV68', 'cases/cases_petrol_master_v5.csv:YAML-CSV68')]`.

Source lines:
- `apps/wired/v7/data/cases_petrol_v7.csv:106` (`CSV-068`, `conf=["P0171"]`, `mil=true`, `exp=no_fault/NF-002`, `source_ref=cases/cases_petrol_master_v5.csv:CSV-068`).
- `apps/wired/v7/data/cases_petrol_v7.csv:258` (`YAML-CSV68`, `conf=["P0171"]`, `mil=true`, `exp=no_fault/NF-002`, `source_ref=cases/cases_petrol_master_v5.csv:YAML-CSV68`).
- `apps/wired/v7/tests/test_oracle_repin.py:36` records that `CSV-068` and `YAML-CSV68` moved from `lean_condition` to `no_fault` under T-AUD-376.
- Four other v7 rows carry confirmed `P0171` and clean-ish gas (`CASE-012`, `CASE-036`, `EXT-204`, `EXT-205`). All four send `normalized_obd_lambda=1.05`, which fails `NF-002`'s `[0.97, 1.03]` gate, so they return `LC-001` `1.00`.

In `labs/comlab/registry/corpus_curated.csv` (252 rows, no `chemical_state`, `active_mil`, or `source_ref` columns), a direct `RegistryV2Router` proxy with `chemical_state="NORMAL_OPERATION"` gives `NF-002` on the **same 2 cases**:
- `labs/comlab/registry/corpus_curated.csv:13`: `CSV-068`, `dtcs=P0171`, `nox=35.0`, `stft_b1=2.0`, `ltft_b1=-2.0`, legacy label `lean_condition/Ghost_Lean_DTC_False_Trigger`, `source_ref`: `NO LOCAL SOURCE` in `corpus_curated.csv` (`corpus_meta.json` holds only `{'case_id': 'CSV-068'}`).
- `labs/comlab/registry/corpus_curated.csv:68`: `YAML-CSV68`, `dtcs=P0171`, `nox=35.0`, trims blank, legacy label `lean_condition/Ghost_Lean_DTC_False_Trigger`, `source_ref`: `NO LOCAL SOURCE` in `corpus_curated.csv` (`corpus_meta.json` holds only `{'case_id': 'YAML-CSV68'}`).

**Note on `case_049`.** `labs/comlab/registry/rules/no_fault.json:182-183` lists `"case_049"` as the sole `passes_cases` entry for `NF-002`. `case_049` is absent from `cases_petrol_v7.csv` (`v7 case_049 present: False`). It lives at `labs/comlab/registry/corpus_curated.csv:241` with `dtcs=P0171`, `nox=""` (blank), `stft_b1=2.0`, `ltft_b1=1.0`, label `no_fault/no_fault`, and description `"Pending P0171, idle gases pristine (false-lean DTC, no consequence)"`. Because `nox <= 50.0` is `GATING` without `absent_ok: true` (`labs/comlab/registry/rules/no_fault.json:143`), `case_049` returns `EL-001` when `gas_nox=None`. It returns `NF-002` only when `gas_nox=0.0` is supplied (as in `labs/comlab/registry/tests/test_no_fault_rules.py:106`).

Command (corpus_curated proxy and `case_049` check):
```powershell
@'
import csv, sys, os, glob, logging
logging.disable(50)
R = r'C:/4DApp/.agy/T-AUD-1131'
sys.path[:0] = [R + '/apps/ui', R + '/apps/wired/v7', R + '/apps/wired'] + sorted(d for d in glob.glob(R + '/labs/*') if os.path.isdir(d))
from registry.integration_shim import RegistryV2Router
router = RegistryV2Router()
with open(R + '/labs/comlab/registry/corpus_curated.csv', encoding='utf-8', newline='') as f:
    cc = list(csv.DictReader(f))
fl = lambda r, k: float(r[k]) if (r.get(k) or '').strip() else None
hits = []
for r in cc:
    dtcs = [x for x in (r.get('dtcs') or '').split('|') if x]
    if 'P0171' not in dtcs: continue
    p = {'metadata':{'session_id':'00000000-0000-4000-8000-000000000000'},'horizon_ctx':'HORIZON_MODERN','degradation_mode':'FULL_FUSION',
         'gas_lab_output':{'chemical_state':'NORMAL_OPERATION','sample_validity':'VALID','gas_hc':fl(r,'hc'),'gas_co':fl(r,'co'),'gas_co2':fl(r,'co2'),'gas_o2':fl(r,'o2'),'gas_nox':fl(r,'nox')},
         'obd_live_data':{'normalized_obd_lambda':fl(r,'obd_lambda'),'shrtft1':fl(r,'stft_b1'),'longft1':fl(r,'ltft_b1'),'shrtft2':fl(r,'stft_b2'),'longft2':fl(r,'ltft_b2')},
         'dtc_lab_output':{'confirmed_dtcs':dtcs,'routing_tags':['LEAN_HISTORY'],'freeze_frame':{'coolant_temp_c':fl(r,'ff_ect'),'short_term_ft1':fl(r,'ff_stft_b1'),'long_term_ft1':fl(r,'ff_ltft_b1')}}}
    _, d = router.route_case_with_diagnostics(p)
    if d['winner_rule_id'] == 'NF-002': hits.append(r['case_id'])
print('corpus_curated total=', len(cc), 'nf002_hits=', hits)
'@ | C:/4DApp/.venv/Scripts/python.exe -
```
Output: `corpus_curated total= 252 nf002_hits= ['CSV-068', 'YAML-CSV68']`.

Two auxiliary CSVs (`apps/wired/audit_tasks/testcsv_v7/cases_petrol_master_v7.csv` with 20 lines and `labs/comlab/tests/fixtures/comlab_cases.csv` with 25 lines) contain 0 hits for `NF-002`, `case_049`, and `CSV-068`.

## Q2: Four A4 inputs and their verdicts

Baseline probe P1 (`C:/4DApp/recheck/scratch/preauth/probe.py "C:/4DApp/.agy/T-AUD-1131" r1131`):
```text
shim: C:\4DApp/.agy/T-AUD-1131/labs\comlab\registry\integration_shim.py
r1131a                         NF-002          0.96 ABST banner=success | No fault found: clean combustion despite a lean fault code
```

| input | key overrides (on `probe.py` `B` + `FF`) | verdict | score | abstained | banner | shim scored rules |
|---|---|---|---|---|---|---|
| 1. P0171 + MIL | `dtc_confirmed="P0171"`, `dtc_active_mil=True` | `NF-002` | `0.96` | `True` (`margin`) | `success` | `NF-002` `0.96`, `EL-001` `0.901`, `LC-001` `0.90`, `MF-002` `0.85` |
| 2. trims +4/+15 | same + `obd_shrtft1=4`, `obd_longft1=15` | `NF-002` | `0.96` | `True` (`margin`) | `success` | `NF-002` `0.96`, `EL-001` `0.951`, `LC-001` `0.95`, `MF-002` `0.90`, `VL-002` `0.80`, `CF-002` `0.80` |
| 3. freeze frame +35 | same + `ff_long_term_ft1=35` | `NF-002` | `0.96` | `True` (`margin`) | `success` | `NF-002` `0.96`, `EL-001` `0.901`, `LC-001` `0.90`, `MF-002` `0.85` |
| 4. P0171 + U0100 | `dtc_confirmed="P0171,U0100"`, `dtc_active_mil=True` | `LC-001` | `1.00` | `False` | `warning` | `EL-001` `0.901`, `LC-001` `0.90`, `MF-002` `0.85` |

Related diagnostic variants measured in the same run:
- `P0171,P1131` + MIL: `LC-001` `1.00` `abstained=False` `banner=warning` (matches Goal text).
- `P0171` + `active_mil=False`: `NF-002` `0.96` `abstained=True` `banner=success`.
- `P0171` + `active_mil=False` + `obd_shrtft1=4, obd_longft1=15`: `NF-002` `0.96` `abstained=True` `banner=success`.
- `P0171` + `active_mil=False` + `ff_long_term_ft1=35` (or `ff_short_term_ft1=35`): `NF-002` `0.96` `abstained=True` `banner=success`.
- `P0171` + MIL + `ff_long_term_ft1=35` + `obd_module=False`: `LC-001` `1.00` `abstained=False` `banner=warning`.
- `P0171` pending only (`active_mil=False`): `OPTIMAL_HEALTH` `0.00` `abstained=True` `banner=info`.
- `P0171` permanent only (`active_mil=False`): `NF-002` `0.96` `abstained=True` `banner=success`.

Mechanism (code evidence):
- **Why inputs 1–3 return `NF-002` `0.96`:** `labs/comlab/registry/integration_shim.py:1232` checks `_trims_contradict_health(obs) or _health_contradicted(obs)` only when `rule.rule_id == "NF-001"`. `NF-002` bypasses both checks.
- **Why input 3 hides FF `+35`:** `labs/comlab/registry/integration_shim.py:399-400` resolves `shrtft1` and `longft1` live-first with freeze-frame fallback. When live `longft1=0.0` is present, `_PID_DISPATCH` ignores `ff_long_term_ft1=35.0`.
- **Why `NF-002` abstains yet shows green:** `labs/comlab/registry/integration_shim.py:1872-1885` sets `severity = _NO_FAULT_SEVERITY` (`OPTIMAL_HEALTH`) for any `no_fault` winner. `labs/comlab/comlab/core/fault_atlas_router.py:409-411` marks `abstained = True` (`margin`) against rival `LC-001`, but the UI banner still maps `OPTIMAL_HEALTH` to `success`.
- **Why input 4 (and P1131) returns `LC-001` `1.00`:** `labs/comlab/registry/rules/no_fault.json:173` sets `only_codes: ["P0171"]`, blocking `NF-002` when a second code exists. Then `EL-001` (`0.901`) wins in the shim, `LEAN_HISTORY` adds `discriminator_weight: 0.10` (`labs/comlab/comlab/config/tag_discriminator.yaml:26-29`), and `_rechoice_rule_id` (`labs/comlab/comlab/core/fault_atlas_router.py:342-345`) promotes `LC-001` (`0.90 -> 1.00`).
- **Why permanent `P0171` fires `NF-002`:** `labs/comlab/registry/integration_shim.py:789` merges `obs.permanent_dtcs` into `observed` for DTC evidence checks.

Command (A4 inputs and variants):
```powershell
@'
import sys, os, glob, logging
logging.disable(50)
R = r'C:/4DApp/.agy/T-AUD-1131'
sys.path[:0] = [R + '/apps/ui', R + '/apps/wired/v7', R + '/apps/wired'] + sorted(d for d in glob.glob(R + '/labs/*') if os.path.isdir(d))
import ui_payload as u
from wired import composition as c
B = dict(vin='', dna_module=False, use_decoded_dna=False, vin_confidence='NONE', gas_module=True, obd_module=True, dtc_module=False,
         active_number_of_banks=1, active_upstream_o2_type='NARROWBAND', triage_occurs_during='Always', triage_engine_state='Running',
         gas_hc=15, gas_co=.05, gas_co2=15.2, gas_o2=.2, gas_nox=20, gas_lambda_measured=1.0, gas_hc_high=10, gas_co_high=.05,
         gas_co2_high=15.3, gas_o2_high=.1, gas_nox_high=20, obd_upstream_o2_val=.45, obd_shrtft1=0, obd_longft1=0,
         obd_engine_rpm=800, obd_coolant_temp_c=90, obd_fuel_sys_status='CL')
FF = dict(dtc_module=True, ff_calculated_load_pct=20, ff_engine_rpm=800, ff_coolant_temp_c=90, ff_short_term_ft1=0, ff_long_term_ft1=0,
          ff_manifold_pressure_kpa=32, ff_vehicle_speed_kmh=0, ff_ignition_advance_deg=12, ff_intake_air_temp_c=25, ff_maf_gps=2.5,
          ff_throttle_pos_pct=5, ff_fuel_system_status='CL')
for name, o in [
    ('1_p0171_mil', dict(FF, dtc_confirmed='P0171', dtc_active_mil=True)),
    ('2_trims_4_15', dict(FF, dtc_confirmed='P0171', dtc_active_mil=True, obd_shrtft1=4, obd_longft1=15)),
    ('3_ff_35_ltft', dict(FF, dtc_confirmed='P0171', dtc_active_mil=True, ff_long_term_ft1=35)),
    ('4_p0171_u0100', dict(FF, dtc_confirmed='P0171,U0100', dtc_active_mil=True)),
    ('5_p0171_p1131', dict(FF, dtc_confirmed='P0171,P1131', dtc_active_mil=True)),
    ('6_p0171_nomil', dict(FF, dtc_confirmed='P0171', dtc_active_mil=False)),
    ('7_p0171_pending_only', dict(FF, dtc_pending='P0171', dtc_active_mil=False)),
    ('8_p0171_permanent_only', dict(FF, dtc_permanent='P0171', dtc_active_mil=False)),
]:
    r = c.diagnose(u.build_diagnose_payload({**B, **o}))
    v = r.diagnostic_verdict
    print(name, v.fault_code, f'{v.confidence_score:.2f}', 'ABST' if v.abstained else '    ', u.severity_banner(r.performance_analytics.severity_level)[0])
'@ | C:/4DApp/.venv/Scripts/python.exe -
```

## Q3: Option A (retire NF-002) vs Option B (limit NF-002)

Option B checks three predicates on `NF-002`: `obs.active_mil is not True`, `_trims_contradict_health(obs) is False` (`labs/comlab/registry/integration_shim.py:1163-1178`), and `abs(ff_trim) < 15.0` for freeze-frame `short_term_ft1` and `long_term_ft1`.

| case / input | base (`5dc40b5f`) | Option A (retire `NF-002`) | Option B (limit `NF-002`) | reason Option B moves or keeps |
|---|---|---|---|---|
| `CSV-068` (v7) | `NF-002` `0.96` ABST `success` | **MOVED** -> `LC-001` `1.00` `warning` | **MOVED** -> `LC-001` `1.00` `warning` | `dtc_active_mil=true` (`cases_petrol_v7.csv:106`) |
| `YAML-CSV68` (v7) | `NF-002` `0.96` ABST `success` | **MOVED** -> `LC-001` `1.00` `warning` | **MOVED** -> `LC-001` `1.00` `warning` | `dtc_active_mil=true` (`cases_petrol_v7.csv:258`) |
| A4 #1 (`P0171` + MIL) | `NF-002` `0.96` ABST `success` | **MOVED** -> `LC-001` `1.00` `warning` | **MOVED** -> `LC-001` `1.00` `warning` | `active_mil=True` |
| A4 #2 (trims +4/+15) | `NF-002` `0.96` ABST `success` | **MOVED** -> `LC-001` `1.00` `warning` | **MOVED** -> `LC-001` `1.00` `warning` | LTFT `>= 10.0` and total `>= 15.0` |
| A4 #3 (FF +35) | `NF-002` `0.96` ABST `success` | **MOVED** -> `LC-001` `1.00` `warning` | **MOVED** -> `LC-001` `1.00` `warning` | `abs(ff_long_term_ft1) >= 15.0` |
| A4 #4 (`P0171,U0100`) | `LC-001` `1.00` `warning` | unchanged (`LC-001` `1.00`) | unchanged (`LC-001` `1.00`) | `only_codes` already blocks `NF-002` |
| `P0171` (`active_mil=False`, trims `0/0`) | `NF-002` `0.96` ABST `success` | **MOVED** -> `LC-001` `1.00` `warning` | **KEPT** (`NF-002` `0.96` ABST `success`) | Option B does not block clean stored `P0171` without MIL |

Count summary:
- v7 cases moved by Option A: **2** (`CSV-068`, `YAML-CSV68`).
- v7 cases moved by Option B: **2** (`CSV-068`, `YAML-CSV68`).
- v7 cases preserved on `NF-002` by Option B: **0**.
- In `corpus_curated.csv` (without `active_mil`), Option A moves `CSV-068` and `YAML-CSV68` (plus `case_049` only under the `nox=0.0` proxy), whereas Option B moves **0** rows because `active_mil` is absent, live trims are within +/-10 %, and FF trims are blank.

Command (Option A and Option B simulation — monkeypatches in memory, no file writes):
```powershell
@'
import sys, os, glob, logging
logging.disable(50)
R = r'C:/4DApp/.agy/T-AUD-1131'
sys.path[:0] = [R + '/apps/ui', R + '/apps/wired/v7', R + '/apps/wired'] + sorted(d for d in glob.glob(R + '/labs/*') if os.path.isdir(d))
import ui_payload as u
from wired import composition as c
from load_corpus import load_corpus
import registry.integration_shim as shim
orig_init = shim.RegistryV2Router.__init__
shim.RegistryV2Router.__init__ = lambda self, *a, **kw: (orig_init(self, *a, **kw), setattr(self, '_rules', [r for r in self._rules if r.rule_id != 'NF-002']))[0]
for cid, raw, _, _, _ in load_corpus():
    if cid in ('CSV-068', 'YAML-CSV68'):
        r = c.diagnose(raw); v = r.diagnostic_verdict
        print('OPT_A', cid, v.fault_code, f'{v.confidence_score:.2f}', u.severity_banner(r.performance_analytics.severity_level)[0])
'@ | C:/4DApp/.venv/Scripts/python.exe -
```
Option B used the same harness with `shim._build_observation` capturing `dtc_lab_output.freeze_frame` and `shim._score_rule` returning `None` for `NF-002` when `obs.active_mil is True or shim._trims_contradict_health(obs) or abs(float(ff_trim)) >= 15.0`. Both Option A and Option B printed `LC-001 1.00 warning` for `CSV-068` and `YAML-CSV68`.

Tests referencing `NF-002` (9 files):
1. `labs/comlab/registry/tests/test_no_fault_rules.py` (lines 112, 181, 187)
2. `labs/comlab/registry/tests/test_t_aud_110_override_dtc_gating.py` (lines 5, 61, 75, 76)
3. `labs/comlab/registry/tests/test_t_aud_364_ceiling.py` (lines 40, 85, 86, 87)
4. `labs/comlab/registry/tests/test_t_aud_776_d1_nf_only_codes.py` (lines 1, 3, 22, 48, 49, 53, 54)
5. `labs/comlab/tests/test_t_aud_95_g14_align.py` (line 18)
6. `labs/comlab/tests/unit/test_abstain_emit.py` (line 157, comment only)
7. `labs/comlab/tests/unit/test_t_aud_24e_no_fault_window.py` (line 23)
8. `apps/wired/v7/tests/test_c6_sensor_dynamics.py` (lines 78, 79)
9. `apps/wired/v7/tests/test_oracle_repin.py` (lines 9, 162, 163)

Command (test reference count):
```powershell
@'
import pathlib
R = pathlib.Path(r'C:/4DApp/.agy/T-AUD-1131')
for base in ('labs/comlab/registry/tests', 'labs/comlab/tests', 'apps/wired/tests', 'apps/wired/v7/tests'):
    for p in sorted((R / base).rglob('*.py')):
        hits = [i for i, ln in enumerate(p.read_text(encoding='utf-8').splitlines(), 1) if 'NF-002' in ln]
        if hits: print(p.relative_to(R), hits)
'@ | C:/4DApp/.venv/Scripts/python.exe -
```

## Q4: Recommendation and proposed fix row

**Recommendation: Option A (retire `NF-002`).**

Reasons:
1. Option A and Option B move the exact same **2** v7 corpus cases (`CSV-068` and `YAML-CSV68`). Option B keeps `NF-002` alive for **0** v7 cases.
2. Clean idle gas does not disprove a stored `P0171` (Cowork ruling), even with `active_mil=False` or permanent `P0171`. Option B still outputs a green `success` banner (`NF-002` `0.96`) on `1b_p0171_nomil`.
3. Option B needs new raw freeze-frame trim fields on `_Observation` because live trims shadow freeze-frame trims in `_PID_DISPATCH` (`labs/comlab/registry/integration_shim.py:399-400`). Option A removes the dead rule instead of adding a new patch.

**Critical caveat for the fix row.** Neither Option A nor Option B alone turns clean-gas stored `P0171` into an abstained "open question" (`OPTIMAL_HEALTH` `0.00` `ABST` `banner=info`). When `NF-002` does not fire, `EL-001` (`0.901`), `LC-001` (`0.90`, lifted to `1.00` by `LEAN_HISTORY`), and `MF-002` (`0.85`) still fire on `NORMAL_OPERATION` + `P0171` because their `P0171` DTC rows are `SUGGESTIVE` and `_strict_support` (`labs/comlab/registry/integration_shim.py:1443-1474`) accepts one positive DTC row on `NORMAL_OPERATION`. Before running the fix row, Cowork must confirm whether `CSV-068`, `YAML-CSV68`, and A4 inputs 1–3 must land on `LC-001` `1.00` `warning` (retire `NF-002` only) or abstain as `no_rule` (a separate follow-up row for `EL-001`/`LC-001`/`MF-002` on `NORMAL_OPERATION` + `P0171`).

Proposed row:
- **Goal:** Retire `NF-002` from `labs/comlab/registry/rules/no_fault.json`. Remove `NF-002` references from `labs/comlab/registry/integration_shim.py` and the 8 active test files. Update the `CSV-068` and `YAML-CSV68` oracles in `apps/wired/v7/data/cases_petrol_v7.csv` to the decided verdict.
- **Pass line:** `NF-002` does not load from `no_fault.json`. `probe.py <root> r1131` and A4 inputs 1–4 do not return `NF-002` or `banner=success`. `CSV-068` and `YAML-CSV68` match their updated oracles. Targeted pytest suites (`labs/comlab/registry/tests/`, `labs/comlab/tests/unit/test_t_aud_24e_no_fault_window.py`, `labs/comlab/tests/test_t_aud_95_g14_align.py`, `apps/wired/v7/tests/test_c6_sensor_dynamics.py`, `apps/wired/v7/tests/test_oracle_repin.py`) exit 0.
- **Files:**
  - `labs/comlab/registry/rules/no_fault.json`
  - `labs/comlab/registry/integration_shim.py`
  - `apps/wired/v7/data/cases_petrol_v7.csv`
  - `labs/comlab/registry/tests/test_no_fault_rules.py`
  - `labs/comlab/registry/tests/test_t_aud_110_override_dtc_gating.py`
  - `labs/comlab/registry/tests/test_t_aud_364_ceiling.py`
  - `labs/comlab/registry/tests/test_t_aud_776_d1_nf_only_codes.py`
  - `labs/comlab/tests/test_t_aud_95_g14_align.py`
  - `labs/comlab/tests/unit/test_t_aud_24e_no_fault_window.py`
  - `apps/wired/v7/tests/test_c6_sensor_dynamics.py`
  - `apps/wired/v7/tests/test_oracle_repin.py`
  - `labs/comlab/tests/unit/test_abstain_emit.py` (comment cleanup optional)
- **Tier:** 2 (mechanical removal across rule JSON, shim branches, 2 oracle rows, and 8–9 test files, with no new schema or physics).
