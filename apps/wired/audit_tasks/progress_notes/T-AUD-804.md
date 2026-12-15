# Progress Note — T-AUD-804 (Logic Fix: Collision Rich Gate)

- **Task file:** `apps/wired/audit_tasks/T-AUD-804_logic_fix_collision_rich_gate_804(3).md`
- **Defect:** `T-AUD-673 D2` (`audit/logic_20261213/triage/S1.md`)
- **Worktree branch:** `agy/T-AUD-804` (expected per lane rules; Cowork promotes into `audit-T-AUD-fixes-20261211`)
- **BASE:** `265c4033`
- **Phase:** `implement` (Plan: APPROVED with corrections C1–C4 — implementation complete; awaiting Cowork review & promote)

---

## Baseline (read-only on `BASE = 265c4033`)

### First action
```powershell
git status --porcelain
# (empty — clean working tree)
git branch --show-current
# agy/T-AUD-804
git rev-parse --short HEAD
# 265c4033
```

### Preconditions
All 12 declared files checked present (`Test-Path -PathType Leaf`): `checked` (0 `MISSING` lines).

### Verification steps 1–5 on base
`PY=C:/4DApp/.venv/Scripts/python.exe`, `PYTHONDONTWRITEBYTECODE=1`,
`PYTHONPATH=C:\4DApp\.agy\T-AUD-804\labs\gaslab;C:\4DApp\.agy\T-AUD-804\apps\ui;C:\4DApp\.agy\T-AUD-804\apps\wired` (exported before steps 2–5):

| Step | Command (worktree) | Exit | Output | Matches pinned |
|---|---|---|---|---|
| 1 | `$PY -I -B audit/logic_20261213/probes/T-AUD-673/D2.py` | 0 | `REPRO D2 era1_002(lam=1.112)=RICH_MISFIRE air_leak(lam=1.259,co+co2=11.4)=RICH_MISFIRE diagnose=MF-001/misfire vs not RICH_MISFIRE / EXHAUST_AIR_LEAK (EL-001)` | P1 exact match |
| 2 | `(cd labs/gaslab) $PY -m pytest -p no:cacheprovider -q tests/unit/test_t_aud_673_d2_collision_rich_gate.py` | 4 | `no tests ran in 0.29s` (file does not exist yet) | Expected base |
| 3 | `(cd labs/gaslab) $PY -m pytest -p no:cacheprovider -q` | 0 | `338 passed, 1 skipped, 4 deselected in 16.22s` | P3 gaslab exact match |
| 4 | `(cd apps/wired) $PY -m pytest -p no:cacheprovider -q` | 0 | `282 passed in 39.35s` | P3 wired exact match |
| 5 | `(cd apps/ui) $PY -m pytest -p no:cacheprovider -q` | 0 | `144 passed in 14.71s` | P3 ui exact match |

---

## Readiness challenge

- **(a) Starting state matches task:** Clean `git status --porcelain`, branch `agy/T-AUD-804` (expected per lane rules), `BASE = 265c4033`, all 12 precondition files present (`checked`), and baseline Verification steps 1–5 match P1 and P3 identically.
- **(b) Test fails for intended reason:** Probe `D2.py` exits 0 printing `REPRO D2` because `_definitive_match` in `labs/gaslab/gaslab/rule_engine.py` splits the collision rule on `volumetric_sum <= 16.0` instead of R2's ordered air-leak (`co + co2 < 15.0` and `hc <= 100`) then rich-misfire (`lambda_chem < 1.0` and `co > 1.0`) gate, misclassifying both `era1_002` (λ 1.112, CO 0.7 %) and `air_leak` (λ 1.259, CO + CO₂ 11.4 %, HC 50) as `RICH_MISFIRE`; Step 2 fails with exit 4 (`no tests ran`) because `test_t_aud_673_d2_collision_rich_gate.py` does not exist yet.
- **(c) Independently derived decisive expected value compared with test:** Computing via `gaslab.brettschneider.lambda_chem` on the four R4/probe vectors:
  - `era1_002` `(hc=950, co=0.7, co2=11.0, o2=3.2, nox=35)`: `co + co2 = 11.70`, `sum = 14.90`, `λ = 1.1118` (≥ 1.0) and `hc = 950 > 100` → bypasses R2(a) and R2(b), falls through to `(INCOMPLETE_COMBUSTION, VALID)` (not `RICH_MISFIRE`).
  - `air_leak` `(hc=50, co=0.4, co2=11.0, o2=4.5, nox=40)`: `co + co2 = 11.40 < 15.0`, `hc = 50 <= 100`, `sum = 15.90`, `λ = 1.2588` → R2(a) returns `(EXHAUST_AIR_LEAK, VALID)`, matching R4(b) and `D2.py` (`EL-001/exhaust_leak`).
  - R4(c) `(hc=1500, co=3.0, co2=11.0, o2=2.2, nox=30)`: `co + co2 = 14.00`, `hc = 1500 > 100` (skips R2(a)), `λ = 0.9521 < 1.0`, `co = 3.0 > 1.0`, `sum = 16.20` → R2(b) returns `(RICH_MISFIRE, VALID)`.
  - R4(d) `(hc=300, co=2.0, co2=10.0, o2=4.0, nox=80)`: `co + co2 = 12.00`, `hc = 300 > 100` (skips R2(a)), `λ = 1.1424 ≥ 1.0` (skips R2(b)) → falls through to `(INCOMPLETE_COMBUSTION, VALID)` (neither `RICH_MISFIRE` nor `EXHAUST_AIR_LEAK`).
- **(d) No contradiction or missing decision prevents implementation:** Rulings R1–R5, `### Files to touch ###`, and Verification steps 1–6 are mutually consistent; a workspace search confirms no other file in `labs/` or `apps/` reads `triangle_sum_threshold`, and `test_ontology.py::test_collision_rule_present` asserts only `citation`, `co_tier_max`, and `o2_threshold`.
- **(e) Teach-back:** Replace the `volumetric_sum <= 16.0` collision split in `labs/gaslab/gaslab/rule_engine.py`, `labs/gaslab/gaslab/data/gas_lab_ontology.yaml`, and `labs/gaslab/docs/DLD_GASLab.md` with R2's ordered air-leak (`co + co2 < 15.0` and `hc <= 100`) and rich-misfire (`lambda_chem < 1.0` and `co > 1.0`) checks with fall-through, update the 13 P2 PIN tests per R3, and add the 4 R4 unit tests. The decisive checks are `D2.py` printing `NOREPRO D2`, the new test file passing `4 passed`, and the gaslab/wired/ui suites passing `342 passed, 1 skipped, 4 deselected`, `282 passed`, and `144 passed`.

### Assumptions worked past
1. `BASE` is `265c4033` on `agy/T-AUD-804` (rather than `fc83d91c` on `audit-T-AUD-fixes-20261211`), as specified by the worktree lane rules; baseline P1 and P3 outputs are identical.
2. `labs/gaslab/docs/DLD_GASLab.md` is edited on line 272 (`collision_rule:    { ... }`) only per R5 and `### Files to touch ###`; the prose summary on line 214 is left untouched to stay strictly within write scope.
3. `classify()` in `labs/gaslab/gaslab/rule_engine.py` delegates the collision rule to `_definitive_match()` (lines 396–415); editing that block satisfies `### Files to touch ###` ("the collision block in `classify` only").

---

## Plan

### 1. Approach & exact R2 implementation

#### 1a. `labs/gaslab/gaslab/rule_engine.py` (lines 396–415 in `_definitive_match`)
Signatures, return types, and raised exceptions are unchanged:
- `_definitive_match(reading: GasReading, dna: GasLabDnaView, engine_state: EngineStateBucket, ontology: dict, block_test_passed: bool = False, reading_high: GasReading | None = None, fuel_trim: float | None = None) -> tuple[ChemicalSignature, SampleValidity] | None` (raises none; `GasReading` enforces numeric bounds at construction).
- `classify(reading: GasReading, dna: GasLabDnaView, engine_state: EngineStateBucket, ontology: dict, block_test_passed: bool = False, reading_high: GasReading | None = None, fuel_trim: float | None = None) -> tuple[ChemicalSignature, SampleValidity]` (raises none).

Exact R2 code to write in `_definitive_match`:
```python
    # Collision rule — wiki: GAS_WIKI §8.5 (priority 80)
    collision = grammar.get("collision_rule", {})
    if (
        # T-GASA-7 (F-C2-9): tier_max is the active DNA-scaled tier — with cat normal_with_cat.max, without mild_rich.max.
        reading.co > (
            collision.get("co_tier_max", 0.3)  # vocab: GAS_VOCABULARY §10.2 normal_with_cat.max — Euro 4 with cat
            if dna.has_catalyst
            else collision.get("co_tier_max_no_cat", 1.5)  # vocab: GAS_VOCABULARY §10.2 mild_rich.max — Euro 1 no-cat
        )
        and reading.o2 > collision.get("o2_threshold", 2.0)  # wiki: GAS_WIKI §8.5
    ):
        if (
            reading.co + reading.co2 < collision.get("leak_co_co2_max", 15.0)  # wiki: GASWIKI-04 §4.9 — CO + CO2 < ~15 %
            and reading.hc <= collision.get("hc_max", 100)  # wiki: GASWIKI-05 FAULT_EXHAUST_AIR_LEAK — HC normal; vocab: GAS_VOCABULARY §10.1 normal_borderline.max
        ):
            return ChemicalSignature.EXHAUST_AIR_LEAK, validity  # T-GASA-2 (F-C2-2): the triangle gate's validity
        if (
            lambda_chem(reading) < collision.get("rich_lambda_max", 1.0)  # wiki: GASWIKI-05 FAULT_RICH_MISFIRE — λ < 1.0
            and reading.co > collision.get("rich_co_min", 1.0)  # wiki: GASWIKI-05 FAULT_RICH_MISFIRE — CO > 1.0 %
        ):
            return ChemicalSignature.RICH_MISFIRE, validity  # T-GASA-2 (F-C2-2): the triangle gate's validity
```
When neither inner `if` matches (R2(c)), execution falls through past the collision block to the Priority 40 rich-timing fallback and then `return None` so `classify` continues to Step 3 bound matching.

**Boundary cases checked:**
- Absent `collision_rule` or missing keys in `ontology`: `.get(..., default)` supplies cited defaults (`0.3`, `1.5`, `2.0`, `15.0`, `1.0`, `1.0`, `100`).
- `co == tier_max` (`0.3` with cat / `1.5` no cat) or `o2 == 2.0`: strict `>` does not enter collision.
- `co + co2 == 15.0`: strict `<` does not enter R2(a) `EXHAUST_AIR_LEAK`; evaluated by R2(b).
- `hc == 100` vs `hc == 101` when `co + co2 < 15.0`: `hc == 100` (`<=`) enters R2(a) `EXHAUST_AIR_LEAK`; `hc == 101` skips R2(a) and reaches R2(b) / fall-through.
- `lambda_chem(reading) == 1.0` or `co == 1.0`: strict `<` / `>` do not enter R2(b) `RICH_MISFIRE`; falls through.
- Triangle validity preserved: `VALID` for sum in `[14.0, 17.5]` and `EXTERNAL_O2_SUSPECT` for `(17.5, 18.0]`; `INVALID` already short-circuited before `_definitive_match` grammar rules.

#### 1b. `labs/gaslab/gaslab/data/gas_lab_ontology.yaml` (`reasoning_grammar.collision_rule` only)
Remove `triangle_sum_threshold`, add `leak_co_co2_max`, `rich_lambda_max`, `rich_co_min` with wiki comments, and rewrite `description` to R2:
```yaml
  collision_rule:
    citation: "GAS_WIKI §8.5"
    description: >
      CO > tier_max and O2 > 2.0 % is physically impossible in a single balanced
      combustion event.  First, CO + CO2 < 15.0 % with HC Normal (<= 100 ppm)
      emits EXHAUST_AIR_LEAK (air dilution, GASWIKI-04 §4.9, GASWIKI-05
      FAULT_EXHAUST_AIR_LEAK).  Otherwise, lambda_chem < 1.0 and CO > 1.0 %
      emits RICH_MISFIRE (GASWIKI-05 FAULT_RICH_MISFIRE).  Otherwise the
      collision rule returns nothing and classify continues.  Each return keeps
      the triangle gate's sample_validity (T-GASA-2).
    co_tier_max: 0.3              # vocab: GAS_VOCABULARY §10.2 — Euro 4 with cat; legal idle CO 0.3 % (T-GASA-17 S001)
    co_tier_max_no_cat: 1.5       # vocab: GAS_VOCABULARY §10.2 — Euro 1 no-cat (mild_rich.max); used when has_catalyst is false
    o2_threshold: 2.0             # wiki: GAS_WIKI §8.5
    leak_co_co2_max: 15.0         # wiki: GASWIKI-04 §4.9 — CO + CO2 < ~15 % air dilution -> EXHAUST_AIR_LEAK
    rich_lambda_max: 1.0          # wiki: GASWIKI-05 FAULT_RICH_MISFIRE — lambda < 1.0
    rich_co_min: 1.0              # wiki: GASWIKI-05 FAULT_RICH_MISFIRE — CO > 1.0 %
    hc_max: 100                   # wiki: GAS_WIKI §7.7 — EXHAUST_AIR_LEAK requires HC Normal; vocab: GAS_VOCABULARY §10.1 normal_borderline.max
```

#### 1c. `labs/gaslab/docs/DLD_GASLab.md` (line 272 only, per R5)
Replace line 272 with:
```yaml
  collision_rule:    { co_tier_max: 0.3, co_tier_max_no_cat: 1.5, o2_threshold: 2.0, leak_co_co2_max: 15.0, rich_lambda_max: 1.0, rich_co_min: 1.0, hc_max: 100 }
```

---

### 2. Open choices (option taken, option rejected, why)

1. **`test_rule_engine.py::test_collision_tier_max_scales_with_catalyst` (3 failing params):**
   - *Taken — R3(i):* Change fixed reading channels to `hc=2000, o2=2.1, nox=150` while keeping all 5 `(co, co2, euro, has_catalyst, collision)` tuples and `assert (chem == ChemicalSignature.RICH_MISFIRE) is collision` unchanged. All 5 rows have `λ ∈ [0.9719, 0.9820] < 1.0`, `co > 1.0`, `hc=2000 > 100`, `o2=2.1 ≤ 3.0` (skips masking), and `nox=150 > 100` (prevents Step 3 `RICH_MISFIRE` box `nox <= 100` from false-matching the two `has_catalyst=False` control rows).
   - *Rejected — R3(ii):* Using `hc=50, o2=2.4, nox=40` and changing the assertion to `EXHAUST_AIR_LEAK`. Rejected because it alters the asserted verdict when R3(i) cleanly preserves the `RICH_MISFIRE` assertion and all 5 parameter IDs.
2. **`test_t_aud_740_mutants.py::test_f_p4_4_collision_triangle_arm_returns_rich_misfire_with_low_hc` (2 failing params):**
   - *Taken — R3(ii) + rename:* Keep the two low-HC readings `(80, 1.0, 11.5, 2.5)` (`co+co2=12.5`) and `(100, 1.5, 12.0, 2.5)` (`co+co2=13.5`), update the expected verdict to `(ChemicalSignature.EXHAUST_AIR_LEAK, SampleValidity.VALID)`, rename the test to `test_f_p4_4_collision_leak_arm_returns_exhaust_air_leak_with_low_hc`, and rename param IDs `sum_15_0_low_hc` → `co_co2_12_5_low_hc` and `sum_16_0_edge_hc_100` → `co_co2_13_5_edge_hc_100` (because the old names explicitly stated the deleted `volumetric_sum <= 16.0` arm). This preserves the mutation-killing role for R2(a) (deleting R2(a) falls through to `VVT_FAILURE`; mutating `hc <= hc_max` to `hc < hc_max` fails `co_co2_13_5_edge_hc_100`).
   - *Rejected — R3(i):* Replacing the readings with `co + co2 == 15.0` rich readings (`hc=80/100, co=5.0, co2=10.0, o2=2.1`) to keep `RICH_MISFIRE`. Rejected because it would stop testing the `hc <= 100` air-leak arm that replaces the deleted first arm.
3. **`test_t_gasa_18_co_normal_max.py::test_collision_fires_above_co_0_3_with_cat` (1 failing test):**
   - *Taken — R3(ii) + reading adjustment:* Keep `co=0.4` (the core T-GASA-18 invariant: `0.4 > 0.3` and `< 0.45`, which cannot satisfy R2(b) `co > 1.0`), set `hc=50, nox=150`, and assert `chem == ChemicalSignature.EXHAUST_AIR_LEAK`. Setting `nox=150` (> Step 3 `EXHAUST_AIR_LEAK` max `100`) ensures the test fails (`VVT_FAILURE`) if `co_tier_max` reverts to `0.45`.
   - *Rejected:* Keeping `nox=80` with `hc=50` (would false-pass via Step 3 `EXHAUST_AIR_LEAK` even if `co_tier_max` reverted to `0.45`), or raising `co > 1.0` (would stop testing the `0.3` vs `0.45` threshold).
4. **`test_t_gasa_2_collision_validity.py::test_collision_inside_the_valid_band_stays_valid` (2 failing params):**
   - *Taken — R3(i):* Replace the two lean inputs with rich-misfire inputs at the same triangle sums 15.0 (`hc=1500, co=3.5, co2=9.4, o2=2.1`, λ 0.9256) and 16.0 (`hc=1500, co=3.5, co2=10.4, o2=2.1`, λ 0.9311), keeping `(RICH_MISFIRE, VALID)` and T-GASA-2's intent (collision preserves `VALID`).
   - *Rejected — R3(ii):* Expecting `INCOMPLETE_COMBUSTION` (would stop exercising the collision rule).
5. **`test_t_p8_7_hc_discriminator.py` (3 failing tests):**
   - *Taken — R3(i):* Replace each lean input with a genuine rich-misfire reading that still satisfies `co + co2 < 15.0` (so `hc <= 100` is the sole discriminator preventing R2(a) from firing), keeping all 3 test names, `RICH_MISFIRE` verdicts, `EXTERNAL_O2_SUSPECT` on sum 17.7, and the `hc=101` boundary.
   - *Rejected — R3(ii):* Expecting fall-through verdicts (would stop testing the HC > 100 vs HC <= 100 discriminator).
6. **`test_rule_engine.py::test_collision_still_fires_when_hc_low` and `test_validators.py::test_masking_rule_overrides_all_lean_misfires` (2 failing tests):**
   - *Taken — R3(i):* Replace lean inputs with rich-misfire readings (`λ < 1.0`, `co > 1.0`, `o2 > 2.0`, `sum=16.0`) preserving `hc=300` (< WVT 1000) and `hc=500` respectively and keeping `RICH_MISFIRE` assertions.
   - *Rejected — R3(ii):* Expecting `INCOMPLETE_COMBUSTION` (breaks the tests' stated purpose).

---

### 3. Per-PIN plan (all 13 PINs of P2)

| # | Test ID (`labs/gaslab/tests/unit/...`) | Planned change (new reading / expected verdict / rename) | Supporting wiki line |
|---|---|---|---|
| 1 | `test_rule_engine.py::test_collision_still_fires_when_hc_low` | R3(i): `GasReading(hc=300, co=4.5, co2=9.4, o2=2.1, nox=80)` (λ 0.944, sum 16.0, `hc < 1000`); keep `(RICH_MISFIRE, VALID)` | GASWIKI-05 `FAULT_RICH_MISFIRE`: `CO > 1.0 %`, `O₂ > 2.0 %`, `λ < 1.0`; GASWIKI-04 §4.9–§4.10 |
| 2 | `test_rule_engine.py::test_collision_tier_max_scales_with_catalyst[1.2-11.5-Euro 4-True-True]` | R3(i): shared body `hc=2000, o2=2.1, nox=150` (λ 0.982, sum 14.8); keep param & `RICH_MISFIRE` | GASWIKI-05 `FAULT_RICH_MISFIRE`: `CO > 1.0 %`, `O₂ > 2.0 %`, `λ < 1.0`; GASWIKI-04 §4.9 `CO > tier_max` |
| 3 | `test_rule_engine.py::test_collision_tier_max_scales_with_catalyst[1.2-11.5-Euro 1-True-True]` | R3(i): shared body `hc=2000, o2=2.1, nox=150` (λ 0.982, sum 14.8); keep param & `RICH_MISFIRE` | GASWIKI-05 `FAULT_RICH_MISFIRE`: `CO > 1.0 %`, `O₂ > 2.0 %`, `λ < 1.0`; GASWIKI-04 §4.9 `CO > tier_max` |
| 4 | `test_rule_engine.py::test_collision_tier_max_scales_with_catalyst[1.51-11.2-Euro 1-False-True]` | R3(i): shared body `hc=2000, o2=2.1, nox=150` (λ 0.972, sum 14.81); keep param & `RICH_MISFIRE` (and verify `False` controls `[1.2-...-False-False]` & `[1.5-...-False-False]` return `POA_SIGNATURE != RICH_MISFIRE`) | GASWIKI-05 `FAULT_RICH_MISFIRE`: `CO > 1.0 %`, `O₂ > 2.0 %`, `λ < 1.0`; GASWIKI-04 §4.9 `CO > tier_max` |
| 5 | `test_t_aud_740_mutants.py::test_f_p4_4_collision_triangle_arm_returns_rich_misfire_with_low_hc[sum_15_0_low_hc]` | R3(ii) + rename: keep `(80, 1.0, 11.5, 2.5)` (`co+co2=12.5`), new verdict `(EXHAUST_AIR_LEAK, VALID)`; rename fn → `test_f_p4_4_collision_leak_arm_returns_exhaust_air_leak_with_low_hc`, id → `co_co2_12_5_low_hc` | GASWIKI-04 §4.9 `CO + CO₂ < ~15 % ⇒ EXHAUST_AIR_LEAK`; GASWIKI-05 `FAULT_EXHAUST_AIR_LEAK` `HC normal` |
| 6 | `test_t_aud_740_mutants.py::test_f_p4_4_collision_triangle_arm_returns_rich_misfire_with_low_hc[sum_16_0_edge_hc_100]` | R3(ii) + rename: keep `(100, 1.5, 12.0, 2.5)` (`co+co2=13.5`, `hc=100`), new verdict `(EXHAUST_AIR_LEAK, VALID)`; id → `co_co2_13_5_edge_hc_100` | GASWIKI-04 §4.9 `CO + CO₂ < ~15 % ⇒ EXHAUST_AIR_LEAK`; GASWIKI-05 `FAULT_EXHAUST_AIR_LEAK` `HC normal` |
| 7 | `test_t_gasa_18_co_normal_max.py::test_collision_fires_above_co_0_3_with_cat` | R3(ii): `GasReading(hc=50, co=0.4, co2=10.0, o2=4.0, nox=150)` (`co=0.4 > 0.3`, `co+co2=10.4 < 15.0`, `hc <= 100`), new verdict `EXHAUST_AIR_LEAK` | GASWIKI-04 §4.9 `CO > tier_max AND O₂ > 2.0 % AND CO + CO₂ < ~15 % ⇒ EXHAUST_AIR_LEAK`; GASWIKI-05 `FAULT_EXHAUST_AIR_LEAK` `HC normal` (CO 0.4 % < `FAULT_RICH_MISFIRE` 1.0 %) |
| 8 | `test_t_gasa_2_collision_validity.py::test_collision_inside_the_valid_band_stays_valid[400-1.0-11.5-2.5-RICH_MISFIRE-VALID]` | R3(i): `(1500, 3.5, 9.4, 2.1, RICH_MISFIRE, VALID)` (λ 0.926, sum 15.0); keep assertion `(RICH_MISFIRE, VALID)` | GASWIKI-05 `FAULT_RICH_MISFIRE` (`CO > 1.0 %`, `O₂ > 2.0 %`, `λ < 1.0`); GASWIKI-04 §4.1 VALID band |
| 9 | `test_t_gasa_2_collision_validity.py::test_collision_inside_the_valid_band_stays_valid[300-2.0-10.0-4.0-RICH_MISFIRE-VALID]` | R3(i): `(1500, 3.5, 10.4, 2.1, RICH_MISFIRE, VALID)` (λ 0.931, sum 16.0); keep assertion `(RICH_MISFIRE, VALID)` | GASWIKI-05 `FAULT_RICH_MISFIRE` (`CO > 1.0 %`, `O₂ > 2.0 %`, `λ < 1.0`); GASWIKI-04 §4.1 VALID band |
| 10 | `test_t_p8_7_hc_discriminator.py::test_high_hc_collision_routes_to_rich_misfire_not_exhaust_leak` | R3(i): `_reading(co=7.0, hc=650, co2=7.9, o2=2.8, nox=80)` (`co+co2=14.9 < 15.0`, sum 17.7, λ 0.883); keep `(RICH_MISFIRE, EXTERNAL_O2_SUSPECT)` | GASWIKI-05 `FAULT_RICH_MISFIRE` (`CO > 1.0 %`, `λ < 1.0`, `HC high`); `FAULT_EXHAUST_AIR_LEAK` (`HC normal`) |
| 11 | `test_t_p8_7_hc_discriminator.py::test_high_hc_collision_triangle_normal_routes_to_rich_misfire` | R3(i): `_reading(co=5.0, hc=650, co2=8.8, o2=2.2, nox=80)` (`co+co2=13.8 < 15.0`, sum 16.0, λ 0.917); keep `(RICH_MISFIRE, VALID)` | GASWIKI-05 `FAULT_RICH_MISFIRE` (`CO > 1.0 %`, `O₂ > 2.0 %`, `λ < 1.0`, `HC high`) |
| 12 | `test_t_p8_7_hc_discriminator.py::test_hc_101_routes_to_rich_misfire` | R3(i): `_reading(co=6.0, hc=101, co2=8.8, o2=2.2, nox=30)` (`co+co2=14.8 < 15.0`, sum 17.0, λ 0.909); keep `RICH_MISFIRE` (at `hc=100` same gas emits `EXHAUST_AIR_LEAK`) | GASWIKI-05 `FAULT_EXHAUST_AIR_LEAK` (`HC normal` ≤ 100); `FAULT_RICH_MISFIRE` (`CO > 1.0 %`, `λ < 1.0`) |
| 13 | `test_validators.py::test_masking_rule_overrides_all_lean_misfires` (RICH_MISFIRE sub-case only) | R3(i): `reading_rm = GasReading(hc=500, co=5.0, co2=8.8, o2=2.2, nox=50)` (λ 0.923, sum 16.0); keep `RICH_MISFIRE` | GASWIKI-05 `FAULT_RICH_MISFIRE` (`HC high`, `CO > 1.0 %`, `O₂ > 2.0 %`, `λ < 1.0`) |

---

### 4. New tests (R4) — `labs/gaslab/tests/unit/test_t_aud_673_d2_collision_rich_gate.py`

Euro 4 port-injection DNA with catalyst (`has_catalyst=True`, `fuel_delivery_type="PORT_INJECTION"`, `euro_emission_category="EURO_4"`), `EngineStateBucket.STABILIZED_IDLE`:
1. `(a)` `GasReading(hc=950, co=0.7, co2=11.0, o2=3.2, nox=35)` (era1_002, λ 1.112) → `chem != ChemicalSignature.RICH_MISFIRE`.
2. `(b)` `GasReading(hc=50, co=0.4, co2=11.0, o2=4.5, nox=40)` (λ 1.259) → `(ChemicalSignature.EXHAUST_AIR_LEAK, SampleValidity.VALID)`.
3. `(c)` `GasReading(hc=1500, co=3.0, co2=11.0, o2=2.2, nox=30)` (λ 0.952, sum 16.2) → `(ChemicalSignature.RICH_MISFIRE, SampleValidity.VALID)`.
4. `(d)` `GasReading(hc=300, co=2.0, co2=10.0, o2=4.0, nox=80)` (λ 1.142, HC > 100) → `chem not in (ChemicalSignature.RICH_MISFIRE, ChemicalSignature.EXHAUST_AIR_LEAK)`.

Red-gate check: create this test file first and run Verification step 2 against the unedited base before editing `rule_engine.py` — (a) and (b) must fail on the base (`RICH_MISFIRE` instead of non-`RICH_MISFIRE` / `EXHAUST_AIR_LEAK`), confirming the tests are live before code changes.

---

### 5. Rules and gates added by this plan (population, false pass, false fail, coupling)

| Rule / Gate | Population checked on (design) | Population it will run over (command) | False pass | False fail | Changes what later steps run against? |
|---|---|---|---|---|---|
| **R2(a)** air-leak arm (`co + co2 < 15.0 and hc <= 100` → `EXHAUST_AIR_LEAK`) | 4 R4 readings + 13 P2 PIN readings + 3 control/mutant vectors (read-only Python sim on `265c4033`) | `D2.py`, gaslab (342 tests), wired (282 tests), ui (144 tests) via Verification steps 1–5 | A rich-with-low-HC exhaust reading with `co + co2 < 15.0` and `co > 1.0` (e.g. `hc=80, co=1.5, co2=12.0, o2=2.5`) routes to `EXHAUST_AIR_LEAK` instead of `RICH_MISFIRE` because R2(a) runs before R2(b) (intended per R2 order and GASWIKI-05 `FAULT_RICH_MISFIRE` requiring high HC). | An exhaust leak with `co + co2 >= 15.0` (physically undiluted petrol) or `hc > 100` (co-existing combustion fault) does not take R2(a) and falls through to R2(b) or Step 3 bound matching. | Yes — intercepts `co + co2 < 15.0, hc <= 100` readings inside the collision entry gate before R2(b), rich-timing fallback, and Step 3 bound matching. |
| **R2(b)** rich-misfire arm (`lambda_chem < 1.0 and co > 1.0` → `RICH_MISFIRE`) | 4 R4 readings + 13 P2 PIN readings + `no_lambda` / `no_hc_gate` mutants (read-only Python sim on `265c4033`) | Same Verification steps 1–5 (`D2.py`, gaslab 342, wired 282, ui 144) | A rich reading with `co > 1.0`, `o2 > 2.0`, `lambda_chem < 1.0`, `hc > 100` but `nox > 100` (e.g. multi-fault) emits `RICH_MISFIRE` before Step 3 bound matching (`CATALYST_OVERWHELMED`). | A genuine misfire with `co <= 1.0` or `lambda_chem >= 1.0` (e.g. lean-side misfire) does not take R2(b) and falls through to Step 3 (intended per R2 / D2). | Yes — intercepts `lambda < 1.0, co > 1.0` collision readings before Priority 40 rich-timing fallback and Step 3 bound matching. |
| **R2(c)** fall-through (collision returns nothing) | R4(a) `era1_002` and R4(d) `(hc=300, co=2.0, co2=10.0, o2=4.0)` | Same Verification steps 1–5 | A reading that should have been classified as leak or rich misfire silently falls through to a catch-all (`VVT_FAILURE` or `INCOMPLETE_COMBUSTION`) if thresholds drift. | None directly; fall-through only defers to existing Priority 40 and Step 3 rules. | Yes — exposes previously collision-captured lean/moderate-CO readings to Priority 40 and Step 3 bound matching (`_matching_fault_candidates` → `_resolve_candidates` → `_candidate_rank`), which is why P2's 13 PIN tests change verdict. |
| **R4 unit-test gate** (`test_t_aud_673_d2_collision_rich_gate.py`) | Simulated on base + R2 + `no_lambda` mutant + `no_hc_gate` mutant | Verification step 2 (`pytest -q tests/unit/test_t_aud_673_d2_collision_rich_gate.py`) and step 3 (full gaslab suite) | Could pass if R2(a) misclassified R4(a) as `EXHAUST_AIR_LEAK` (R4(a) only asserts `!= RICH_MISFIRE`), mitigated by R4(d) asserting neither `RICH_MISFIRE` nor `EXHAUST_AIR_LEAK` and by `D2.py`. | Fails if R2(a) or R2(b) thresholds or order deviate, or if `sample_validity` is overwritten. | No (read-only test suite, `PYTHONDONTWRITEBYTECODE=1`, `-p no:cacheprovider`). |
| **Static & anti-orphan gate** (`py_compile`, `ruff`, `ruff --select S`, `pyright`, anti-orphan grep) | Pre-checked `triangle_sum_threshold` references across `labs/` and `apps/` | Edited `.py` files and YAML keys during implement phase | Style/type checks do not verify domain thresholds (covered by R4 + Verification steps 1–5). | Fails on syntax, lint, security, typing error, or unread YAML key. | No (read-only checks). |

---

### 6. Implementation commands and paths written (after `Plan: APPROVED`)

**Paths to create/modify (all within `### Files to touch ###`, inside worktree `C:\4DApp\.agy\T-AUD-804`):**
- CREATE `labs/gaslab/tests/unit/test_t_aud_673_d2_collision_rich_gate.py`
- MODIFY `labs/gaslab/gaslab/data/gas_lab_ontology.yaml` (`reasoning_grammar.collision_rule` only)
- MODIFY `labs/gaslab/gaslab/rule_engine.py` (collision block in `_definitive_match` only)
- MODIFY `labs/gaslab/docs/DLD_GASLab.md` (line 272 `collision_rule:` only)
- MODIFY `labs/gaslab/tests/unit/test_rule_engine.py` (2 P2 test functions only)
- MODIFY `labs/gaslab/tests/unit/test_t_aud_740_mutants.py` (1 P2 test function only)
- MODIFY `labs/gaslab/tests/unit/test_t_gasa_18_co_normal_max.py` (1 P2 test function only)
- MODIFY `labs/gaslab/tests/unit/test_t_gasa_2_collision_validity.py` (1 P2 test function only)
- MODIFY `labs/gaslab/tests/unit/test_t_p8_7_hc_discriminator.py` (3 P2 test functions only)
- MODIFY `labs/gaslab/tests/unit/test_validators.py` (`RICH_MISFIRE` sub-case of 1 P2 test function only)
- UPDATE `apps/wired/audit_tasks/progress_notes/T-AUD-804.md` (append `VERIFICATION GATE`, `CODE REVIEW`, updated `## Time`)
- CREATE `apps/wired/audit_tasks/results/RESULT_T-AUD-804.md`

**Commands to run on implementation (no `git commit`, `git push`, `git switch`, or `git checkout`):**
1. Record implement-phase start UTC clock.
2. Create `labs/gaslab/tests/unit/test_t_aud_673_d2_collision_rich_gate.py` and run Verification step 2 (red gate: expect (a) and (b) fail on base).
3. Edit `gas_lab_ontology.yaml`, `rule_engine.py`, `DLD_GASLab.md`, and the 6 PIN test files.
4. Run inner-loop static checks (`$PY -m py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`) on all touched `.py` files, plus anti-orphan check for `leak_co_co2_max`, `rich_lambda_max`, `rich_co_min` and absence of `triangle_sum_threshold`.
5. Run Verification steps 1–6 (with `PYTHONDONTWRITEBYTECODE=1` and `PYTHONPATH="<worktree>\labs\gaslab;<worktree>\apps\ui;<worktree>\apps\wired"` before steps 2–5):
   - Step 1: `D2.py` → expect `NOREPRO D2`
   - Step 2: `test_t_aud_673_d2_collision_rich_gate.py` → expect `4 passed`
   - Step 3: `labs/gaslab` suite → expect `342 passed, 1 skipped, 4 deselected`
   - Step 4: `apps/wired` suite → expect `282 passed`
   - Step 5: `apps/ui` suite → expect `144 passed`
   - Step 6: `git status --porcelain` & `git diff 265c4033 --stat` → confirm only `### Files to touch ###` paths.
6. Record implement-phase end UTC clock and compute duration via `.venv-loop/Scripts/python.exe`; complete `VERIFICATION GATE`, `CODE REVIEW`, `## Time`, and `apps/wired/audit_tasks/results/RESULT_T-AUD-804.md`.

---

## Implementation & Corrections C1–C4 Evidence

### C1 — Three added mutant-killing cases in `test_t_aud_673_d2_collision_rich_gate.py`

All three cases run on Euro 4 port-injection DNA with catalyst (`has_catalyst=True`), `EngineStateBucket.STABILIZED_IDLE`:

| Case | Reading (`hc, co, co2, o2, nox`) | Measured metrics | Live R2 verdict | Step-3 fall-through candidates (`_matching_fault_candidates` / `_resolve_candidates`) | Mutant(s) killed & mutant verdict |
|---|---|---|---|---|---|
| **(e)** | `GasReading(hc=50, co=0.5, co2=14.5, o2=2.2, nox=150)` | `co + co2 = 15.00` (exact), `λ = 1.0867 >= 1.0`, `sum = 17.20` (`VALID`), `hc = 50 <= 100` | `(VVT_FAILURE, VALID)` → `chem != EXHAUST_AIR_LEAK` PASS | `['VVT_FAILURE']` / `['VVT_FAILURE']` (Step-3 `EXHAUST_AIR_LEAK` excluded by `co2=14.5 > 13.0` and `nox=150 > 100`; no later rule emits `EXHAUST_AIR_LEAK`) | Dropping `co + co2 < 15.0` → `(EXHAUST_AIR_LEAK, VALID)` FAIL; loosening `<` to `<=` → `(EXHAUST_AIR_LEAK, VALID)` FAIL |
| **(f)** | `GasReading(hc=2000, co=1.0, co2=12.0, o2=2.1, nox=150)` | `co = 1.0` (exact), `λ = 0.9887 < 1.0`, `co + co2 = 13.00`, `sum = 15.10` (`VALID`), `hc = 2000 > 100` | `(POA_SIGNATURE, VALID)` → `chem != RICH_MISFIRE` PASS | `['POA_SIGNATURE', 'VVT_FAILURE', 'INCOMPLETE_OXIDATION']` → `POA_SIGNATURE` (Step-3 `RICH_MISFIRE` excluded by `nox=150 > 100`; no later rule emits `RICH_MISFIRE`) | Dropping `co > 1.0` → `(RICH_MISFIRE, VALID)` FAIL; loosening `>` to `>=` → `(RICH_MISFIRE, VALID)` FAIL |
| **(g)** | `GasReading(hc=80, co=4.0, co2=9.8, o2=2.1, nox=150)` | `hc = 80 <= 100`, `co + co2 = 13.80 < 15.0`, `λ = 0.9705 < 1.0`, `co = 4.0 > 1.0`, `sum = 15.90` (`VALID`) | `(EXHAUST_AIR_LEAK, VALID)` PASS | `['VVT_FAILURE']` / `['VVT_FAILURE']` (Step-3 `EXHAUST_AIR_LEAK` excluded by `co=4.0 > 0.5`, `nox=150 > 100`, `λ=0.9705 < 1.05`; no later rule can give `(EXHAUST_AIR_LEAK, VALID)` by itself) | Swapping R2(b) before R2(a) → `(RICH_MISFIRE, VALID)` FAIL |

Complete empirical mutant matrix against live `labs/gaslab/gaslab/rule_engine.py`:
- `M_drop_co_co2`: killed by `(e)` (`EXHAUST_AIR_LEAK`)
- `M_loosen_co_co2_le`: killed by `(e)` (`EXHAUST_AIR_LEAK`)
- `M_drop_hc_le_100`: killed by `(c)` (`EXHAUST_AIR_LEAK`), `(d)` (`EXHAUST_AIR_LEAK`)
- `M_drop_lambda`: killed by `(d)` (`RICH_MISFIRE`)
- `M_drop_co_gt_1`: killed by `(f)` (`RICH_MISFIRE`)
- `M_loosen_co_ge_1`: killed by `(f)` (`RICH_MISFIRE`)
- `M_swap_order`: killed by `(g)` (`RICH_MISFIRE`)

### C2 — Red gate on unedited base (`265c4033`, without `| tail -1`)

Command (run from `C:\4DApp\.agy\T-AUD-804\labs\gaslab` with `PYTHONDONTWRITEBYTECODE=1` and worktree `PYTHONPATH`, before editing `rule_engine.py`):
```powershell
C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q -rA tests/unit/test_t_aud_673_d2_collision_rich_gate.py
```
Per-case result lines (6 failed, 1 passed in 0.49s):
```text
PASSED tests/unit/test_t_aud_673_d2_collision_rich_gate.py::test_r4c_genuine_rich_misfire_emits_rich_misfire_valid
FAILED tests/unit/test_t_aud_673_d2_collision_rich_gate.py::test_r4a_lean_era1_002_is_not_rich_misfire
FAILED tests/unit/test_t_aud_673_d2_collision_rich_gate.py::test_r4b_low_hc_air_leak_emits_exhaust_air_leak_valid
FAILED tests/unit/test_t_aud_673_d2_collision_rich_gate.py::test_r4d_lean_high_co_high_hc_falls_through
FAILED tests/unit/test_t_aud_673_d2_collision_rich_gate.py::test_c1e_low_hc_at_co_plus_co2_exact_15_0_is_not_exhaust_air_leak
FAILED tests/unit/test_t_aud_673_d2_collision_rich_gate.py::test_c1f_high_hc_rich_at_co_exact_1_0_is_not_rich_misfire
FAILED tests/unit/test_t_aud_673_d2_collision_rich_gate.py::test_c1g_both_arms_true_prefers_exhaust_air_leak_before_rich_misfire
```
Observed old-rule verdicts on base:
- (a) `RICH_MISFIRE` (expected `!= RICH_MISFIRE`)
- (b) `(RICH_MISFIRE, VALID)` (expected `(EXHAUST_AIR_LEAK, VALID)`)
- (c) `(RICH_MISFIRE, VALID)` (passed on base — genuine rich misfire)
- (d) `RICH_MISFIRE` (expected neither `RICH_MISFIRE` nor `EXHAUST_AIR_LEAK`)
- (e) `EXHAUST_AIR_LEAK` (expected `!= EXHAUST_AIR_LEAK`)
- (f) `RICH_MISFIRE` (expected `!= RICH_MISFIRE`)
- (g) `(RICH_MISFIRE, VALID)` (expected `(EXHAUST_AIR_LEAK, VALID)`)

---

## VERIFICATION GATE

**Verdict: CLEAN**

All Verification steps 1–6 ran from the worktree `C:\4DApp\.agy\T-AUD-804` with `PYTHONDONTWRITEBYTECODE=1` and `PYTHONPATH=C:\4DApp\.agy\T-AUD-804\labs\gaslab;C:\4DApp\.agy\T-AUD-804\apps\ui;C:\4DApp\.agy\T-AUD-804\apps\wired` (steps 2–5).

| Gate / Step | Command (worktree) | Exit | Output | Expected | Status |
|---|---|---|---|---|---|
| Step 1 (probe) | `$PY -I -B audit/logic_20261213/probes/T-AUD-673/D2.py` | 1 | `NOREPRO D2` (previous `REPRO D2` absent) | `NOREPRO D2` | PASS |
| Step 2 (new tests) | `(cd labs/gaslab) $PY -m pytest -p no:cacheprovider -q tests/unit/test_t_aud_673_d2_collision_rich_gate.py` | 0 | `7 passed in 0.39s` | `7 passed` (C1) | PASS |
| Step 3 (gaslab) | `(cd labs/gaslab) $PY -m pytest -p no:cacheprovider -q` | 0 | `345 passed, 1 skipped, 4 deselected in 18.71s` | `345 passed, 1 skipped, 4 deselected` (C1) | PASS |
| Step 4 (wired) | `(cd apps/wired) $PY -m pytest -p no:cacheprovider -q` | 0 | `282 passed in 35.44s` | `282 passed` | PASS |
| Step 5 (ui) | `(cd apps/ui) $PY -m pytest -p no:cacheprovider -q` | 0 | `144 passed in 14.44s` | `144 passed` | PASS |
| Step 6 (scope) | `git status --porcelain` + `git diff 265c4033 --stat` | 0 | 9 modified + 3 untracked (all 12 paths in `### Files to touch ###`, no commits per lane rules) | Only `### Files to touch ###` paths | PASS |
| `py_compile` | `$PY -m py_compile <8 touched .py files>` | 0 | clean | 0 errors | PASS |
| `ruff check` | `py -m ruff check <8 touched .py files>` | 0 | `All checks passed!` | 0 errors | PASS |
| `ruff --select S` | `py -m ruff check --select S labs/gaslab/gaslab/rule_engine.py` (and `--ignore S101` on 7 touched test files) | 0 | `All checks passed!` | 0 security findings | PASS |
| `pyright` | `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe <8 touched .py files>` | 0 | `0 errors, 0 warnings, 0 informations` | 0 errors | PASS |
| Anti-orphan | `Select-String` across `labs/` and `apps/` (`*.py, *.yaml`) | 0 | `leak_co_co2_max`, `rich_lambda_max`, `rich_co_min` each defined in `gas_lab_ontology.yaml` and read in `rule_engine.py`; `triangle_sum_threshold` 0 matches | All new keys read; old key removed | PASS |

---

## CODE REVIEW

**Verdict: CLEAN (0 blocking findings, 0 warnings)**

| Axis | Status | Review notes |
|---|---|---|
| 1. Scope (BLOCKING) | PASS | Diff against `265c4033` + untracked files match the 12 paths of `### Files to touch ###` verbatim: `rule_engine.py` collision block only, `gas_lab_ontology.yaml` `reasoning_grammar.collision_rule` only, `DLD_GASLab.md` line 272 only, 6 P2 PIN test files (13 PIN tests only), new `test_t_aud_673_d2_collision_rich_gate.py`, progress note, and RESULT. Out-of-scope files (`audit/logic_20261213/probes/`, `graph/`, `PROGRESS.md`, catch-all rules, `_specificity`) untouched. |
| 2. Contracts (BLOCKING) | PASS | No COMLab payload fields added or renamed. All 3 new ontology keys (`leak_co_co2_max`, `rich_lambda_max`, `rich_co_min`) have live readers in `rule_engine.py::_definitive_match`; removed key `triangle_sum_threshold` has zero remaining references across `labs/` and `apps/`. |
| 3. Provenance (BLOCKING) | PASS | Every numeric threshold in `rule_engine.py` and `gas_lab_ontology.yaml` carries an inline `# wiki:` or `# vocab:` citation (`GASWIKI-04 §4.9`, `GASWIKI-05 FAULT_RICH_MISFIRE`, `GASWIKI-05 FAULT_EXHAUST_AIR_LEAK`, `GAS_WIKI §8.5`, `GAS_VOCABULARY §10.1–§10.2`). |
| 4. Boundaries (BLOCKING) | PASS | No cross-lab imports added; `rule_engine.py` stays inside `labs/gaslab`. Triangle gate validity (`VALID` / `EXTERNAL_O2_SUSPECT`) is preserved on both collision returns (T-GASA-2). |
| 5. Tests | PASS | 7 new unit tests (R4 a–d + C1 e–g) are pure unit tests with no network or live app dependency; red gate confirmed 6/7 failed for the exact old-rule verdicts before the fix; all 7 named mutants are empirically killed; all 13 P2 PIN tests preserved per R3 and plan choices 1–6 (C4). |
| 6. Structural craft | PASS | Smallest change satisfying R1–R5 and C1–C4; no drive-by refactors; `py_compile`, `ruff`, `ruff --select S`, and `pyright` all clean. |

---

## Time

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| plan | `2026-12-14T18:04:19Z` | `2026-12-14T18:07:53Z` | `3.6` | `ABSENT` |
| implement | `2026-12-14T18:14:08Z` | `2026-12-14T18:18:56Z` | `4.8` | `ABSENT` |
