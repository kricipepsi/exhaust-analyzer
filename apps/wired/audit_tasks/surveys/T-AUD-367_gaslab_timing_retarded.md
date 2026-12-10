# T-AUD-367 survey: why GASLab emits TIMING_RETARDED on healthy warm-idle gas

Branch `audit-T-AUD-367`, read-only. Follows the OPEN point in `surveys/T-AUD-360_lean_vs_exhaust.md:79-82`.

## Method

Two probes, run from `apps/wired` as `PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe <script> <ids>`
(exit 0). Both import `v7.run_suite` for its sys.path bootstrap (`run_suite.py:20-32`) and build each case the way
`run_suite.run_suite` does (`run_suite.py:264` `raw_inputs = row_to_raw_inputs(row)`, `:284`
`diagnose(raw_inputs, enable_fatal_gates=(tag == "invalid"))`). So the function called is
`wired.composition.diagnose(v7.load_corpus.row_to_raw_inputs(row), ...)`.

- Probe A (`probe367.py CASE-012 CSV-068`) wraps `wired.composition.process` (the GASLab entry that `_run_gaslab`
  calls, `composition.py:478-479`) to capture the `GasReading` and `GasLabContext`, and wraps
  `registry.integration_shim._build_observation` to capture `payload["gas_lab_output"]`. It then replays
  `gaslab.rule_engine.classify` step by step on the captured inputs.
- Probe B (`scan367.py`) runs all 314 rows with the same `_build_observation` wrapper and counts the states.

<details><summary>probe367.py</summary>

```python
import sys, csv
sys.path[:0] = ["v7", "."]
import v7.run_suite  # noqa: F401  -- same sys.path bootstrap as the suite
from v7.load_corpus import DEFAULT_CSV_PATH, row_to_raw_inputs
from wired import composition
from wired.composition import diagnose
from registry import integration_shim as shim
from gaslab import rule_engine as re_
from gaslab.ontology_loader import load_ontology
from gaslab.brettschneider import lambda_chem

cap = {}
_orig_proc = composition.process
def _proc(reading, context):
    cap["reading"], cap["context"] = reading, context
    return _orig_proc(reading, context)
composition.process = _proc
_orig_obs = shim._build_observation
def _obs(payload):
    cap["gas_block"] = payload.get("gas_lab_output")
    o = _orig_obs(payload); cap["obs"] = o; return o
shim._build_observation = _obs

ids = sys.argv[1:]
rows = {r["case_id"]: r for r in csv.DictReader(open(DEFAULT_CSV_PATH, encoding="utf-8"))}
onto = load_ontology(); faults = onto["faults"]
for cid in ids:
    cap.clear(); row = rows[cid]
    res = diagnose(row_to_raw_inputs(row), enable_fatal_gates=(row["tag"] == "invalid"))
    print("==", cid, "tag", row["tag"], "expected_fault_family", row["expected_fault_family"])
    print("  gas_lab_output (payload read by _build_observation):", dict(cap["gas_block"]) if isinstance(cap["gas_block"], dict) else cap["gas_block"])
    print("  obs.chemistry_state:", cap["obs"].chemistry_state)
    r, c = cap["reading"], cap["context"]
    print("  GasReading:", r)
    print("  engine_state:", c.engine_state, "reading_high:", c.reading_high, "fuel_trim:", c.fuel_trim, "lambda_measured:", c.lambda_measured)
    print("  dna: confidence", c.dna.confidence, "euro", c.dna.euro_emission_category, "v112", c.dna.target_lambda_v112, "co_low_idle", c.dna.co_low_idle, "has_catalyst", c.dna.has_catalyst)
    print("  lambda_chem(reading):", lambda_chem(r))
    print("  values:", re_._signature_values(r))
    d = re_._definitive_match(r, c.dna, c.engine_state, onto, block_test_passed=c.block_test_passed, reading_high=c.reading_high, fuel_trim=c.fuel_trim)
    print("  _definitive_match:", d)
    cands = re_._matching_fault_candidates(r, c.engine_state, onto, c.dna)
    print("  step3 candidates:", cands)
    nsig = re_._coc_adjust_normal_bounds(faults["NORMAL_OPERATION"]["signature"], c.dna)
    vals = re_._signature_values(r)
    print("  NORMAL_OPERATION adjusted bounds vs value:", {k: (nsig[k]["min"], nsig[k]["max"], vals[k], nsig[k]["min"] <= vals[k] <= nsig[k]["max"]) for k in re_._GAS_KEYS})
    tsig = faults["TIMING_RETARDED"]["signature"]
    print("  TIMING_RETARDED bounds vs value:", {k: (tsig[k]["min"], tsig[k]["max"], vals[k], tsig[k]["min"] <= vals[k] <= tsig[k]["max"]) for k in re_._GAS_KEYS})
    res_c = re_._resolve_candidates(cands, r, c.dna, onto, c.engine_state, c.reading_high, fuel_trim=c.fuel_trim)
    print("  step4 survivors:", res_c)
    print("  step5 ranks:", sorted((re_._candidate_rank(n, faults), n) for n in res_c))
    print("  classify():", re_.classify(r, c.dna, c.engine_state, onto, block_test_passed=c.block_test_passed, reading_high=c.reading_high, fuel_trim=c.fuel_trim))
```
</details>

## Q1

**Payload.** Probe A output (the `FaultAtlasRouter loaded …` log lines are dropped):

```
== CASE-012 tag viable expected_fault_family lean_condition
  gas_lab_output (payload read by _build_observation): {'chemical_state': 'TIMING_RETARDED', 'gas_co': 0.06, 'gas_hc': 20, 'gas_co2': 14.5, 'gas_o2': 0.4, 'gas_nox': 40, 'lambda_chem': 1.022036496136629, 'sample_validity': <SampleValidity.VALID: 'VALID'>, 'lambda_measured': 1.01, 'high_idle_hc': 40, 'high_idle_co': 0.03, 'high_idle_lambda': 1.1891022389109351, 'pre_post_cat_hc_delta_ppm': None, 'pre_post_cat_co_delta_pct': None}
  obs.chemistry_state: TIMING_RETARDED
== CSV-068 tag viable expected_fault_family lean_condition
  gas_lab_output (payload read by _build_observation): {'chemical_state': 'TIMING_RETARDED', 'gas_co': 0.08, 'gas_hc': 10, 'gas_co2': 15.2, 'gas_o2': 0.3, 'gas_nox': 35, 'lambda_chem': 1.0154667828186732, 'sample_validity': <SampleValidity.VALID: 'VALID'>, 'lambda_measured': 1.0, 'high_idle_hc': None, 'high_idle_co': None, 'high_idle_lambda': None, 'pre_post_cat_hc_delta_ppm': None, 'pre_post_cat_co_delta_pct': None}
  obs.chemistry_state: TIMING_RETARDED
```

**The field** is `gas_lab_output.chemical_state`. `_build_observation` reads it at
`labs/comlab/registry/integration_shim.py:551-557`:

```python
    gas = payload.get("gas_lab_output") or {}
    chem_raw = gas.get("chemical_state")
    sample_validity = gas.get("sample_validity")
    ...
    if chem_raw is not None and sample_validity != "INVALID":
        try:
            chemistry_state = ChemistryState(chem_raw)
```

Its writer is `apps/wired/wired/composition.py:482` `chemical_state=_enum_value(gas_payload.chemical_state),`, where
`gas_payload = process(reading, context)` (`:479`). GASLab sets it at `labs/gaslab/gaslab/process.py:39`
(`chem_state, validity = classify(...)`) and `:69` (`chemical_state=chem_state`). `sample_validity` is VALID, so no
abstention applies.

## Q2

**Inputs to `classify`** (Probe A):

```
CASE-012  GasReading(hc=20, co=0.06, co2=14.5, o2=0.4, nox=40)
  engine_state: STABILIZED_IDLE reading_high: GasReading(hc=40, co=0.03, co2=12.5, o2=2.5, nox=80) fuel_trim: None lambda_measured: 1.01
  dna: confidence PARTIAL euro EURO_1 v112 None co_low_idle None has_catalyst True
  lambda_chem(reading): 1.022036496136629
CSV-068   GasReading(hc=10, co=0.08, co2=15.2, o2=0.3, nox=35)
  engine_state: STABILIZED_IDLE reading_high: None fuel_trim: None lambda_measured: 1.0
  dna: confidence PARTIAL euro EURO_1 v112 None co_low_idle None has_catalyst True
  lambda_chem(reading): 1.0154667828186732
```

The λ that bound matching uses is the Brettschneider `lambda_chem(reading)` (`rule_engine.py:91-103`,
`"lambda": lambda_chem(reading)`), not `lambda_measured`: 1.022 against 1.01 measured (CASE-012), and 1.015 against
1.00 (CSV-068).

**The path through `classify` (`labs/gaslab/gaslab/rule_engine.py:433-479`):**

1. Step 0/0b (`:446-451`): not CRANKING, not COLD_OPEN_LOOP_INVALID.
2. Step 2 `_definitive_match` (`:456`): Probe A printed `_definitive_match: None` for both cases.
3. Step 3 bound match (`:467` `_matching_fault_candidates`). A fault matches only when every one of six channels sits
   inside its box (`:111-113` `signature[gas_key]["min"] <= values[gas_key] <= signature[gas_key]["max"]`). Printed:
   `step3 candidates: ['TIMING_RETARDED', 'FLAT_CAMSHAFT', 'WORN_PISTON_RINGS', 'VVT_FAILURE']` (both cases).
4. Step 4 differentiators (`:470` → `resolution.apply_differentiators`). Printed survivors: CASE-012
   `['TIMING_RETARDED', 'FLAT_CAMSHAFT', 'VVT_FAILURE']` (the mechanical-wear router drops WORN_PISTON_RINGS, because
   reading_high is present and no leaf condition holds); CSV-068 keeps all four (no reading_high). TIMING_RETARDED
   has no `differentiator_edges` (`gas_lab_ontology.yaml:247-256`), so nothing removes it.
5. Step 5 emit (`:478` `best = min(candidates, key=lambda n: _candidate_rank(n, faults))`). The rank is
   `(signature_type == "catch_all", _specificity)` (`:36-44`). `_specificity` is the sum of `max - min` over the six
   channels (`:29-33`), so the narrowest box wins.

**The rule that yields TIMING_RETARDED** is its ontology box, `labs/gaslab/gaslab/data/gas_lab_ontology.yaml:247-256`:

| line | channel | edge | CASE-012 value | in? | CSV-068 value | in? |
|---|---|---|---|---|---|---|
| :251 | hc | `{ min: 0, max: 100 }` | 20 | yes | 10 | yes |
| :252 | co | `{ min: 0.0, max: 0.5 }` | 0.06 | yes | 0.08 | yes |
| :253 | co2 | `{ min: 11.0, max: 16.0 }` | 14.5 | yes | 15.2 | yes |
| :254 | o2 | `{ min: 0.0, max: 0.5 }` | 0.4 | yes | 0.3 | yes |
| :255 | nox | `{ min: 0, max: 50 }` | 40 | yes | 35 | yes |
| :256 | lambda | `{ min: 0.97, max: 1.03 }` | 1.0220 | yes | 1.0155 | yes |

(Probe A line `TIMING_RETARDED bounds vs value:` prints these six tuples, all `True`, for both cases.)

**Why NORMAL_OPERATION is not a candidate.** Its box (`gas_lab_ontology.yaml:93-102`), after
`_coc_adjust_normal_bounds` (`rule_engine.py:146` replaces CO max with the Euro ceiling; `confidence PARTIAL`, so no
CoC λ window): Probe A printed

```
CASE-012 NORMAL_OPERATION adjusted bounds vs value: {'hc': (0, 35, 20.0, True), 'co': (0.1, 0.5, 0.06, False), 'co2': (14.5, 16.0, 14.5, True), 'o2': (0.0, 0.35, 0.4, False), 'nox': (0, 100, 40.0, True), 'lambda': (0.995, 1.005, 1.022036496136629, False)}
CSV-068  NORMAL_OPERATION adjusted bounds vs value: {'hc': (0, 35, 10.0, True), 'co': (0.1, 0.5, 0.08, False), 'co2': (14.5, 16.0, 15.2, True), 'o2': (0.0, 0.35, 0.3, True), 'nox': (0, 100, 35.0, True), 'lambda': (0.995, 1.005, 1.0154667828186732, False)}
```

NORMAL fails on three edges: CO min 0.1 (`:98` `co:  { min: 0.1, max: 0.3 }`, values 0.06 / 0.08), λ
0.995-1.005 (`:102`, Brettschneider λ 1.022 / 1.015), and O2 max 0.35 (`:100`, CASE-012 only, 0.4). So healthy gas
with CO below 0.1 % or Brettschneider λ outside ±0.005 cannot be NORMAL_OPERATION and falls into the wider fault boxes.

**Competing states and scores** (Probe A `step5 ranks`; tuple = `(is_catch_all, width)`):

```
CASE-012: [((False, 156.06), 'TIMING_RETARDED'), ((False, 204.06), 'FLAT_CAMSHAFT'), ((True, 25055.0), 'VVT_FAILURE')]
CSV-068:  [((False, 156.06), 'TIMING_RETARDED'), ((False, 202.56), 'WORN_PISTON_RINGS'), ((False, 204.06), 'FLAT_CAMSHAFT'), ((True, 25055.0), 'VVT_FAILURE')]
classify(): (<ChemicalSignature.TIMING_RETARDED: 'TIMING_RETARDED'>, <SampleValidity.VALID: 'VALID'>)   # both cases
```

The competitor boxes (`gas_lab_ontology.yaml:300-310` FLAT_CAMSHAFT, `:390-401` WORN_PISTON_RINGS) have the same HC,
CO, O2 and λ edges as TIMING_RETARDED. The width difference is NOx max (`:255` 50 against 100: TIMING_RETARDED
narrower by 50) minus CO2 (min 11.0 against 13.0 / 14.5: TIMING_RETARDED wider by 2.0 / 3.5). That gives the gaps
48.0 (204.06 − 156.06) and 46.5 (202.56 − 156.06). TIMING_RETARDED wins step 5 because its NOx edge is the narrowest. The ranking adds ppm and % widths without scaling, so HC and NOx dominate the sum.

**NOx link (out of scope, not ruled):** the deciding edge is NOx `max: 50` (`:255`). See row T-AUD-358 (NOx-idle
wiki family W0406/W0526/W1480).

The COMLab family for this state is `ignition_fault` (`labs/gaslab/gaslab/family_map.py:41`
`ChemicalSignature.TIMING_RETARDED: "ignition_fault",  # wiki: GAS_WIKI §7.13`).

## Q3

**Command** (from `apps/wired`): `PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe /tmp/scan367.py`. The
script wraps `_build_observation` as in Probe A and runs every row of `DEFAULT_CSV_PATH` through `diagnose(...)`,
with lab log output redirected:

```python
cap = {}
_o = shim._build_observation
def _obs(p):
    o = _o(p); cap["chem"] = o.chemistry_state; cap["raw"] = (p.get("gas_lab_output") or {}).get("chemical_state"); return o
shim._build_observation = _obs
rows = list(csv.DictReader(open(DEFAULT_CSV_PATH, encoding="utf-8")))
n = reached = err = 0; tr = []; raw_tr = 0
for row in rows:
    n += 1; cap.clear()
    try:
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            diagnose(row_to_raw_inputs(row), enable_fatal_gates=(row["tag"] == "invalid"))
    except Exception:
        err += 1
    if "chem" in cap:
        reached += 1
        if cap["raw"] == "TIMING_RETARDED": raw_tr += 1
        if cap["chem"] is not None and cap["chem"].value == "TIMING_RETARDED":
            tr.append((row["case_id"], row["expected_fault_family"], row["tag"]))
```

**Output** (26 s, exit 0):

```
cases 314 reached _build_observation 302 raised 3
gas_lab_output.chemical_state == TIMING_RETARDED: 65 ; obs.chemistry_state == TIMING_RETARDED: 65
by expected_fault_family: [('misfire', 14), ('lean_condition', 12), ('no_fault', 12), ('ecu_fault', 8), ('sensor_fault', 8), ('catalyst_failure', 5), ('mechanical_wear', 3), ('rich_mixture', 2), ('invalid_input', 1)]
by tag: {'viable': 64, 'invalid': 1}
cases: era1_006 era2_013 era2_016 era2_017 era3_002 era3_008 era3_009 era3_020 CASE-009 CASE-012 CASE-013 CASE-015 CASE-025 CASE-026 CASE-028 CASE-032 CASE-034 CASE-036 CASE-040 CASE-043 CSV-001 CSV-005 CSV-025 CSV-043 CSV-066 CSV-068 CSV-072 CSV-107 CSV-108 ECU-002 ECU-007 EXP-N016 EXT-204 EXT-205 EXT-207 EXT-208 EXT-213 EXT-220 EXT-226 EXT-228 EXT-230 EXT-231 EXT-232 EXT-233 EXT-237 PDF-HI-005 PDF-HI-010 TC-046 YAML-CSV1 YAML-CSV25 YAML-CSV43 YAML-CSV5 YAML-CSV66 YAML-CSV68 YAML-CSV72 YAML-PDF_4G_05 YAML-PDF_HI_005 YAML-TC1 YAML-TC22 YAML-TC36 YAML-TC46 case_004 case_027 case_028 case_046
```

**65 of 314 cases** (302 reach `_build_observation`) reach the rule engine with `TIMING_RETARDED`. None of the 65
expects `ignition_fault`, the family `family_map.py:41` maps the state to. The corpus has 4 `ignition_fault` cases
(`era3_003`, `CASE-035`, `EXP-N026`, `PDF-4G-04`, from the CSV filter on `expected_fault_family == 'ignition_fault'`),
and none of them is in the list. The 3 raised and 9 other non-reaching cases were not broken down (not asked).

## Q4

**Code citation.** Every edge of the box cites `GAS_WIKI §7.13` (`gas_lab_ontology.yaml:248`
`citation: "GAS_WIKI §7.13"`, and the inline comments `:251-256`). GAS_WIKI single-file is retired; the chunk corpus is
canonical (`labs/gaslab/wiki/00_index.md:69`). §7.13 is `FAULT_TIMING_RETARDED` in
`labs/gaslab/wiki/05_fault_atlas_part_a.md:97`. Its idle vector, `:99`:

> `- **gas_vector (idle):** HC **300–800 ppm** | CO 0.05–0.15 % | CO₂ **< 11 %** | O₂ **1.5–3.5 %** | NOₓ **0–5 ppm** | λ **1.05–1.15 (false lean)**`

**Claims** (`labs/gaslab/audit_tasks/wikiaudit/claims.csv`; the other named register,
`apps/wired/audit_tasks/labaudit/gaslab_wiki_claims.csv`, does not exist: `ls` → "No such file or directory"):

| edge (ontology) | code claim | code value | wiki claim (`05_fault_atlas_part_a.md:99`) | wiki value | code claim `suspect` column | verdict |
|---|---|---|---|---|---|---|
| hc `:251` | W1548 (C1353) | 0 – 100 ppm | W0461 (C0395) | 300–800 ppm | "the wiki gives HC 300–800 ppm at idle for this fault (W0461)" | W1548 PARTLY (`verdicts.csv:509`, S095/P0132, T-AUD-334); W0461 OPEN (FACTS F1654) |
| co `:252` | W1549 | 0.0 – 0.5 % | W0462 | 0.05–0.15 % | "the wiki gives CO 0.05–0.15 % at idle for this fault (W0462)" | W1549 PARTLY (`verdicts.csv:510`, T-AUD-334); W0462 OPEN |
| co2 `:253` | W1550 | 11.0 – 16.0 % | W0463 | < 11 % | "the wiki gives CO2 < 11 % at idle for this fault (W0463)" | W1550 OPEN (`local_ruling/RULING_T-AUD-300.csv:17`); W0463 OPEN |
| o2 `:254` | W1551 | 0.0 – 0.5 % | W0464 | 1.5–3.5 % | "the wiki gives O2 1.5–3.5 % at idle for this fault (W0464)" | OPEN (FACTS F1986); W0464 OPEN |
| nox `:255` | W1552 | 0 – 50 ppm | W0465 | 0–5 ppm | "the wiki gives NOx 0–5 ppm at idle for this fault (W0465)" | OPEN (FACTS F1987); W0465 OPEN |
| lambda `:256` | W1553 (C1358) | 0.97 – 1.03 | W0466 | 1.05–1.15 (false lean) | "the wiki gives a false-lean λ 1.05–1.15 at idle for this fault (W0466)" | OPEN (FACTS F1988); W0466 OPEN |

Source of the rows: the `claims.csv` and `FACTS.csv` extract one-liners in the progress note. Claim → fact from
`FACT_MEMBERS.csv:3295-3304` (W0461-W0466 → F1654-F1659) and `:3700-3705` (W1548-W1553 → F1983-F1988). FACTS rows:
`F1983 … W1548=PARTLY,PARTLY`, `F1984 … W1549=PARTLY,PARTLY`, `F1985`-`F1988 … OPEN`, `F1654`-`F1659 … OPEN`.

- The PARTLY verdicts on W1548/W1549 come from a no-catalyst idle paper value ("HC 48 ppm (47-49 ppm) at idle, no
  catalytic converter, ignition advance 5 ° at idle", `verdicts.csv:509`), so the source is not a retarded-timing
  measurement.
- `local_ruling/RULING_T-AUD-300.csv:15-17` hold W1548-W1550 at status OPEN, with the note "Cited source (L0526) gives a 100 vppm HC
  statutory idle inspection limit, not a measured value under TIMING_RETARDED."

**RULINGS.csv:** no row. Command: a scan of `labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv` (84 data rows, header
`anchor,status,fix_value,dispute,row,note`) for the 12 claim ids, and
`grep -n "C135[3-8]\|C046\|ontology.yaml:2[45][0-9]\|05_fault_atlas_part_a.md:99\|TIMING_RETARDED" RULINGS.csv`,
printed nothing. Anchors in that file are `CK` ids (`CK0244,CONFIRMED`, …).

**Known finding.** The ledger already holds this defect as F-C2-4, deferred (`labs/gaslab/audit_tasks/PROGRESS.md:35`):
"F-C2-4 (HIGH): TIMING_RETARDED box is pre-v2 and holds a healthy idle. Measured inline and rejected: re-boxing to the
GASWIKI-05 idle vector moved 66 of 314 corpus verdicts (46 TIMING_RETARDED -> WORN_PISTON_RINGS, whose box also holds
a healthy idle), family accuracy 221 -> 217, broke 2 unit pins, … Needs a coordinated re-box of TIMING_RETARDED,
WORN_PISTON_RINGS (wiki idle HC 100-150) and WORN_ENGINE, after the T-GASA-F14 λ ruling".

**The NORMAL_OPERATION edges that reject these cases** (context for Q2; the claims are from `claims.csv` filtered on
`gas_lab_ontology.yaml` lines 98/100/102; facts from `FACT_MEMBERS.csv`/`FACTS.csv`; rulings from `RULINGS.csv`):

| edge | claim | fact | status |
|---|---|---|---|
| CO `0.1 – 0.3` (`:98`) | W1477, suspect column "RESOLVED T-GASA-18 (was 0.1 – 0.45; legal idle limit 0.3 …)" | F0273 CONFIRMED, "ruled T-AUD-352 (RULINGS.csv CK0535)" | `RULINGS.csv:33` CK0535 CONFIRMED: "kept: NF-001 co <= 0.3 is the S001 legal idle limit 0.3 %; no lower edge, because a lower CO is cleaner, never a fault (0.1-0.3 % names the healthy band; the code holds its upper edge)." |
| O2 `0.0 – 0.35` (`:100`) | W1479 | F0275 CONFIRMED, "ruled T-AUD-352 (RULINGS.csv CK0537)" | `RULINGS.csv:83` CK0537 CONFIRMED: "kept: NF-001 o2 <= 0.5 stays: S023 "<.5% balanced" holds when CO < 0.5 %, …" |
| λ `0.995 – 1.005` (`:102`) | W1481 | F1626 OPEN | no RULINGS row |

The CK0535 and CK0537 rulings name the COMLab rule NF-001 (CO ≤ 0.3, no lower edge; O2 ≤ 0.5). The GASLab
NORMAL_OPERATION box, which shares their facts, holds CO min 0.1 and O2 max 0.35. I report this only; I make no ruling.
