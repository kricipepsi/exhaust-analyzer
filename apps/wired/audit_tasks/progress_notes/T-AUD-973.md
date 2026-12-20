# T-AUD-973 progress note — upstream exhaust-leak state (963-Q14)

## Baseline (First action, 2026-12-19T07:39:06Z)

Worktree: `C:\4DApp\.agy\T-AUD-973` (branch `agy/T-AUD-973`, expected per worktree lane rules).

```text
git status --porcelain       -> (empty)
git branch --show-current    -> agy/T-AUD-973
git rev-parse --short HEAD   -> 6cdc7410  (BASE)
```

Preconditions: all 7 required files exist (`checked`, no `MISSING` line):
`labs/gaslab/wiki/05_fault_atlas_part_a.md`, `labs/gaslab/gaslab/contracts.py`,
`labs/gaslab/gaslab/rule_engine.py`, `labs/gaslab/gaslab/resolution.py`,
`labs/gaslab/gaslab/data/gas_lab_ontology.yaml`, `labs/comlab/registry/rules/exhaust_leak.json`,
`apps/wired/v7/run_suite.py`.

Import check (with `PYTHONPATH="$PWD\labs\gaslab;$PWD\labs\comlab;$PWD\apps\wired"`):
- `gaslab`: `C:\4DApp\.agy\T-AUD-973\labs\gaslab\gaslab\__init__.py`
- `comlab`: `C:\4DApp\.agy\T-AUD-973\labs\comlab\comlab\__init__.py`
- `wired`: `C:\4DApp\.agy\T-AUD-973\apps\wired\wired\__init__.py`
- `registry`: `C:\4DApp\.agy\T-AUD-973\labs\comlab\registry\__init__.py`

Verification steps 1–4 on `BASE` (`6cdc7410`):
```text
1. labs/gaslab:   611 passed, 1 skipped, 4 deselected in 27.74s   (exit 0)
2. labs/comlab:   1352 passed, 5 skipped in 15.26s                (exit 0; restored labs/comlab/registry/docs/case_library.html)
3. apps/wired:    337 passed in 86.33s                            (exit 0)
4. v7/run_suite:  Accuracy Cases: 120/274 passed (43.80%)         (exit 0)
5. git status:    (empty)
```

## Readiness challenge

- (a) Starting state matches task: clean worktree on `agy/T-AUD-973` at `BASE = 6cdc7410`, all 7 precondition files present, all 3 pytest suites green (`611`, `1352`, `337` passed; 0 failed/error), and `v7/run_suite.py` prints `Accuracy Cases: 120/274 passed (43.80%)`.
- (b) Test fails for the intended reason: on `BASE`, `EXHAUST_AIR_LEAK_UPSTREAM` does not exist, a reading inside the R1 box with `fuel_trim=15.0` returns `RICH_MISFIRE` (`hc=350, co=3.5, co2=11.0, o2=2.5, nox=30`), `EXHAUST_AIR_LEAK` (`hc=80, co=2.5, co2=11.8, o2=2.5, nox=30`), `UNCLASSIFIED` (`hc=80, co=2.5, co2=12.5, o2=1.5, nox=30`), or `INCOMPLETE_OXIDATION` (`hc=400, co=4.2, co2=11.0, o2=1.2, nox=30`), and `RegistryV2Router.route_case()` on `chemical_state="EXHAUST_AIR_LEAK_UPSTREAM"` ignores the unknown label and routes to `CF-001` (`catalyst_failure`) instead of `exhaust_leak`.
- (c) Independently derived decisive expected value compared with test: by dry-mass-balance and the R1 wiki box (`CO 0.9–5.5 %`, `O2 0.6–3.1 %`, `CO2 9.9–14.2 %`, `λ 0.87–1.12`, `fuel_trim >= +10 %`), our in-memory simulation routes `556/568` triangle-valid R1-box readings at `fuel_trim=15.0` (and `10.0`) to `EXHAUST_AIR_LEAK_UPSTREAM` (leaving only the `12` Priority-85 `IGNITION_MISFIRE` masking points), changes `0/568` readings at `fuel_trim in (None, 0.0, 9.9)`, keeps downstream leaks on `EXHAUST_AIR_LEAK`, and in COMLab routes `EXHAUST_AIR_LEAK_UPSTREAM` via `EL-001` (`confidence_score=0.951` solo, `1.0` with `longft1 >= 10.0` + `P0171`) to `exhaust_leak`.
- (d) No contradiction or missing decision prevents implementation: every enum mirror, vocabulary guard, family map, reachability test, and overlap audit pair has been located and listed in `## Plan` below (per `### Files to touch ###` and R5).
- (e) Teach-back: We add a new GASLab `ChemicalSignature` state `EXHAUST_AIR_LEAK_UPSTREAM` backed by the `GASWIKI-05 §FAULT_EXHAUST_AIR_LEAK` (`963-Q14`) box and gated on positive idle fuel trim (`>= +10.0 %`) so upstream exhaust leaks separate cleanly from both downstream `EXHAUST_AIR_LEAK` and `RICH_MISFIRE`, and we wire it as a `DEFINITIVE` chemistry consumer in `labs/comlab/registry/rules/exhaust_leak.json` (`EL-001`) plus its COMLab enum/hint mirrors. The decisive checks are the new GASLab unit test (positive trim emits `EXHAUST_AIR_LEAK_UPSTREAM`, no/flat trim does not, downstream leak stays `EXHAUST_AIR_LEAK`, mutant dropping trim fails `(b)`), the new COMLab registry test routing `EXHAUST_AIR_LEAK_UPSTREAM` to `exhaust_leak`, and green gaslab/comlab/wired suites with before/after `v7/run_suite.py` scores reported.

## Assumptions worked past

- **Branch name & commits:** Worktree lane rules (`T-AUD-973.go.txt`) put this run on `agy/T-AUD-973` and forbid `git commit`/`git checkout`; Cowork commits on promotion. Restoring `labs/comlab/registry/docs/case_library.html` uses `git restore` instead of `git checkout`.
- **Baseline drift since authoring:** Authoring baselines were `601` / `1332` / `327` / `122/274`. On `BASE = 6cdc7410` (after subsequent T-AUD-97x/98x/99x commits), baselines are `611` / `1352` / `337` / `120/274` with 0 failures.
- **Wiki unchanged (Out of scope):** `OBD_VOCABULARY.md` and `GAS_VOCABULARY.md` are not modified. Therefore `labs/comlab/tests/unit/test_vocabulary.py` adds `"EXHAUST_AIR_LEAK_UPSTREAM"` to `_WIKI_PENDING` (matching the existing pattern for `COOLANT_LEAK_INTERNAL` and `CAM_TIMING_*`).
- **`fuel_trim` meaning (T-AUD-993 out of scope):** This plan explicitly relies on `fuel_trim` carrying the **idle closed-loop fuel trim** (signed %, at `STABILIZED_IDLE`), matching `rule_engine.py` (`T-AUD-975`, `T-AUD-979`, `§4.4` leak split) and `GASWIKI-05 §FAULT_EXHAUST_AIR_LEAK` upstream bullet (`+10 to +25 %`).

---

## R2 Survey (on BASE `6cdc7410`)

### 1. Where `rule_engine.py` sends a CO-and-O2-high reading today

- **Masking rule (Priority 85, `labs/gaslab/gaslab/rule_engine.py:392-403`):** `hc > 1000 and o2 > 3.0 and nox < 50 and co <= 2.6` -> `IGNITION_MISFIRE` (fires on the `3.0 < o2 <= 3.1`, `hc > 1000`, `co <= 2.6` sliver of the R1 box).
- **Cam-timing rule (Priority 82, `rule_engine.py:406-455`):** `hc > 1000` (or `reading_high`), `o2 >= 1.2`, `co > 0`, `λ in [1.03, 1.18]` -> `CAM_TIMING_*`.
- **Collision rule (Priority 80, `rule_engine.py:465-493`):** entered only when `co > co_tier_max` (`0.3` with cat / `1.5` no-cat) **AND** `o2 > 2.0`:
  1. **Leak arm (`rule_engine.py:475-480`):** `co + co2 < leak_co_co2_max` (`15.0`, `gas_lab_ontology.yaml:51`), `hc <= 100`, and `not _is_undiluted_lean_mixture(...)` -> `EXHAUST_AIR_LEAK`. This captures CO-high upstream-leak readings with normal HC (`<= 100`) and `O2 > 2.0` even though CO (`0.9–5.5 %`) far exceeds the downstream leak CO band (`0.0–0.5 %`).
  2. **Rich-misfire arm (`rule_engine.py:482-493`):** `(lchem < 1.0 or (lchem < 1.19 and hc > 1000)) and co > 0.5` -> `RICH_MISFIRE`. This captures CO-high upstream-leak readings with `hc > 100` (or `co + co2 >= 15.0`) and `O2 > 2.0` when `λ < 1.0` (or `hc > 1000`).
  3. Any `O2 > 2.0` reading with `hc in (100, 1000]` and `λ >= 1.0` falls through the collision rule to bound matching (`INCOMPLETE_COMBUSTION` or `UNCLASSIFIED`).
- **Low-O2 half of the R1 box (`0.6 <= O2 <= 2.0`):** never enters the collision rule (`o2 <= 2.0`); goes straight to Step 3–5 bound matching (`UNCLASSIFIED`, `RICH_MIXTURE`, `POA_SIGNATURE`, `INCOMPLETE_OXIDATION`, `INCOMPLETE_COMBUSTION`, `CATALYST_NOT_LIGHTING_OFF`).

### 2. R1-box grid counts on `BASE` (`6cdc7410`)

Grid definition (purely over the R1 box, `STABILIZED_IDLE`, default Euro 4 PORT NA NARROWBAND `has_catalyst=True`, `egr_equipped=False`, `confidence="HIGH"`):
- `CO`: `[0.9, 1.5, 2.5, 3.5, 4.5, 5.5]` (6 points, `0.9–5.5 %`)
- `O2`: `[0.6, 1.1, 1.6, 2.1, 2.6, 3.1]` (6 points, `0.6–3.1 %`)
- `CO2`: `[9.9, 10.8, 11.7, 12.6, 13.4, 14.2]` (6 points, `9.9–14.2 %`)
- `HC`: `[50, 100, 250, 425, 1200]` (5 points spanning normal `<=100`, moderate `250`, published-case `425`, masking-band `1200`)
- `NOx`: `30` ppm
- Filtered to `0.87 <= lambda_chem(reading) <= 1.12`: **1,032 total points** (`497 VALID`, `71 EXTERNAL_O2_SUSPECT`, `464 INVALID` where `CO + CO2 + O2 < 14.0` or `> 18.0`; **568 triangle-valid points**: `306` with `O2 <= 2.0`, `262` with `O2 > 2.0`).

| State on `BASE` (`trim=None`, `0.0`, and `15.0` — identical) | All 1,032 pts | Triangle-valid 568 pts | `O2 <= 2.0` (306 valid) | `O2 > 2.0` (262 valid) |
|---|---:|---:|---:|---:|
| `SAMPLE_INVALID` | 464 | 0 | 0 | 0 |
| `UNCLASSIFIED` | 150 | 150 | 116 | 34 |
| `INCOMPLETE_COMBUSTION` | 91 | 91 | 27 | 64 |
| `EXHAUST_AIR_LEAK` | 76 | 76 | 0 | 76 |
| `RICH_MISFIRE` | 76 | 76 | 0 | 76 |
| `RICH_MIXTURE` | 56 | 56 | 56 | 0 |
| `POA_SIGNATURE` | 49 | 49 | 49 | 0 |
| `INCOMPLETE_OXIDATION` | 41 | 41 | 41 | 0 |
| `CATALYST_NOT_LIGHTING_OFF` | 17 | 17 | 17 | 0 |
| `IGNITION_MISFIRE` | 12 | 12 | 0 | 12 |

On `BASE`, `fuel_trim=15.0` changes **0 of 1,032** points vs `fuel_trim=None` or `0.0`.

Simulated counts with the planned rule on the exact same 568 triangle-valid points:
- `fuel_trim in (None, 0.0, 9.9)`: **0 points change** vs `BASE` (identical table above).
- `fuel_trim in (10.0, 15.0)`: `EXHAUST_AIR_LEAK_UPSTREAM: 556`, `IGNITION_MISFIRE: 12` (masking Pri-85 preserved; all `464` triangle-`INVALID` points remain `SAMPLE_INVALID`).

### 3. Wiki discriminator vs `RICH_MISFIRE` & how `fuel_trim` reaches GASLab today

- **Wiki discriminator (`labs/gaslab/wiki/05_fault_atlas_part_a.md:71` §FAULT_EXHAUST_AIR_LEAK, `963-Q14`):** An upstream exhaust leak admits air ahead of the upstream O2 sensor; the sensor reads lean and the ECU enriches (`fuel trims +10 to +25 %`), producing simultaneous high CO (`0.9–5.5 %`) and elevated O2 (`0.6–3.1 %`). `RICH_MISFIRE` is an actual rich fuel dump with partial misfire and does not show lean-correcting positive fuel trim.
- **How `fuel_trim` reaches GASLab today:**
  `apps/wired/wired/composition.py:599` passes `fuel_trim=gas_inputs.get("fuel_trim")` -> `GasLabContext.fuel_trim: float | None = None` (`labs/gaslab/gaslab/process.py:37`) -> `rule_engine.classify(..., fuel_trim=context.fuel_trim)` (`rule_engine.py:593`) -> `_definitive_match(..., fuel_trim=fuel_trim)` (`rule_engine.py:349`), `_resolve_candidates(...)` -> `resolution.apply_differentiators(..., fuel_trim=fuel_trim)` (`resolution.py:335`), and `ranking.rank_candidates(..., fuel_trim=fuel_trim)` (`ranking.py:219`).
- **Reading relied on by this plan (T-AUD-993):** `resolution.py:357` and `GAS_VOCABULARY.md §10.8` describe `fuel_trim` as a 2500-RPM STFT input, whereas `rule_engine.py` already consumes the same parameter at `STABILIZED_IDLE` in three places (`§4.4` leak split `> 8.0` at `:370`, `T-AUD-979` `O2_SENSOR_BIASED_HIGH < -5.0` at `:538`, `T-AUD-975` `O2_SENSOR_BIASED_LOW > 5.0` at `:561`). This plan relies on the **idle closed-loop fuel trim reading at `STABILIZED_IDLE`** (signed %, `+10 to +25 %` per `GASWIKI-05 §FAULT_EXHAUST_AIR_LEAK` `963-Q14`).

---

## Plan

### Approach

#### 1. GASLab contract, family map, ontology, and rule (`commit 1` equivalent)
1. **`labs/gaslab/gaslab/contracts.py`**:
   - Add `EXHAUST_AIR_LEAK_UPSTREAM = "EXHAUST_AIR_LEAK_UPSTREAM"  # wiki: GASWIKI-05 §FAULT_EXHAUST_AIR_LEAK (leak upstream of O2 sensor); RULING_963 (963-Q14)` to `ChemicalSignature` (35 -> 36 members; update docstring count `35-value` -> `36-value`).
2. **`labs/gaslab/gaslab/family_map.py`**:
   - Add `ChemicalSignature.EXHAUST_AIR_LEAK_UPSTREAM: "exhaust_leak"  # wiki: GASWIKI-05 §FAULT_EXHAUST_AIR_LEAK; RULING_963 (963-Q14)` to `SIGNATURE_TO_FAMILY` (keeps `test_family_map.py` 1:1 invariant and enables `ranking.classify_top3()` to map the new state to `"exhaust_leak"`).
3. **`labs/gaslab/gaslab/data/gas_lab_ontology.yaml`**:
   - Add `EXHAUST_AIR_LEAK_UPSTREAM` under `faults:` right after `EXHAUST_AIR_LEAK` (34 -> 35 fault entries):
     ```yaml
     EXHAUST_AIR_LEAK_UPSTREAM:
       citation: "GAS_WIKI §7.7"
       operating_state: "STABILIZED_IDLE"
       fuel_trim_min: 10.0  # wiki: GASWIKI-05 §FAULT_EXHAUST_AIR_LEAK (leak upstream of O2 sensor); RULING_963 (963-Q14) — fuel trims +10 to +25 %
       signature:
         hc:     { min: 0,    max: 20000 }  # vocab: GAS_VOCABULARY §2 analyser envelope — wiki: GASWIKI-05 §FAULT_EXHAUST_AIR_LEAK (normal to high); RULING_963 (963-Q14)
         co:     { min: 0.9,  max: 5.5 }    # wiki: GASWIKI-05 §FAULT_EXHAUST_AIR_LEAK (leak upstream of O2 sensor); RULING_963 (963-Q14)
         co2:    { min: 9.9,  max: 14.2 }   # wiki: GASWIKI-05 §FAULT_EXHAUST_AIR_LEAK (leak upstream of O2 sensor); RULING_963 (963-Q14)
         o2:     { min: 0.6,  max: 3.1 }    # wiki: GASWIKI-05 §FAULT_EXHAUST_AIR_LEAK (leak upstream of O2 sensor); RULING_963 (963-Q14)
         nox:    { min: 0,    max: 5000 }   # vocab: GAS_VOCABULARY §2 analyser envelope — wiki: GASWIKI-05 §FAULT_EXHAUST_AIR_LEAK (not specified); RULING_963 (963-Q14)
         lambda: { min: 0.87, max: 1.12 }   # wiki: GASWIKI-05 §FAULT_EXHAUST_AIR_LEAK (leak upstream of O2 sensor); RULING_963 (963-Q14)
     ```
   - No other domain number is written; every domain bound matches R1 verbatim with wiki + `RULING_963` citation.
4. **`labs/gaslab/gaslab/rule_engine.py`**:
   - Add one pure helper (no new exceptions; returns `bool`):
     ```python
     def _is_upstream_exhaust_air_leak(
         reading: GasReading,
         engine_state: EngineStateBucket,
         ontology: dict,
         fuel_trim: float | None,
     ) -> bool
     ```
     Checks: `upstream = ontology.get("faults", {}).get(ChemicalSignature.EXHAUST_AIR_LEAK_UPSTREAM.value, {})`; `"signature" in upstream`, `upstream.get("operating_state") == engine_state.value`, `fuel_trim is not None`, `fuel_trim >= upstream.get("fuel_trim_min", 10.0)` (cited to `GASWIKI-05 §FAULT_EXHAUST_AIR_LEAK; RULING_963 (963-Q14)`), and `_signature_matches(upstream["signature"], _signature_values(reading))`.
   - Call `_is_upstream_exhaust_air_leak(reading, engine_state, ontology, fuel_trim)` in `_definitive_match(...)` immediately before the collision rule (Priority 80, after `INVALID`, coolant Pri-87, masking Pri-85, cam-timing Pri-82, and RPM routes), returning `(ChemicalSignature.EXHAUST_AIR_LEAK_UPSTREAM, validity)`. Because `ranking.rank_candidates()` calls `_definitive_match(..., fuel_trim=fuel_trim)` first, `rank_candidates()` and `classify_top3()` stay 100% consistent with `classify()` with no edit to `ranking.py` or `resolution.py`.
   - In `_matching_fault_candidates(...)`, skip `ChemicalSignature.EXHAUST_AIR_LEAK_UPSTREAM.value` alongside `("SAMPLE_INVALID", "COOLANT_LEAK_INTERNAL")`: it is trim-gated in `_definitive_match` (requires `fuel_trim >= 10.0`, external context absent from bound matching), so without positive trim it can never leak into Step 3–5 bound matching.

#### 2. COMLab enum mirrors, hint, and registry consumer (`commit 2` equivalent)
5. **`labs/comlab/comlab/schemas/vocabulary.py`**:
   - Add `EXHAUST_AIR_LEAK_UPSTREAM = "EXHAUST_AIR_LEAK_UPSTREAM"  # wiki: GASWIKI-05 §FAULT_EXHAUST_AIR_LEAK (963-Q14) — pre-O2-sensor exhaust leak with ECU enrichment; consumer: registry/rules/exhaust_leak.json EL-001` to `ChemicalSignature` (35 -> 36; required because `comlab/schemas/ingestion.py:210` rejects any `chemical_state` outside `ChemicalSignature`).
6. **`labs/comlab/registry/schema_v2.py`**:
   - Add `EXHAUST_AIR_LEAK_UPSTREAM = "EXHAUST_AIR_LEAK_UPSTREAM"` to `ChemistryState` (35 -> 36; required for Pydantic `RuleSet.model_validate` on `exhaust_leak.json`).
7. **`labs/comlab/registry/integration_shim.py`**:
   - Add `ChemistryState.EXHAUST_AIR_LEAK_UPSTREAM: frozenset({FaultFamily.EXHAUST_LEAK})` to `_CHEMISTRY_FAMILY_HINTS` (line 230, parity with `ChemistryState.EXHAUST_AIR_LEAK` for FT-1 corroboration tiebreaking).
8. **`labs/comlab/registry/rules/exhaust_leak.json`**:
   - In rule `EL-001` ("Pre-cat exhaust leak — false air enters before upstream O2 sensor..."), append a second `DEFINITIVE` `chemistry_evidence` row:
     ```json
     {
       "state": "EXHAUST_AIR_LEAK_UPSTREAM",
       "tier": "DEFINITIVE",
       "wiki_ref": "GASWIKI-05 §FAULT_EXHAUST_AIR_LEAK (963-Q14)"
     }
     ```
     and append `"GASWIKI-05 §FAULT_EXHAUST_AIR_LEAK (963-Q14)"` to `EL-001.source_wiki_refs`.
   - `EL-001` has no `GATING` chemistry row, so `test_t_aud_904_no_dead_chemistry_rows.py`, `test_exhaust_leak_rules.py` (`len(rs.rules) == 3`), and `test_integration_shim.py` (`len(router.rules) == 84`) all stay green, and existing `EXHAUST_AIR_LEAK` scores are unchanged (`0.851 + 0.10 = 0.951`).

#### 3. Boundary cases checked
- `fuel_trim`: `None` (absent -> fails closed, does not emit), `-15.0` (negative -> no), `0.0` (flat -> no), `9.99` (below floor -> no), `10.0` (exact floor -> emits), `15.0` (mid-band -> emits), `25.0` (band top -> emits), `30.0` (pegged enrichment -> emits).
- Gas boundaries: each R1 edge (`co` 0.9/5.5, `o2` 0.6/3.1, `co2` 9.9/14.2, `lambda` 0.87/1.12), both `O2 <= 2.0` and `O2 > 2.0`, both `HC <= 100` (collision leak arm on BASE) and `HC > 100` (collision `RICH_MISFIRE` arm on BASE), `HC > 1000` with `O2 > 3.0` and `NOx < 50` and `CO <= 2.6` (Pri-85 `IGNITION_MISFIRE` still wins).
- Triangle validity: `CO + CO2 + O2 < 14.0` or `> 18.0` -> `SAMPLE_INVALID` (halted before Pri-80); `(17.5, 18.0]` -> preserves `SampleValidity.EXTERNAL_O2_SUSPECT` on the returned tuple.
- Engine state: `REGULATORY_HIGH_IDLE`, `STRESS_IDLE`, `COLD_OPEN_LOOP_INVALID`, `CRANKING` -> does not emit `EXHAUST_AIR_LEAK_UPSTREAM`.
- Downstream leak (`CO 0.2, O2 4.5, CO2 11.5, HC 30` and `CO 0.4, O2 2.8, CO2 12.0, HC 40`) -> still `EXHAUST_AIR_LEAK` regardless of `fuel_trim` (`None`, `0.0`, `+15.0`).
- Ranking & ingestion parity: `rank_candidates()` returns `EXHAUST_AIR_LEAK_UPSTREAM` at `[0]`, `classify_top3()` maps it to `"exhaust_leak"`, and `comlab.schemas.ingestion.GasLabPayload` accepts `chemical_state="EXHAUST_AIR_LEAK_UPSTREAM"`.

#### 4. Tests — NEW and existing tests updated (plan-listed per R5)
- **NEW `labs/gaslab/tests/unit/test_t_aud_973_upstream_exhaust_leak.py`** (written first for the red gate):
  - `(a)` Readings across the R1 box (both `O2 > 2.0` high-HC / low-HC and `O2 <= 2.0` high-HC / low-HC) with `fuel_trim=15.0` (and boundary `10.0`) -> `EXHAUST_AIR_LEAK_UPSTREAM` (and `rank_candidates()[0].signature == EXHAUST_AIR_LEAK_UPSTREAM`, `classify_top3()[0][0] == "exhaust_leak"`).
  - `(b)` Same R1-box readings with `fuel_trim=None`, `0.0`, `-15.0`, `9.9` -> NOT `EXHAUST_AIR_LEAK_UPSTREAM` (e.g. `RICH_MISFIRE` for high-HC `O2 > 2.0`, `EXHAUST_AIR_LEAK` for low-HC `O2 > 2.0`, `UNCLASSIFIED`/`INCOMPLETE_OXIDATION` for `O2 <= 2.0`).
  - `(c)` Downstream air-leak readings (`CO 0.2, O2 4.5, CO2 11.5, HC 30` and `CO 0.4, O2 2.8, CO2 12.0, HC 40`) with `fuel_trim=None`, `0.0`, `15.0` -> `EXHAUST_AIR_LEAK`.
  - Edge/guard tests: `INVALID` triangle -> `SAMPLE_INVALID`; Pri-85 `IGNITION_MISFIRE` masking preserved (`hc=1200, o2=3.1, nox=30, co=1.5, co2=11.7, fuel_trim=15.0`); `REGULATORY_HIGH_IDLE` does not emit; ontology R1 bound check.
  - **R4 Mutant check** (run during implementation, then restored): temporarily drop the `fuel_trim` condition in `_is_upstream_exhaust_air_leak` -> run `pytest -p no:cacheprovider -q tests/unit/test_t_aud_973_upstream_exhaust_leak.py` -> confirm `(b)` fails.
- **NEW `labs/comlab/registry/tests/test_t_aud_973_upstream_leak_routes.py`** (written first for the red gate):
  - `RegistryV2Router().route_case(...)` with `chemical_state="EXHAUST_AIR_LEAK_UPSTREAM"` (solo gas and with `longft1=15.0` + `P0171`) returns `diagnostic_verdict.fault_family == "exhaust_leak"` and `fault_code == "EL-001"`.
  - `comlab.schemas.ingestion.GasLabPayload` validates `chemical_state="EXHAUST_AIR_LEAK_UPSTREAM"`.
  - Downstream `EXHAUST_AIR_LEAK` still routes to `EL-001` (`exhaust_leak`, `confidence_score == 0.951`).
- **Existing tests updated (every one audited on BASE and required by the 35->36 enum / 34->35 ontology count change):**
  1. `labs/gaslab/tests/unit/test_contracts.py`: `35 -> 36` and assert `"EXHAUST_AIR_LEAK_UPSTREAM" in vals`.
  2. `labs/gaslab/tests/unit/test_ontology.py`: `34 -> 35` in `test_34_fault_entries` (lines 50) and `test_loader_default_path_works` (line 193).
  3. `labs/gaslab/tests/unit/test_resolution.py`: `34 -> 35` in `test_no_orphan_after_resolution` (line 176).
  4. `labs/gaslab/tests/unit/test_rule_engine_reachability.py`: add one trim-gated probe for `EXHAUST_AIR_LEAK_UPSTREAM` (`fuel_trim=15.0`) in `_collect_reachable` (same pattern as T-AUD-975 `O2_SENSOR_BIASED_LOW` at line 222).
  5. `labs/gaslab/tests/unit/test_validators.py`:
     - Add the 2 `ratio >= 0.95` overlap pairs to `REASONING_RESOLVED` (verified in our overlap audit): `("CATALYST_OVERWHELMED", "EXHAUST_AIR_LEAK_UPSTREAM")` (ratio `0.9735`) and `("EXHAUST_AIR_LEAK_UPSTREAM", "GDI_INTAKE_VALVE_CARBON")` (ratio `0.9960`), both resolved because `_definitive_match` Pri-80 fires on `fuel_trim >= 10.0` and `_matching_fault_candidates` skips `EXHAUST_AIR_LEAK_UPSTREAM` otherwise (exact same mechanism as `COOLANT_LEAK_INTERNAL`).
     - Add one trim-gated probe (`fuel_trim=15.0`) in `test_chemical_signature_30_values_emit` (step 10, right after step 9 `GDI_INTAKE_VALVE_CARBON`).
  6. `labs/comlab/tests/e2e/test_chemical_signature_surface.py`: `35 -> 36` and assert `"EXHAUST_AIR_LEAK_UPSTREAM" in values`.
  7. `labs/comlab/tests/unit/test_vocabulary.py`: `(V.ChemicalSignature, OBD, 36)` and add `"EXHAUST_AIR_LEAK_UPSTREAM"` to `_WIKI_PENDING` (comment citing T-AUD-973 / `GASWIKI-05` `963-Q14`, wiki unchanged out of scope).
  8. `labs/comlab/registry/tests/test_schema_v2.py`: `len(ChemistryState) == 36`.
  9. `labs/gaslab/tests/generative/test_noise.py` and `labs/gaslab/tests/generative/test_overlap.py` (`@pytest.mark.slow`, deselected by default): update `34 -> 35` and `561 -> 595` (`35*34/2`) so slow generative tests do not rot.

### Choices the task leaves open

| Choice | Option taken | Option rejected | Why |
|---|---|---|---|
| Enum value name | `EXHAUST_AIR_LEAK_UPSTREAM` | `UPSTREAM_EXHAUST_LEAK` | Every paired `ChemicalSignature` uses `<BASE>_<QUALIFIER>` (`COOLANT_LEAK_INTERNAL`, `O2_SENSOR_BIASED_LOW/HIGH`, `CAM_TIMING_RETARDED_MAP/MAF`, `EGR_STUCK_OPEN/CLOSED`). Pairs directly with `EXHAUST_AIR_LEAK` under `GAS_WIKI §7.7`. |
| Rule placement | `_definitive_match` at Pri-80 (right before collision rule) via `_is_upstream_exhaust_air_leak` + skip in `_matching_fault_candidates` | (a) `resolution.py` differentiator only; (b) collision-rule arm (`O2 > 2.0`) only | Half of the R1 box has `O2 > 2.0` (intercepted by collision rule before `resolution.py` runs: 152 pts); the other half has `0.6 <= O2 <= 2.0` (never enters collision rule: 306 pts, and would lose Step-5 specificity rank to narrower boxes). Placing the check right before collision handles both halves uniformly, preserves Pri-87 coolant / Pri-85 masking / Pri-82 cam-timing, gives `rank_candidates()` parity automatically, and leaves `fuel_trim is None` / `< 10.0` byte-identical to `BASE`. |
| Fuel-trim threshold | One-sided floor `fuel_trim >= 10.0` (`fuel_trim_min: 10.0` in YAML) | Closed range `10.0 <= fuel_trim <= 25.0` | Matches R1 lower bound (`+10 to +25 %`), `EL-001` (`longft1 >= 10.0`), and T-AUD-975/979 one-sided floors (`> 5.0`, `< -5.0`); a severe leak pegging trim at `+28 %` should not stop matching. |
| Unspecified `hc` / `nox` bounds in YAML | Analyser envelope (`hc: 0..20000`, `nox: 0..5000`, `GAS_VOCABULARY §2`) | `nox: 0..100` (`normal_idle`) or `hc: 0..500` | R1 forbids writing any invented domain number ("HC normal to high", NOx unspecified). Analyser envelope matches `EVAP_CANISTER_SATURATED` / `CATALYST_OVERWHELMED`, avoids rejecting high-HC or elevated-NOx upstream leaks, and produces fewer `ratio >= 0.95` overlap pairs (2 vs 3). |
| COMLab consumer in `exhaust_leak.json` | Add second `DEFINITIVE` `chemistry_evidence` row to existing pre-cat rule `EL-001` | Add a new 4th rule `EL-004` | `EL-001` is already explicitly defined as "Pre-cat exhaust leak — false air enters before upstream O2 sensor... positive LTFT". Multi-row `DEFINITIVE` `chemistry_evidence` is established (`CT-007`), keeps `len(rs.rules) == 3` (`test_exhaust_leak_rules.py`) and `len(router.rules) == 84` (`test_integration_shim.py`), and leaves `EXHAUST_AIR_LEAK` scoring identical (`0.951`). |
| `_CHEMISTRY_FAMILY_HINTS` in `integration_shim.py` | Add `ChemistryState.EXHAUST_AIR_LEAK_UPSTREAM: frozenset({FaultFamily.EXHAUST_LEAK})` | Omit | Ensures FT-1 evidence-corroboration tiebreaking treats `EXHAUST_AIR_LEAK_UPSTREAM` identically to `EXHAUST_AIR_LEAK`. |
| Deselected slow generative tests (`test_noise.py`, `test_overlap.py`) | Update box count `34 -> 35` and pair count `561 -> 595` | Leave untouched | Prevents slow-suite rot from the new ontology entry; Cowork may drop these two files from scope if preferred. |

### Rules and gates added — populations, false pass / false fail, and interaction order

| Rule / gate added | Population checked on (plan) | Population it will run over (impl + command) | False pass (FP) | False fail (FN) | Effect on later steps |
|---|---|---|---|---|---|
| 1. GASLab `_is_upstream_exhaust_air_leak` in `rule_engine._definitive_match` (Pri-80, before collision rule) | 1,032-point R1-box grid (568 triangle-valid) at `trim in {None, 0.0, 9.9, 10.0, 15.0}` + 6 representative upstream/downstream readings + overlap audit against all 34 existing faults | Full `labs/gaslab` suite (`611 + NEW` tests), `apps/wired` suite (`337` tests), `v7/run_suite.py` (`274` cases), and R2 grid re-run (`$PY -m pytest -p no:cacheprovider -q` in `labs/gaslab` & `apps/wired`; `$PY v7/run_suite.py`) | A non-leak fault (e.g. a genuine misfire or lean-biased O2 sensor) whose gases fall inside the R1 box (`CO 0.9–5.5`, `O2 0.6–3.1`, `CO2 9.9–14.2`, `λ 0.87–1.12`) **and** whose caller passes `fuel_trim >= 10.0` at `STABILIZED_IDLE` without tripping Pri-85 masking (`hc > 1000, o2 > 3.0, nox < 50, co <= 2.6`) | (a) Upstream leak when caller omits `fuel_trim` (`None`) or passes `< +10 %` (fails closed by design per R4); (b) Extreme upstream leak outside the R1 box (e.g. published case `CO 5.6 % > 5.5 %`, or triangle `< 14.0 %` / `> 18.0 %` halted by `SAMPLE_INVALID`); (c) Upstream leak with `hc > 1000, o2 > 3.0, nox < 50, co <= 2.6` caught by Pri-85 `IGNITION_MISFIRE` | Short-circuits collision rule (Pri-80) and Step 3–5 bound matching whenever `fuel_trim >= 10.0` and reading is in the R1 box; also feeds `ranking.rank_candidates()` directly (no Step 3–5 candidates evaluated for those readings). When `fuel_trim is None` or `< 10.0`, zero effect on later steps. |
| 2. `_matching_fault_candidates` skip for `EXHAUST_AIR_LEAK_UPSTREAM` | Same 1,032-point R1 grid + `test_validators.py` overlap audit | Same `labs/gaslab` suite + `test_validators.py` | None (skipping never emits a state) | If a future caller called `_matching_fault_candidates()` directly expecting trim-gated states, it would not see `EXHAUST_AIR_LEAK_UPSTREAM` (same contract as `COOLANT_LEAK_INTERNAL`) | Guarantees `EXHAUST_AIR_LEAK_UPSTREAM` never leaks into Step 3–5 when `fuel_trim` is absent or `< 10.0`, keeping `classify()` and `rank_candidates()` identical to `BASE` whenever trim is not `>= 10.0`. |
| 3. COMLab `EL-001` second `DEFINITIVE` `chemistry_evidence` row (`EXHAUST_AIR_LEAK_UPSTREAM`) + `_CHEMISTRY_FAMILY_HINTS` entry | `RegistryV2Router().route_case()` on `EXHAUST_AIR_LEAK` and `EXHAUST_AIR_LEAK_UPSTREAM` payloads | Full `labs/comlab` suite (`1352 + NEW` tests), `apps/wired` suite (`337` tests), `v7/run_suite.py` (`274` cases) | Only if GASLab falsely emitted `EXHAUST_AIR_LEAK_UPSTREAM` (see gate 1 FP); `EL-001` then scores `0.951` (`exhaust_leak`) | If a payload has `will_not_start=True` (`non_starter` family gate) or `sample_validity=INVALID` (`_withhold_invalid_gas` strips chemistry), `EL-001` will not fire on chemistry (intended fail-closed behavior) | Promotes `EL-001` to score `0.951` (up to `1.0` with `longft1 >= 10.0` / `P0171`/`P0174`) and marks `exhaust_leak` as chemistry-corroborated in FT-1 tiebreaking; zero effect on any payload whose `chemical_state != EXHAUST_AIR_LEAK_UPSTREAM`. |

### Complete write scope (plan-listed files)

**Production / schema / registry files (8):**
1. `labs/gaslab/gaslab/contracts.py` (MODIFY — new `ChemicalSignature.EXHAUST_AIR_LEAK_UPSTREAM`)
2. `labs/gaslab/gaslab/family_map.py` (MODIFY — map `EXHAUST_AIR_LEAK_UPSTREAM -> "exhaust_leak"`)
3. `labs/gaslab/gaslab/data/gas_lab_ontology.yaml` (MODIFY — new `EXHAUST_AIR_LEAK_UPSTREAM` entry with R1 bounds)
4. `labs/gaslab/gaslab/rule_engine.py` (MODIFY — `_is_upstream_exhaust_air_leak`, `_definitive_match` Pri-80 branch, `_matching_fault_candidates` skip)
5. `labs/comlab/comlab/schemas/vocabulary.py` (MODIFY — mirror `EXHAUST_AIR_LEAK_UPSTREAM` in `ChemicalSignature`)
6. `labs/comlab/registry/schema_v2.py` (MODIFY — mirror `EXHAUST_AIR_LEAK_UPSTREAM` in `ChemistryState`)
7. `labs/comlab/registry/integration_shim.py` (MODIFY — `_CHEMISTRY_FAMILY_HINTS` entry for `EXHAUST_AIR_LEAK_UPSTREAM`)
8. `labs/comlab/registry/rules/exhaust_leak.json` (MODIFY — add `EXHAUST_AIR_LEAK_UPSTREAM` `DEFINITIVE` chemistry row to `EL-001`)

**NEW test files (2):**
9. `labs/gaslab/tests/unit/test_t_aud_973_upstream_exhaust_leak.py` (CREATE)
10. `labs/comlab/registry/tests/test_t_aud_973_upstream_leak_routes.py` (CREATE)

**Existing test files updated for 35->36 enum / 34->35 ontology counts, reachability, and overlap audit (10):**
11. `labs/gaslab/tests/unit/test_contracts.py` (MODIFY — `35 -> 36`)
12. `labs/gaslab/tests/unit/test_ontology.py` (MODIFY — `34 -> 35`)
13. `labs/gaslab/tests/unit/test_resolution.py` (MODIFY — `34 -> 35`)
14. `labs/gaslab/tests/unit/test_rule_engine_reachability.py` (MODIFY — add trim-gated probe)
15. `labs/gaslab/tests/unit/test_validators.py` (MODIFY — add 2 `REASONING_RESOLVED` pairs + trim-gated reachability probe)
16. `labs/gaslab/tests/generative/test_noise.py` (MODIFY — `34 -> 35`, slow/deselected)
17. `labs/gaslab/tests/generative/test_overlap.py` (MODIFY — `34 -> 35`, `561 -> 595`, slow/deselected)
18. `labs/comlab/tests/e2e/test_chemical_signature_surface.py` (MODIFY — `35 -> 36`)
19. `labs/comlab/tests/unit/test_vocabulary.py` (MODIFY — `35 -> 36` + `_WIKI_PENDING`)
20. `labs/comlab/registry/tests/test_schema_v2.py` (MODIFY — `35 -> 36`)

**Task artefacts (2):**
21. `apps/wired/audit_tasks/progress_notes/T-AUD-973.md` (CREATE/MODIFY)
22. `apps/wired/audit_tasks/results/RESULT_T-AUD-973.md` (CREATE — implementation phase only)

### Commands to run in the implementation phase (and paths written)

All commands run from `C:\4DApp\.agy\T-AUD-973` with `PY=C:/4DApp/.venv/Scripts/python.exe`, `PYTHONDONTWRITEBYTECODE=1`, and `PYTHONPATH="$PWD\labs\gaslab;$PWD\labs\comlab;$PWD\apps\wired"`:
1. **Red gate:** create `test_t_aud_973_upstream_exhaust_leak.py` and `test_t_aud_973_upstream_leak_routes.py`; run pytest on each before production edits and confirm intended failures. (Writes: the 2 new test files.)
2. **Apply GASLab + COMLab edits** listed in items 1–8 and 11–20 above. (Writes: those 18 files.)
3. **Inner loop:** `$PY -m py_compile <edited .py files>`, `py -m ruff check <edited .py files>`, `py -m ruff check --select S <edited .py files>`, `PYRIGHT_PYTHON_FORCE_VERSION=1.1.410 py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe <edited .py files>`. (Writes: none.)
4. **R4 Mutant check:** temporarily remove the `fuel_trim` condition in `_is_upstream_exhaust_air_leak`, run `$PY -m pytest -p no:cacheprovider -q tests/unit/test_t_aud_973_upstream_exhaust_leak.py` from `labs/gaslab`, confirm test `(b)` fails, then restore the condition. (Writes: temporary in-place mutation of `rule_engine.py`, restored immediately.)
5. **R2 after-grid measurement:** re-run the R1-box 1,032-point grid script and record after counts in the progress note and RESULT. (Writes: none.)
6. **Anti-orphan check:** grep `EXHAUST_AIR_LEAK_UPSTREAM` across `labs/` and `apps/` confirming live readers in `rule_engine.py`, `family_map.py`, `exhaust_leak.json`, `integration_shim.py`. (Writes: none.)
7. **Verification steps 1–5:**
   - Step 1: `(cd labs/gaslab && $PY -m pytest -p no:cacheprovider -q)` (writes: none)
   - Step 2: `(cd labs/comlab && $PY -m pytest -p no:cacheprovider -q)` followed by `git restore labs/comlab/registry/docs/case_library.html` (writes: `case_library.html`, restored)
   - Step 3: `(cd apps/wired && $PY -m pytest -p no:cacheprovider -q)` (writes: none)
   - Step 4: `(cd apps/wired && $PY v7/run_suite.py)` grep `"Accuracy Cases"` (writes: gitignored `apps/wired/v7/runs/<ts>/`)
   - Step 5: `git status --porcelain` (writes: none; confirms only write-scope files modified/untracked, no commits per worktree lane rules)
8. **Finish artefacts:** complete `VERIFICATION GATE`, `CODE REVIEW`, and `## Time` in `apps/wired/audit_tasks/progress_notes/T-AUD-973.md`, and write `apps/wired/audit_tasks/results/RESULT_T-AUD-973.md`.

---

## Implementation (Cowork Plan: APPROVED with C1, C2, C3)

Applied approved plan with Cowork plan correction 1:
- **C1 (chased misfire):** `_is_upstream_exhaust_air_leak` requires `reading.hc <= collision.get("rich_ndir_hc_min", 1000)` (`gas_lab_ontology.yaml` key `rich_ndir_hc_min: 1000`, cited `GAS_WIKI §7.6` / `GASWIKI-05 §FAULT_IGNITION_MISFIRE`; no new number). Added NEW gaslab test `(d)` (`hc=1500, co=3.0, o2=2.5, co2=11.5, nox=30, fuel_trim=15.0` keeps `RICH_MISFIRE`) and exact-boundary check (`hc=1000` emits `EXHAUST_AIR_LEAK_UPSTREAM`).
- **C2 (slow generative tests):** Dropped plan items 16–17 (`tests/generative/test_noise.py`, `test_overlap.py`, `test_combinatorial.py`, and `tests/fixtures/descriptor.py` left untouched).
- **C3 (`schema_v2.py` docstring):** Updated `ChemistryState` docstring count `35 values` -> `36 values` alongside the new enum member.

### R2 After-Grid Counts (1,032 R1-box points; 568 triangle-valid; identical grid to BASE)

| State after implementation | `trim in (None, 0.0, 9.9)` all / valid | `trim in (10.0, 15.0)` all 1,032 | `trim in (10.0, 15.0)` valid 568 | `O2 <= 2.0` (306 valid) | `O2 > 2.0` (262 valid) |
|---|---:|---:|---:|---:|---:|
| `SAMPLE_INVALID` | 464 / 0 | 464 | 0 | 0 | 0 |
| `EXHAUST_AIR_LEAK_UPSTREAM` | 0 / 0 | 459 | 459 | 252 | 207 |
| `POA_SIGNATURE` (`hc=1200`) | 49 / 49 | 49 | 49 | 49 | 0 |
| `RICH_MISFIRE` (`hc=1200`) | 76 / 76 | 43 | 43 | 0 | 43 |
| `IGNITION_MISFIRE` (Pri-85, `hc=1200`) | 12 / 12 | 12 | 12 | 0 | 12 |
| `INCOMPLETE_COMBUSTION` (`hc=1200`) | 91 / 91 | 5 | 5 | 5 | 0 |
| `UNCLASSIFIED` | 150 / 150 | 0 | 0 | 0 | 0 |
| `EXHAUST_AIR_LEAK` | 76 / 76 | 0 | 0 | 0 | 0 |
| `RICH_MIXTURE` | 56 / 56 | 0 | 0 | 0 | 0 |
| `INCOMPLETE_OXIDATION` | 41 / 41 | 0 | 0 | 0 | 0 |
| `CATALYST_NOT_LIGHTING_OFF` | 17 / 17 | 0 | 0 | 0 | 0 |

- With `fuel_trim in (None, 0.0, 9.9)`: **0/1,032 points changed** vs `BASE`.
- With `fuel_trim in (10.0, 15.0)`: **459/459** triangle-valid R1-box points with `hc <= 1000` emit `EXHAUST_AIR_LEAK_UPSTREAM`; all **109** `hc=1200 > rich_ndir_hc_min` points stay excluded by C1 (`49 POA_SIGNATURE`, `43 RICH_MISFIRE`, `12 IGNITION_MISFIRE`, `5 INCOMPLETE_COMBUSTION`); all **464** triangle-`INVALID` points remain `SAMPLE_INVALID`.

---

## VERIFICATION GATE

Verdict: **CLEAN-WITH-FINDINGS** (all in-scope gates pass; one pre-existing untouched pyright error in `integration_shim.py:1147` and one pre-existing `isolation.py` test-only violation `test_t_aud_775_d8.py:5` cited below).

| Gate | Command / Scope | Result |
|---|---|---|
| Red gate (before prod edits) | `pytest -p no:cacheprovider -q` on both NEW test files | `14 failed, 7 passed` (gaslab); `3 failed, 1 passed` (comlab) — failed for intended reason (`EXHAUST_AIR_LEAK_UPSTREAM` absent / unrouted) |
| `py_compile` | All 16 touched/created `.py` files | Exit 0 (PASS) |
| `ruff check` | All 16 touched/created `.py` files | `All checks passed!` (exit 0) |
| `ruff check --select S` | All 6 touched production `.py` files | `All checks passed!` (exit 0) |
| `pyright` | 6 touched prod `.py` + 2 NEW test `.py` files (`--pythonpath C:/4DApp/.venv/Scripts/python.exe`) | 0 errors on all touched/created lines (`contracts.py`, `family_map.py`, `rule_engine.py`, `vocabulary.py`, `schema_v2.py`, both NEW test files = 0 errors); 1 pre-existing error on untouched `integration_shim.py:1147` (`reportOperatorIssue`) |
| R4 Mutant check | Temporarily drop `fuel_trim` condition in `_is_upstream_exhaust_air_leak`, run `pytest -p no:cacheprovider -q tests/unit/test_t_aud_973_upstream_exhaust_leak.py`, restore | `4 failed, 17 passed` — all 4 `(b)` cases (`None`, `0.0`, `-15.0`, `9.9`) failed as required; restored immediately |
| Anti-orphan check | `Select-String "EXHAUST_AIR_LEAK_UPSTREAM"` across `labs/`, `apps/` | Live readers confirmed in `rule_engine.py`, `family_map.py`, `exhaust_leak.json` (`EL-001`), `integration_shim.py` (`_CHEMISTRY_FAMILY_HINTS`), `vocabulary.py`, `schema_v2.py` |
| Lab isolation | `$PY audit/tools/isolation.py` | `violations: 1` (pre-existing `labs/comlab/registry/tests/test_t_aud_775_d8.py:5`, <= 4) |
| Verification 1 (`labs/gaslab`) | `$PY -m pytest -p no:cacheprovider -q` | `632 passed, 1 skipped, 4 deselected in 31.83s` (exit 0; BASE `611` + `21` NEW) |
| Verification 2 (`labs/comlab`) | `$PY -m pytest -p no:cacheprovider -q` + `git restore labs/comlab/registry/docs/case_library.html` | `1357 passed, 5 skipped in 13.40s` (exit 0; BASE `1352` + `4` NEW + `1` parametrized `test_t_aud_904` row for `EL-001`) |
| Verification 3 (`apps/wired`) | `$PY -m pytest -p no:cacheprovider -q` | `337 passed in 85.12s (0:01:25)` (exit 0; BASE `337`) |
| Verification 4 (`v7/run_suite.py`) | `$PY v7/run_suite.py` grep `"Accuracy Cases"` | `Accuracy Cases: 120/274 passed (43.80%)` (exit 0; BASE `120/274 passed (43.80%)`) |
| Verification 5 (`git status`) | `git status --porcelain` | Only write-scope files + Cowork's pre-existing `M` on the task file; `case_library.html` clean |

---

## CODE REVIEW

- **1. Scope (PASS):** Every modified/created file is in `### Files to touch ###` and the Cowork-approved plan (with C2 dropping `test_noise.py`/`test_overlap.py`/`test_combinatorial.py`/`descriptor.py`, all left untouched). Out-of-scope items (probe occlusion, T-AUD-993 idle vs 2500 RPM trim meaning, wiki files) untouched.
- **2. Contracts (PASS):** `ChemicalSignature.EXHAUST_AIR_LEAK_UPSTREAM` mirrored cleanly across `gaslab/contracts.py`, `gaslab/family_map.py`, `comlab/schemas/vocabulary.py` (with `# consumer: registry/rules/exhaust_leak.json EL-001`), `registry/schema_v2.py` (docstring 35 -> 36 per C3), `registry/integration_shim.py` (`_CHEMISTRY_FAMILY_HINTS`), and consumed live by `EL-001` (`DEFINITIVE`) in `registry/rules/exhaust_leak.json`. `EL-002` and `EL-003` untouched.
- **3. Provenance (PASS):** Every numeric bound in `gas_lab_ontology.yaml` and `rule_engine.py` cites `GASWIKI-05 §FAULT_EXHAUST_AIR_LEAK` + `RULING_963 (963-Q14)` (`co 0.9–5.5`, `o2 0.6–3.1`, `co2 9.9–14.2`, `lambda 0.87–1.12`, `fuel_trim_min 10.0`), analyser envelope `GAS_VOCABULARY §2`, or existing `rich_ndir_hc_min: 1000` (`GAS_WIKI §7.6` / `GASWIKI-05 §FAULT_IGNITION_MISFIRE`, C1). Zero invented domain numbers.
- **4. Boundaries (PASS):** Zero cross-lab Python imports added; `audit/tools/isolation.py` reports 1 pre-existing violation (`test_t_aud_775_d8.py:5`). Pydantic v2 validation enforced at `GasLabPayload` and `RuleSet`.
- **5. Tests (PASS):** Pure offline unit/registry tests; red gate verified before prod edits; R4 mutant check killed all 4 `(b)` cases; C1 chased-misfire `(d)` verified.
- **6. Structural craft (PASS):** `_is_upstream_exhaust_air_leak` is a clean, pure 15-line helper placed immediately before the Pri-80 collision rule in `_definitive_match`, automatically keeping `classify()`, `rank_candidates()`, and `classify_top3()` consistent without duplicating logic.

---

## Time

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| plan | 2026-12-19T07:39:06Z | 2026-12-19T07:46:33Z | 7.5 | ABSENT |
| implement | 2026-12-19T07:55:50Z | 2026-12-19T08:04:52Z | 9.0 | ABSENT |
