# Survey: Full-mode VIN map for v7 petrol cases (`T-AUD-1151`)

Base commit: `826d2f40` (worktree branch `agy/T-AUD-1151`).
P1 cited `c5930e09` at `apps/wired/audit_tasks/PROGRESS.md:69` and `C:/4DApp/recheck/scratch/comlab_20261224/REPORT.md:44`.
Input CSV: `apps/wired/v7/data/cases_petrol_v7.csv` (read-only and untouched).

## Q1

Answer: **0** of `293` viable v7 cases name make, model, and a 1990-2010 year.
**0** of `293` viable v7 cases match a `HIGH`-decoding VIN from the VINLab test pool on make and year.

`cases_petrol_v7.csv` has `314` rows (`293` `viable`, `21` `invalid`).
It has no `make`, `model`, or `year` columns.
`VinDNA` has no `model` attribute (`AttributeError: 'VinDNA' object has no attribute 'model'`).
The model name for every v7 case is `NO LOCAL SOURCE`.

### P1 reconciliation

`REPORT.md:44` states `0 of 293 viable v7 cases run in full mode (257 PARTIAL, 37 NONE)`.
`seeds_repo.json` and `seeds_main.json` hold `295` seeds: `293` viable cases plus `BASE_PART` and `BASE_FULL`.
Across all `295` seeds, `metadata.vin_confidence` counts `258` `PARTIAL` and `37` `NONE`.
Across the `293` viable cases only, live `decode_vehicle(vin)` and `seeds_repo.json` both give `0` `HIGH`, `258` `PARTIAL`, and `35` `NONE`.

Command (from repository root):

```powershell
C:/4DApp/.venv/Scripts/python.exe -c "import json,collections; [print(f, 'all=', collections.Counter(v['req']['metadata']['vin_confidence'] for v in d.values()), 'viable=', collections.Counter(v['req']['metadata']['vin_confidence'] for k,v in d.items() if not k.startswith('BASE'))) for f in ('seeds_repo.json','seeds_main.json') for d in [json.load(open('C:/4DApp/recheck/scratch/comlab_20261224/'+f))]]"
```

### Viable case counts

| subset | count | source or reason |
|---|---:|---|
| Total rows in `cases_petrol_v7.csv` | 314 | `tag`: `293` `viable`, `21` `invalid` |
| Viable cases naming make, model, and 1990-2010 year | 0 | `NO LOCAL SOURCE` (no `make`/`model`/`year` columns; no `VinDNA.model`) |
| Viable cases naming a 1990-2010 year in text columns | 4 | `EXP-N001` (`1999`), `EXP-N003` (`1997`), `EXP-N006` (`1996`), `EXP-N009` (`2006`); no make or model |
| Viable cases decoding `PARTIAL` with make and 1990-2010 year | 258 | `WBA4W9C5ZLYYYYYYY` (`238`), `WME01MC01XH072806` (`19`), `WVWZZZ1KZAP012480` (`1`) |
| Viable cases raising `YearOutOfScopeError` (`NONE` fallback) | 35 | `WDD1690321J749046` (`17`), `WDD1770441J098476` (`10`), `TMAD251CAGJ331435` (`6`), `W0LGM6ET6E1072040` (`2`) |
| Viable cases decoding `HIGH` | 0 | matches `B4` in `REPORT.md:44` |
| Unique 17-char tokens in `labs/vinlab/**/*.py` (`modes.py` pool) | 97 | `44` `PARTIAL`, `28` `YearOutOfScopeError`, `16` `NONE`, `5` `HIGH`, `4` `VINDecodeError` |
| Unique 17-char tokens in all non-graph/non-db `labs/vinlab/**/*` | 1622 | `819` `PARTIAL`, `756` `YearOutOfScopeError`, `34` `NONE`, `8` `VINDecodeError`, `5` `HIGH` |
| Viable cases matching a `HIGH` pool VIN on make + year | 0 | no `BMW 1990`, `smart 1999`, or `Volkswagen 2010` `HIGH` VIN exists in `labs/vinlab` |
| Viable cases matching a `HIGH` pool VIN on make only | 238 | `WBA1B9100A1234567` (`BMW`, `2010`, `HIGH`) vs placeholder `WBA4W9C5ZLYYYYYYY` (`BMW`, `1990`, `PARTIAL`) |

Text-column false hits excluded from the count of `4`:
- `era2_009` matches `Seat` inside `"Leaking Fuel Injector Pintle Needle Seat"`.
- `EXT-202` matches `2000` inside `"above 2000 RPM"`.
- `CSV-127`, `CSV-128`, and `EXT-216` contain `2026` inside audit ruling dates.

### Why each of the 7 v7 corpus VINs fails `HIGH`

| case VIN | viable | WMI make | char 10 | decode result | cause (`path:line`) |
|---|---:|---|---|---|---|
| `WBA4W9C5ZLYYYYYYY` | 238 | `BMW` | `L` (`1990`) | `PARTIAL`, `BMW`, `1990` | `wmi.csv:13140`, `years.csv:2`, `vds_engine_map.csv:889` (`B58B30`, blank `majority_share`) |
| `WME01MC01XH072806` | 19 | `smart` | `X` (`1999`) | `PARTIAL`, `smart`, `1999` | `wmi.csv:13183`, `years.csv:11`, `vds_engine_map.csv:9945` (`majority_share` `0.684`); `decoder.py:911` does not drop year because `vin[3:9]` is `01MC01` |
| `WVWZZZ1KZAP012480` | 1 | `Volkswagen` | `A` (`2010`) | `PARTIAL`, `Volkswagen`, `2010` | `wmi.csv:13205`, `years.csv:22`, `vds_engine_map.csv:11427` (`majority_share` `0.296`, dropped by `vds_engine_weak` at `decoder.py:628-629`) |
| `WDD1690321J749046` | 17 | `Mercedes-Benz` | `1` | `YearOutOfScopeError` (`NONE`) | `wmi.csv:13159`, `_TYPE_CODE_WMIS` at `decoder.py:140` and `911` drops year for `169032`, raising at `decoder.py:612` |
| `WDD1770441J098476` | 10 | `Mercedes-Benz` | `1` | `YearOutOfScopeError` (`NONE`) | `wmi.csv:13159`, `_TYPE_CODE_WMIS` at `decoder.py:140` and `911` drops year for `177044`, raising at `decoder.py:612` |
| `TMAD251CAGJ331435` | 6 | `HYUNDAI` | `G` (`2016`) | `YearOutOfScopeError` (`NONE`) | `wmi.csv:12975`, `years.csv:28`, out of `1990-2010` scope at `decoder.py:616` |
| `W0LGM6ET6E1072040` | 2 | `Opel` | `E` (`2014`) | `YearOutOfScopeError` (`NONE`) | `wmi.csv:13114`, `years.csv:26`, out of `1990-2010` scope at `decoder.py:616` |

Command to reproduce the corpus VIN decode table and text-column scan (run with `PYTHONPATH` pointing to the worktree's `labs/*` and `apps/*`):

```powershell
@'
import csv, re, collections
from wired.composition import decode_vehicle
rows = list(csv.DictReader(open('apps/wired/v7/data/cases_petrol_v7.csv', encoding='utf-8', newline='')))
viable = [r for r in rows if r['tag'] == 'viable']
print('total:', len(rows), 'viable:', len(viable), 'tags:', collections.Counter(r['tag'] for r in rows))
for v in sorted(set(r['vin'] for r in viable)):
    n = sum(1 for r in viable if r['vin'] == v)
    try:
        d = decode_vehicle(v)
        print(v, n, d.confidence.name, d.make, d.model_year, d.cylinder_count, d.engine_displacement_liters, d.number_of_banks)
    except Exception as e:
        print(v, n, 'ERR', type(e).__name__, str(e))
yr_pat = re.compile(r'\b(19[7-9]\d|20[0-2]\d)\b')
for r in viable:
    for k in ('case_id', 'source_ref', 'library_conclusion', 'viability_note'):
        if yr_pat.search(r.get(k, '')):
            print('YEAR_TEXT:', r['case_id'], r['vin'], k, repr(r[k][:90]))
'@ | C:/4DApp/.venv/Scripts/python.exe -
```

Command to decode the VINLab test pool (`modes.py:16-18` `*.py` scan and full `labs/vinlab` scan):

```powershell
@'
import glob, os, re, collections
from wired.composition import decode_vehicle
def scan(pattern, skip_dirs=()):
    pool = set()
    for f in glob.glob(pattern, recursive=True):
        if not os.path.isfile(f): continue
        if any(s in f for s in skip_dirs) or f.endswith(('.db', '.sqlite')): continue
        pool |= set(re.findall(r'\b[A-HJ-NPR-Z0-9]{17}\b', open(f, encoding='utf-8', errors='ignore').read()))
    c, high = collections.Counter(), []
    for v in sorted(pool):
        try:
            d = decode_vehicle(v)
            c[d.confidence.name] += 1
            if d.confidence.name == 'HIGH':
                high.append((v, d.make, d.model_year, d.cylinder_count, d.engine_displacement_liters, d.number_of_banks, d.emissions.upstream_o2_type.name, d.emissions.egr_equipped, d.air_metering_architecture.has_maf_sensor))
        except Exception as e:
            c[type(e).__name__] += 1
    return len(pool), c, high
print('py:', scan('labs/vinlab/**/*.py'))
print('all:', scan('labs/vinlab/**/*', ('\\graph\\', '/graph/', '\\__pycache__\\')))
'@ | C:/4DApp/.venv/Scripts/python.exe -
```

Note on upstream corpora: `cases_petrol_v7.csv` cites `cases/cases_petrol_master_v5.csv` (`238` viable) and `cases_petrol_era_v1.csv` (`55` viable).
Neither file exists inside this worktree (`NO LOCAL SOURCE`).

## Q2

CSV written: `apps/wired/audit_tasks/surveys/T-AUD-1151_full_mode_vins.csv`.
Columns: `case_id,make,model,year,vin,confidence`.
Rows: `293` data rows (every viable v7 case) plus `1` header row.

Column contents:
- `make` and `year`: decoded values from `decode_vehicle(row["vin"])` for the `258` `PARTIAL` rows, blank for the `35` `YearOutOfScopeError` rows.
- `model`: blank for all `293` rows (`NO LOCAL SOURCE`).
- `vin`: blank for all `293` rows because `0` viable cases match any `HIGH`-decoding VINLab pool VIN on make and year.
- `confidence`: current `decode_vehicle(row["vin"])` confidence (`258` `PARTIAL`, `35` `NONE`, `0` `HIGH`).

Command that writes and counts `T-AUD-1151_full_mode_vins.csv`:

```powershell
@'
import csv, collections
from wired.composition import decode_vehicle
with open('apps/wired/v7/data/cases_petrol_v7.csv', newline='', encoding='utf-8') as f:
    viable = [r for r in csv.DictReader(f) if r['tag'] == 'viable']
cache, out, confs = {}, [], collections.Counter()
for r in viable:
    v = r['vin']
    if v not in cache:
        try:
            d = decode_vehicle(v)
            cache[v] = (d.make, '', str(d.model_year), d.confidence.name)
        except Exception:
            cache[v] = ('', '', '', 'NONE')
    make, model, year, conf = cache[v]
    confs[conf] += 1
    out.append({'case_id': r['case_id'], 'make': make, 'model': model, 'year': year, 'vin': '', 'confidence': conf})
with open('apps/wired/audit_tasks/surveys/T-AUD-1151_full_mode_vins.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=['case_id', 'make', 'model', 'year', 'vin', 'confidence'])
    w.writeheader()
    w.writerows(out)
print('wrote:', len(out), confs)
'@ | C:/4DApp/.venv/Scripts/python.exe -
```

### The 5 `HIGH`-decoding VINs in the VINLab test pool

| VIN | make | year | cyl | L | banks | upstream O2 | EGR | MAF | source (`path:line`) |
|---|---|---:|---:|---:|---:|---|---|---|---|
| `JF1BC5CL0A1234567` | `Subaru` | 2010 | 4 | 1.994 | 1 | `WIDEBAND_AFR` | True | True | `labs/vinlab/tests/unit/test_decoder.py:49` |
| `JF1GG9LK43G020691` | `Subaru` | 2003 | 4 | 1.994 | 2 | `WIDEBAND_AFR` | True | True | `labs/vinlab/tests/unit/test_euro_unknown_horizon.py:27` |
| `SCCLNBBL0AA000001` | `Lotus` | 2010 | 4 | 1.796 | 1 | `WIDEBAND_AFR` | True | True | `labs/vinlab/tests/unit/test_decoder.py:149` |
| `VF7SA5FR8AW511081` | `CITROEN` | 2010 | 4 | 1.598 | 1 | `NARROWBAND` | False | False | `labs/vinlab/tests/unit/test_decoder.py:21` |
| `WBA1B9100A1234567` | `BMW` | 2010 | 6 | 2.979 | 1 | `WIDEBAND_AFR` | True | False | `labs/vinlab/tests/unit/test_decoder.py:61` |

`WBA1B9100A1234567` does not match the `238` `BMW` rows.
Those rows reuse the placeholder VIN `WBA4W9C5ZLYYYYYYY` (`1990`, `B58B30` at `vds_engine_map.csv:889`).
`WBA1B9100A1234567` is a `2010` `N55B30A` (`vds_engine_map.csv:752`).
A repo-wide scan across `apps/` and `labs/` checked `1927` unique tokens.
It excluded `graph/`, `__pycache__/`, `runs/`, and `surveys/`, and found `8` further `HIGH` VINs (`13` total):
- `JF1GD70635L506644` (`Subaru`, `2005`), `SCCVA111X7HP81717` (`Lotus`, `2007`), `WBANE5350A1234567` (`BMW`, `2010`).
- `SHHFK27606U016704` (`Honda`, `2006`), `SHHFK27607U057224` (`Honda`, `2007`), `SHHFK27608U008070` (`Honda`, `2008`), `SHHFK27608U047722` (`Honda`, `2008`), `SHHFN14408U006350` (`Honda`, `2008`).

None of those `8` VINs match `smart`, `Volkswagen`, `Mercedes-Benz`, `HYUNDAI`, `Opel`, or `BMW 1990`.

Command for the repo-wide check:

```powershell
@'
import glob, os, re
from wired.composition import decode_vehicle
seen, high = set(), []
for root_dir in ('apps', 'labs'):
    for f in glob.glob(f'{root_dir}/**/*', recursive=True):
        if not os.path.isfile(f): continue
        if any(s in f for s in ('\\graph\\', '/graph/', '\\__pycache__\\', '\\runs\\', '/runs/', '\\surveys\\', '/surveys/')): continue
        if not f.endswith(('.py', '.csv', '.json', '.md', '.txt', '.yaml', '.yml')): continue
        for v in re.findall(r'\b[A-HJ-NPR-Z0-9]{17}\b', open(f, encoding='utf-8', errors='ignore').read()):
            if v in seen or v.isalpha() or v.isdigit(): continue
            seen.add(v)
            try:
                d = decode_vehicle(v)
                if d.confidence.name == 'HIGH':
                    high.append((v, d.make, d.model_year))
            except Exception:
                pass
print('checked:', len(seen), 'HIGH:', len(high))
for x in sorted(high): print(' ', x)
'@ | C:/4DApp/.venv/Scripts/python.exe -
```

## Q3

No viable case maps by car identity to a `HIGH` pool VIN.
A full-mode pass in `run_suite.py` must run viable cases under a representative `HIGH` VIN profile, as `modes.py:12` does.
It must not edit `cases_petrol_v7.csv`.

### Functions to touch

1. `apps/wired/v7/run_suite.py:410-426` (`__main__` `argparse`): add an opt-in flag such as `--full-mode-vin` (or `--vin-mode`, default off so the basic baseline is unchanged) and pass it into `run_suite()`.
2. `apps/wired/v7/run_suite.py:194-202` (`run_suite`): accept the optional VIN override parameter and record the mode and VIN in the JSON summary written at `run_suite.py:386-406`.
3. `apps/wired/v7/run_suite.py:249-293` (case loop): when full mode is active, run `viable` rows with `{**row, "vin": full_mode_vin}` passed to `row_to_raw_inputs()`.
   Skip `tag == "invalid"` rows so invalid-VIN gates keep their original VIN.
   Print basic-mode and full-mode pass counts separately when a caller runs both passes.
4. `apps/wired/v7/load_corpus.py:285-311` (`row_to_raw_inputs`): keep two input-adaptation bugs in mind before running a `HIGH` VIN pass:
   - **Wideband lambda bound:** `load_corpus.py:297-299` forwards `obd_pid_oxygen_sensor_volts` verbatim as `pid_wideband_equivalence_ratio`.
     `16` viable rows (`PDF-4G-01` to `PDF-4G-05`, `PDF-HI-001`, `PDF-HI-002`, `PDF-HI-005`, `PDF-HI-006`, `PDF-HI-010`, `REAL-001` to `REAL-005`, `RULE-CO-1`) hold `0.0`, which fails `_OBD_WIDEBAND_LAMBDA_MIN = 0.7` (`apps/wired/wired/composition.py:472-476`).
     A full-mode pass using a `WIDEBAND_AFR` VIN (`WBA1B9100A1234567`, `JF1BC5CL0A1234567`, `JF1GG9LK43G020691`, `SCCLNBBL0AA000001`) must map `0.0` or skip those rows instead of triggering `OBD_INPUT_OUT_OF_RANGE`.
     A `NARROWBAND` `HIGH` VIN (`VF7SA5FR8AW511081`) avoids this abort.
   - **Bank-2 inputs:** `load_corpus.py:285-289` populates `shrtft2`/`longft2` only when `obd.get("number_of_banks", 1) == 2`.
     Only `3` viable rows (`CSV-111`, `case_008`, `case_022`) set `obd_number_of_banks=2`.
     If a full-mode pass uses a 2-bank VIN (`JF1GG9LK43G020691`), the runner must align `obd["number_of_banks"]`, `shrtft2`, and `longft2` as `modes.py:37` does.
5. `apps/wired/wired/composition.py`: no edit needed. `diagnose()` already activates the full-mode path when `vin_dna["confidence"] == "HIGH"`:
   - `downstream_o2_present` from DNA (`composition.py:253-254`).
   - `COMLab` `vin_confidence=HIGH` (`composition.py:590`).
   - `OBDLab` `confidence=HIGH` (`composition.py:850`).
   - `DTCLab` `DtcVinConfidence.HIGH` `CATALYST_HISTORY` and `EGR_HISTORY` gates (`composition.py:889-902`).

Command confirming the `16` `0.0` O2 rows, `3` bank-2 rows, and `0` `override_upstream_o2_type` rows:

```powershell
@'
import csv
from wired.composition import _OBD_WIDEBAND_LAMBDA_MIN, _OBD_WIDEBAND_LAMBDA_MAX
rows = [r for r in csv.DictReader(open('apps/wired/v7/data/cases_petrol_v7.csv', encoding='utf-8', newline='')) if r['tag'] == 'viable']
oob = [r['case_id'] for r in rows if r.get('obd_pid_oxygen_sensor_volts', '').strip() and not (_OBD_WIDEBAND_LAMBDA_MIN <= float(r['obd_pid_oxygen_sensor_volts']) <= _OBD_WIDEBAND_LAMBDA_MAX)]
nb2 = [r['case_id'] for r in rows if r.get('obd_number_of_banks', '').strip() == '2']
ovr = [r['case_id'] for r in rows if r.get('override_upstream_o2_type', '').strip()]
print('bounds:', _OBD_WIDEBAND_LAMBDA_MIN, _OBD_WIDEBAND_LAMBDA_MAX, 'oob:', len(oob), oob)
print('nb2:', len(nb2), nb2, 'override_upstream_o2_type:', len(ovr))
'@ | C:/4DApp/.venv/Scripts/python.exe -
```

Proposed row:
- **Goal:** Add an opt-in full-mode pass to `apps/wired/v7/run_suite.py` beside the unchanged basic pass.
  Run viable v7 cases with representative `HIGH` VINs from the VINLab test pool: `VF7SA5FR8AW511081`, `WBA1B9100A1234567`, and `JF1GG9LK43G020691`.
  Do not edit `cases_petrol_v7.csv`.
- **Pass line:** Default `run_suite.py` output stays byte-identical to baseline.
  The full-mode flag logs `vin_confidence=HIGH` for every run case.
  Wideband runs handle the `16` `obd_pid_oxygen_sensor_volts == 0.0` rows without false `OBD_INPUT_OUT_OF_RANGE`.
  Output shows basic-mode and full-mode summaries side by side, and `test_run_suite.py` passes with `0` crashes.
- **Files:** `apps/wired/v7/run_suite.py`, `apps/wired/v7/load_corpus.py`, `apps/wired/v7/tests/test_run_suite.py`.
- **Tier:** 2.
