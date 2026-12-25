# Survey: Synthetic NOx cases in v7 (`T-AUD-1141`)

Base commit: `5dc40b5f` (worktree branch `agy/T-AUD-1141`). Pinned value P1 cited `c5930e09` and reproduces on `5dc40b5f` (`254` of `314` rows).
CSV input: `apps/wired/v7/data/cases_petrol_v7.csv` (read-only and untouched).

## Q1

P1 reproduces: `254` of `314` rows have `provenance_flags_json["gas_nox"] == "synthetic"`.
The remaining `60` rows have `"observed"`.

### Counts table

| subset | total | viable | scored | char_excl | invalid |
|---|---:|---:|---:|---:|---:|
| All rows | 314 | 293 | 270 | 23 | 21 |
| Synthetic `gas_nox` | 254 | 233 | 216 | 17 | 21 |
| Synthetic `gas_nox == 0` | 38 | 28 | 28 | 0 | 10 |
| Synthetic `gas_nox > 0` | 216 | 205 | 188 | 17 | 11 |
| Observed `gas_nox` | 60 | 60 | 54 | 6 | 0 |
| Observed `gas_nox == 0` | 0 | 0 | 0 | 0 | 0 |
| Synthetic `gas_nox_high` | 31 | 31 | 29 | 2 | 0 |
| Synthetic `gas_nox_high == 0` | 0 | 0 | 0 | 0 | 0 |

Command (run from repository root):

```powershell
@'
import csv, json
from collections import Counter
with open("apps/wired/v7/data/cases_petrol_v7.csv", newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
pf = lambda r: json.loads(r["provenance_flags_json"] or "{}")
is_syn = lambda r: pf(r).get("gas_nox") == "synthetic"
is_zero = lambda r: (r["gas_nox"] or "").strip() in ("0", "0.0")
is_syn_hi = lambda r: pf(r).get("gas_nox_high") == "synthetic"
is_hi_zero = lambda r: (r["gas_nox_high"] or "").strip() in ("0", "0.0")
is_excl = lambda r: r["accuracy_excluded"].strip().lower() == "true"
is_inv = lambda r: r["tag"].strip() == "invalid"
for name, pred in [
    ("All rows", lambda r: True),
    ("syn gas_nox", is_syn),
    ("syn gas_nox == 0", lambda r: is_syn(r) and is_zero(r)),
    ("syn gas_nox > 0", lambda r: is_syn(r) and not is_zero(r) and (r["gas_nox"] or "").strip() != ""),
    ("obs gas_nox", lambda r: pf(r).get("gas_nox") == "observed"),
    ("obs gas_nox == 0", lambda r: pf(r).get("gas_nox") == "observed" and is_zero(r)),
    ("syn gas_nox_high", is_syn_hi),
    ("syn gas_nox_high == 0", lambda r: is_syn_hi(r) and is_hi_zero(r)),
]:
    sub = [r for r in rows if pred(r)]
    print(f"{name:22} total={len(sub)} viable={sum(r['tag']=='viable' for r in sub)} "
          f"scored={sum(not is_inv(r) and not is_excl(r) for r in sub)} "
          f"char_excl={sum(not is_inv(r) and is_excl(r) for r in sub)} "
          f"invalid={sum(is_inv(r) for r in sub)}")
print("syn_hi_without_syn:", [r["case_id"] for r in rows if is_syn_hi(r) and not is_syn(r)])
print("pf_value_sets:", Counter(tuple(sorted(set(pf(r).values()))) for r in rows))
print("by_source:", Counter((r["source_ref"].split(":")[0], pf(r).get("gas_nox"), r["tag"], is_excl(r)) for r in rows))
print("invalid_not_excl:", [r["case_id"] for r in rows if is_inv(r) and not is_excl(r)])
'@ | C:/4DApp/.venv/Scripts/python.exe -
```

### Key findings on provenance

1. `provenance_flags_json` does not isolate `gas_nox`. It labels every populated field of each row uniformly.
   - `253` rows have only `synthetic` values.
   - `59` rows have only `observed` values.
   - `1` row (`era2_012`) has `observed` plus `sentinel` on `obd_coolant_temp_c`.
   - `1` row (`case_021`) has `synthetic` plus `sentinel` on `obd_coolant_temp_c`.
2. By `source_ref`, all `55` rows from `cases_petrol_era_v1.csv` are `observed` (`49` scored, `6` `char_excl`).
   Only `5` rows from `cases/cases_petrol_master_v5.csv` are `observed`: `REAL-001` (`gas_nox=14`), `REAL-002` (`141`), `REAL-003` (`30`), `REAL-004` (`13`), and `REAL-005` (`1183`).
   All other `254` rows from `cases/cases_petrol_master_v5.csv` are `synthetic`.
3. Every `synthetic` `gas_nox_high` row (`31` rows) is already a subset of the `254` `synthetic` `gas_nox` rows. None has `gas_nox_high == 0`.
4. One `invalid` row (`case_002`, `gas_nox=80`, `synthetic`) has `accuracy_excluded=false`.
   `apps/wired/v7/run_suite.py:319-324` skips `case_002` from `Accuracy Cases` because `if tag == "invalid":` runs before `elif accuracy_excluded:`.
5. No row has an empty `gas_nox` string.

### The 28 viable rows with synthetic `gas_nox == 0`

All `28` are currently scored (`accuracy_excluded=false`). They split into `26` running-engine cases and `2` cranking non-starters (`case_006`, `case_040`).

- **4G cases (`9`):** `PDF-4G-02`, `PDF-4G-03`, `PDF-4G-04`, `PDF-4G-05`, `YAML-PDF_4G_01`, `YAML-PDF_4G_02`, `YAML-PDF_4G_03`, `YAML-PDF_4G_04`, `YAML-PDF_4G_05`.
- **HI cases (`8`):** `PDF-HI-001`, `PDF-HI-002`, `PDF-HI-007`, `PDF-HI-008`, `YAML-PDF_HI_001`, `YAML-PDF_HI_002`, `YAML-PDF_HI_005`, `YAML-PDF_HI_006`.
- **TC cases (`8`):** `TC-048`, `YAML-TC1`, `YAML-TC12`, `YAML-TC22`, `YAML-TC36`, `YAML-TC37`, `YAML-TC46`, `YAML-TC47`.
- **Explicit 4-gas sentinel (`1`):** `case_017` (`apps/wired/v7/data/cases_petrol_v7.csv:303`, `"4-gas analyser with NOx=0 (must not fire nox_low)"`).
- **Cranking non-starters (`2`):** `case_006` (`apps/wired/v7/data/cases_petrol_v7.csv:293`, `HC=0`, `CO=0.0`, `CO2=0.04`, `O2=20.9`, `NOx=0`) and `case_040` (`apps/wired/v7/data/cases_petrol_v7.csv:313`, same gas values).

Count check: `9 + 8 + 8 + 1 + 2 = 28`.
The other `10` synthetic `gas_nox == 0` rows are `invalid` and excluded. They are `CASE-047`, `CSV-081`, `CSV-083`, `YAML-CSV81`, `YAML-CSV83`, `YAML-PDF_HI_007`, `YAML-PDF_HI_008`, `YAML-TC11`, `YAML-TC21`, and `YAML-TC48`.

Command to list the `38` rows and inspect gas values for the `28` viable rows:

```powershell
@'
import csv, json
with open("apps/wired/v7/data/cases_petrol_v7.csv", newline="", encoding="utf-8") as f:
    for lineno, r in enumerate(csv.DictReader(f), start=2):
        pf = json.loads(r["provenance_flags_json"] or "{}")
        if pf.get("gas_nox") == "synthetic" and (r["gas_nox"] or "").strip() in ("0", "0.0"):
            print(f"L{lineno}: {r['case_id']} tag={r['tag']} excl={r['accuracy_excluded']} "
                  f"HC={r['gas_hc']} CO={r['gas_co']} CO2={r['gas_co2']} O2={r['gas_o2']} NOx={r['gas_nox']}")
'@ | C:/4DApp/.venv/Scripts/python.exe -
```

## Q2

All `10` 4G cases have **NO LOCAL SOURCE**.
Every row cites `cases/cases_petrol_master_v5.csv:<case_id>`, and that file is absent from the clone (`Test-Path cases/cases_petrol_master_v5.csv` prints `False`).

Prior source audits in the repository confirm that no primary document exists for these `10` cases:

- `apps/wired/audit_tasks/testcsv_v7/slices/S02.md:46-50` records `DROP | none found` for `PDF-4G-01` to `PDF-4G-05`.
- `apps/wired/audit_tasks/testcsv_v7/slices/S04.md:29-33` records `DROP | none found` for `YAML-PDF_4G_01` to `YAML-PDF_4G_05`.

### 4G cases and derived-artefact NOx values

| case_id | CSV line | v7 `gas_nox` | source doc | derived in-repo record |
|---|---:|---:|---|---|
| `PDF-4G-01` | `L223` | `850` | `NO LOCAL SOURCE` | `corpus_curated.csv:46` (`850.0`, `"NOx 850 ppm: elevated — hot lean burn or stuck-open EGR fingerprint."`) |
| `PDF-4G-02` | `L224` | `0` | `NO LOCAL SOURCE` | `corpus_curated.csv:47` (`0.0`, `"NOx 0: 4-gas analyser unmeasured channel"`) |
| `PDF-4G-03` | `L225` | `0` | `NO LOCAL SOURCE` | `corpus_curated.csv:48` (`0.0`, `"NOx 0: 4-gas analyser unmeasured channel"`) |
| `PDF-4G-04` | `L226` | `0` | `NO LOCAL SOURCE` | `corpus_curated.csv:49` (`0.0`, `"NOx 0: 4-gas analyser unmeasured channel"`) |
| `PDF-4G-05` | `L227` | `0` | `NO LOCAL SOURCE` | `corpus_curated.csv:50` (`0.0`, `"NOx 0: 4-gas analyser unmeasured channel"`) |
| `YAML-PDF_4G_01` | `L263` | `0` | `NO LOCAL SOURCE` | `corpus_curated.csv:77` (`0.0`, `"NOx 0: 4-gas analyser unmeasured channel"`) |
| `YAML-PDF_4G_02` | `L264` | `0` | `NO LOCAL SOURCE` | `corpus_curated.csv:78` (`0.0`, `"NOx 0: 4-gas analyser unmeasured channel"`) |
| `YAML-PDF_4G_03` | `L265` | `0` | `NO LOCAL SOURCE` | `corpus_curated.csv:79` (`0.0`, `"NOx 0: 4-gas analyser unmeasured channel"`) |
| `YAML-PDF_4G_04` | `L266` | `0` | `NO LOCAL SOURCE` | `corpus_curated.csv:80` (`0.0`, `"NOx 0: 4-gas analyser unmeasured channel"`) |
| `YAML-PDF_4G_05` | `L267` | `0` | `NO LOCAL SOURCE` | `corpus_curated.csv:81` (`0.0`, `"NOx 0: 4-gas analyser unmeasured channel"`) |

`corpus_curated.csv` is under `labs/comlab/registry/corpus_curated.csv`. It is CSV-derived, not an independent source.
`labs/comlab/registry/corpus_meta.json:547-596` sets `"source": "csv"` for `PDF-4G-01` to `PDF-4G-05`.

### `PDF-4G-01` (NOx 850) contradiction

- `apps/wired/v7/data/cases_petrol_v7.csv:223` sets `gas_nox=850` with `viability_note` `"Pre-cat readings; NOx high before cat"`.
- `labs/comlab/registry/docs/Vol5.md:48,51` (a derived era table) groups `PDF-4G-01 to PDF-4G-05` and `YAML-PDF_4G_01 to YAML-PDF_4G_05` together as `NOx (unmeasured)`.
- `apps/wired/v7/data/cases_petrol_v7.csv:263` (`YAML-PDF_4G_01`, `"Preconditioning - Catalyst Out"`) has `gas_nox=0`.
- No independent source confirms whether `850` ppm on `PDF-4G-01` came from a 5-gas analyser or a hand-authored CSV entry.

### Operating envelope and engine handling

- `labs/gaslab/wiki/01_role_boundaries_dna_ingestion.md:56`: `"5-gas analysers only (no 4-gas fallback — NOₓ channel required)"`.
- `labs/gaslab/wiki/08_diagnostic_tactics.md:40`: `"| 5-gas analyser confirmed (NOₓ channel live) | Operating envelope; no 4-gas fallback |"`.
- `labs/gaslab/gaslab/contracts.py:179`: `if not (0 <= self.nox <= 5_000):`. Zero is accepted as a valid reading.
- `labs/gaslab/gaslab/rule_engine.py:487`: `and reading.nox < masking.get("nox_threshold", 50)`. Zero enters low-NOx matching boxes with no sentinel guard.

## Q3

All options were evaluated in-memory using `v7.load_corpus.row_to_raw_inputs`, `wired.composition.diagnose`, and `v7.run_suite.score_case`.
No tracked CSV file was edited, and no file was written outside the worktree.

### Option comparison

| option | rule | Accuracy Cases | Accuracy % | Family hit | Family % | Char. cases |
|---|---|---:|---:|---:|---:|---:|
| Baseline | current CSV | 128/270 | 47.41% | 232/270 | 85.93% | 23 ran, 0 errored |
| Option A | exclude synthetic `gas_nox == 0` | 115/242 | 47.52% | 209/242 | 86.36% | 51 ran, 0 errored |
| Option B | exclude every synthetic `gas_nox` | 27/54 | 50.00% | 45/54 | 83.33% | 239 ran, 0 errored |
| Option C | keep and flag | 128/270 | 47.41% | 232/270 | 85.93% | 23 ran, 0 errored |

Per-dimension failure counts (Accuracy Cases only):

| option | fault_code | confidence | perception_gap | fault_family | state | demotion_note_contains |
|---|---:|---:|---:|---:|---:|---:|
| Baseline / Option C | 69 | 88 | 65 | 38 | 14 | 4 |
| Option A | 64 | 74 | 62 | 33 | 11 | 4 |
| Option B | 19 | 22 | 8 | 9 | 4 | 0 |

Per-family accuracy (family hit, Accuracy Cases only):

| family | Baseline / Option C | Option A | Option B |
|---|---:|---:|---:|
| `cam_timing` | 8/10 (80.00%) | 8/10 (80.00%) | 2/3 (66.67%) |
| `catalyst_failure` | 18/23 (78.26%) | 18/21 (85.71%) | 3/3 (100.00%) |
| `ecu_fault` | 27/31 (87.10%) | 25/29 (86.21%) | 1/1 (100.00%) |
| `exhaust_leak` | 10/10 (100.00%) | 8/8 (100.00%) | 2/2 (100.00%) |
| `ignition_fault` | 3/3 (100.00%) | 3/3 (100.00%) | 1/1 (100.00%) |
| `lean_condition` | 36/42 (85.71%) | 36/42 (85.71%) | 8/11 (72.73%) |
| `mechanical_wear` | 0/5 (0.00%) | 0/5 (0.00%) | 0/1 (0.00%) |
| `misfire` | 64/69 (92.75%) | 56/58 (96.55%) | 12/13 (92.31%) |
| `no_fault` | 13/15 (86.67%) | 11/13 (84.62%) | 1/1 (100.00%) |
| `non_starter` | 6/6 (100.00%) | 4/4 (100.00%) | 3/3 (100.00%) |
| `rich_mixture` | 31/33 (93.94%) | 25/27 (92.59%) | 9/9 (100.00%) |
| `sensor_fault` | 16/23 (69.57%) | 15/22 (68.18%) | 3/6 (50.00%) |

Among the `28` viable synthetic `gas_nox == 0` rows, `13` pass overall and `15` fail overall.
On `fault_family`, `23` pass and `5` fail (`PDF-4G-02`, `PDF-4G-05`, `YAML-PDF_4G_01`, `YAML-PDF_4G_05`, `YAML-PDF_HI_006`).

Command (run from repository root):

```powershell
@'
import csv, json, logging, sys
from pathlib import Path
from collections import Counter
logging.disable(50)
root = Path.cwd()
sys.path[:0] = [
    str(root / "apps/wired/v7"), str(root / "apps/wired"), str(root / "apps/ui"),
    str(root / "labs/comlab"), str(root / "labs/obdlab"), str(root / "labs/dtclab"),
    str(root / "labs/dnalab"), str(root / "labs/vinlab"), str(root / "labs/gaslab"),
    str(root / "labs/symptomlab"),
]
from v7.load_corpus import DEFAULT_CSV_PATH, row_to_raw_inputs
from v7.run_suite import score_case
from wired.composition import diagnose
with open(DEFAULT_CSV_PATH, newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
records = []
for r in rows:
    tag = r["tag"]
    result_dict = raised = None
    try:
        result_dict = diagnose(row_to_raw_inputs(r), enable_fatal_gates=(tag == "invalid")).model_dump()
    except Exception as e:
        raised = e
    outcomes = score_case(result_dict, r, raised)
    crashed = (raised is not None and r.get("expected_crash_abort", "none").strip() == "none")
    pf = json.loads(r["provenance_flags_json"] or "{}")
    is_syn = pf.get("gas_nox") == "synthetic"
    is_syn_0 = is_syn and (r["gas_nox"] or "").strip() in ("0", "0.0")
    records.append((r, outcomes, (not crashed) and all(v != "FAIL" for v in outcomes.values()), is_syn, is_syn_0, raised is not None))
for label, pred in [
    ("Baseline", lambda s, s0: False),
    ("Option A", lambda s, s0: s0),
    ("Option B", lambda s, s0: s),
    ("Option C", lambda s, s0: False),
]:
    acc_tot = acc_pass = char_ran = char_err = fam_hit = 0
    dim_fail = Counter()
    for r, outcomes, passed, s, s0, err in records:
        if r["tag"] == "invalid":
            continue
        if r["accuracy_excluded"].lower() == "true" or pred(s, s0):
            char_err += int(err); char_ran += int(not err)
        else:
            acc_tot += 1; acc_pass += int(passed); fam_hit += int(outcomes["fault_family"] == "PASS")
            for k, v in outcomes.items():
                if v == "FAIL": dim_fail[k] += 1
    print(label, f"{acc_pass}/{acc_tot} ({acc_pass/acc_tot*100:.2f}%)",
          f"fam={fam_hit}/{acc_tot} ({fam_hit/acc_tot*100:.2f}%)",
          f"char={char_ran} ran/{char_err} err", dict(dim_fail))
'@ | C:/4DApp/.venv/Scripts/python.exe -
```

## Q4

Recommend **Option A** (exclude synthetic `gas_nox == 0` rows from `Accuracy Cases` via `accuracy_excluded=true`).

- **Why not Option B:** `provenance_flags_json` marks entire rows `synthetic` (`254/314`), not only `gas_nox`. Option B removes `216/270` (`80.0%`) of the scored corpus and leaves `1` case each in `ecu_fault`, `ignition_fault`, `mechanical_wear`, and `no_fault`.
- **Why not Option C:** Keeping `gas_nox == 0` in the score violates the 5-gas rule in `labs/gaslab/wiki/01_role_boundaries_dna_ingestion.md:56`. `gaslab` treats `0` as a live `0 ppm` reading (`labs/gaslab/gaslab/rule_engine.py:487`), so unknown NOx still enters low-NOx boxes.
- **Why Option A:** It removes the `28` viable rows with filled-in `NOx=0`. It keeps `242/270` (`89.6%`) of the scored corpus and all `12` fault families. Accuracy moves from `128/270` (`47.41%`) to `115/242` (`47.52%`). Family hit moves from `232/270` (`85.93%`) to `209/242` (`86.36%`).
- **Two decisions for the fix row:** First, decide if cranking non-starters `case_006` and `case_040` stay scored or move to characterization. Both show ambient air (`O2=20.9%`, `CO2=0.04%`, `NOx=0`). Second, keep `PDF-4G-01` (`gas_nox=850`) marked `NO LOCAL SOURCE` until a primary source arrives or the row drops. `case_017` already reads `"4-gas analyser with NOx=0 (must not fire nox_low)"`, so excluding it matches its role.

Proposed row:
- **Goal:** Set `accuracy_excluded=true` in `apps/wired/v7/data/cases_petrol_v7.csv` for viable rows with synthetic `gas_nox == 0`. That is `28` rows, or `26` if `case_006` and `case_040` stay scored. Record the restated v7 accuracy and family-hit baselines.
- **Pass line:** No viable running-engine row with synthetic `gas_nox == 0` stays `accuracy_excluded=false`. `run_suite.py` reports `115/242` (`47.52%`) accuracy and `209/242` (`86.36%`) family hit for `28` exclusions, or the restated count for `26`. Engine crashes stay `0`, and `PDF-4G-01` carries `NO LOCAL SOURCE`.
- **Files:** `apps/wired/v7/data/cases_petrol_v7.csv` (and the yardstick/baseline doc if Cowork rebinds the v7 baseline).
- **Tier:** 2.
