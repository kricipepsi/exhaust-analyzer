# T-AUD-555 progress note — GASLab triangle leak gate

Task: `apps/wired/audit_tasks/T-AUD-555_gaslab_triangle_leak_gate_555(3).md` (plan: REQUIRED).
Status: **redispatch 1 implemented (plan APPROVED, correction 1); see the redispatch section below.** Plan-stage status: plan written, stopped before the first edit for approval. One SOFT scope finding
is in `T-AUD-555.blocker.json` (Cowork must choose option A or B below).

## Baseline (First action, read-only)

```
git status --porcelain            -> (empty)
git branch --show-current         -> audit-T-AUD-fixes-20261211
git rev-parse --short HEAD        -> 59f463f5          BASE=59f463f5
contracts.py:25                   HC_FACTOR: float = 0.0006  (PT, T-AUD-553 landed)
gas_lab_ontology.yaml:23          sum_valid_max: 16.0       # wiki: GAS_WIKI §6.1, vocab: GAS_VOCABULARY §10.6   (P0)
rule_engine.py:84                 16.0 < volumetric_sum <= 18.0  # wiki: GAS_WIKI §4.4                             (P1)
GAS_VOCABULARY.md:421             external_o2_suspect:    { min: 16.0, max: 18.0 }                              (P2)
Preconditions loop                -> checked (no MISSING line)
```

## Readiness challenge

- (a) Starting state matches the task: clean tree, branch `audit-T-AUD-fixes-20261211`, BASE `59f463f5`, PT 0.0006,
  P0/P1/P2 at lines 23/84/421. YES.
- (b) Test fails for the intended reason: the NEW reading (HC 80, CO 0.15, CO2 13.4, O2 3.6, NOx 100; sum 17.15,
  CO+CO2 13.55, `lambda_chem` 1.178) on BASE gives `SAMPLE_INVALID/INVALID` at fuel_trim 0.0 and
  `EXHAUST_AIR_LEAK/EXTERNAL_O2_SUSPECT` at fuel_trim 12.0, because `_is_external_o2_suspect_leak` keys on
  `16.0 < sum <= 18.0` (command: `C:/4DApp/recheck/T-AUD-555/probe.py`, run from `labs/gaslab`). YES.
- (c) Independent expected value: undiluted CH1.85 dry exhaust, K 3.5 (`recheck/T-AUD-555/sum_curve.py`) gives a sum
  maximum of 17.23 % over λ 0.85-1.30 (17.23 at 0.85, 15.44 at 1.00, 15.98 at 1.10, 16.81 at 1.30); it matches
  CALC_T-AUD-528 (17.19 at 0.85) and `lambda_chem` round-trips it (0.847 ... 1.299). The Sun MGA rows (Chan 1997
  Table A-3, library `:1430-1432`) give 17.25 / 17.03 at λ 1.10. New edge 17.5 is above both. The rehearsal
  (P3 value 17.5) gives the drift and window assertions below.
- (d) No contradiction prevents writing the plan. One SCOPE finding (SOFT) needs a Cowork choice before
  implementation: the code VALID band lives in `gaslab/validity_gates.py::triangle_gate` (line 31,
  `if volumetric_sum > 16.0`), which `### Files to touch ###` does not list. See Plan § Decision 1.
- (e) Teach-back: move the undiluted-exhaust ceiling `sum_valid_max` to 17.5 and re-key the trim-split leak rule so
  that a sum in (17.5, 18] with CO+CO2 below 15 % is the leak band, with vocab §10.6 and the pinned tests moved to
  match. The decisive check is the NEW test: the Sun MGA lean reading (sum 17.15) is `SAMPLE_INVALID` /
  `EXHAUST_AIR_LEAK` on BASE and neither after, with gaslab, comlab and wired suites green.

### Assumptions worked past

- "λ about 1.10": no undiluted reading has Brettschneider λ 1.10 and sum about 17 (the model gives 15.98 at 1.10).
  The NEW reading is the Sun MGA after-cat lean row (stated λ 1.10) with the before-cat CO 0.15, so that it lies
  inside the leak chemistry (CO >= 0.1, HC <= 100). Its `lambda_chem` is 1.178. I take "about 1.10" as the Sun
  row's stated λ.
- P3 says the rehearsal suite was `286 passed`; on BASE `59f463f5` the gaslab suite is `294 passed, 3 skipped,
  4 deselected` (throwaway copy, below). The population grew since the rehearsal; no effect on the plan.
- The collision rule's `triangle_sum_threshold: 16.0` (`reasoning_grammar.collision_rule`, wiki §8.5) also splits
  on sum > 16. The task scopes the ontology edit to `validity_gates.exhaust_gas_triangle` only, so it stays. It only
  fires on CO above the tier with O2 > 2 (non-equilibrium pattern), not on lean exhaust.

## Plan

### Approach

Computed undiluted sum (λ 0.85-1.30, `recheck/T-AUD-555/sum_curve.py`, `gaslab.brettschneider.lambda_chem` cross-check):

| λ | CO2 | CO | O2 | sum | CO+CO2 | lambda_chem |
|---|---|---|---|---|---|---|
| 0.85 | 11.61 | 5.62 | 0.00 | 17.23 | 17.23 | 0.847 |
| 0.90 | 12.88 | 3.69 | 0.00 | 16.57 | 16.57 | 0.897 |
| 1.00 | 15.34 | 0.10 | 0.00 | 15.44 | 15.44 | 0.996 |
| 1.10 | 13.86 | 0.10 | 2.03 | 15.98 | 13.96 | 1.097 |
| 1.20 | 12.64 | 0.10 | 3.70 | 16.43 | 12.74 | 1.198 |
| 1.30 | 11.61 | 0.10 | 5.09 | 16.81 | 11.71 | 1.299 |

Sun MGA measured lean λ 1.10: before-cat sum 17.25 (CO+CO2 13.05), after-cat 17.03 (CO+CO2 13.43).

Edits (option A, recommended; option B is the same less the items marked [A]):

1. `gas_lab_ontology.yaml` `validity_gates.exhaust_gas_triangle`: `sum_valid_max: 16.0` -> `17.5`, comment
   cites Sun MGA lean 17.25 and CALC_T-AUD-528 17.2 at λ 0.85; description `[14, 18]` text unchanged.
   `sum_external_o2_max` stays 18.0; `sum_valid_min` 14.0 and `dilution_screen` untouched (out of scope).
2. `GAS_VOCABULARY.md` §10.6: `normal: { min: 15.0, max: 17.5 }`, `external_o2_suspect: { min: 17.5, max: 18.0 }`.
   The other three tiers are unchanged.
3. `rule_engine.py::_is_external_o2_suspect_leak` only: replace the literal `16.0 < volumetric_sum <= 18.0` with
   `sum_valid_max < volumetric_sum <= sum_external_o2_max` read from `ontology["validity_gates"]["exhaust_gas_triangle"]`
   (fallbacks 17.5 / 18.0), and add `reading.co + reading.co2 < 15.0` with the source line Bridge TSN 17
   ("The combined addition of CO and CO2 on gasoline is about 15%", RULINGS W1438). The HC, CO and O2 conditions stay.
   Undiluted exhaust never exceeds 17.25 % (table), so the band (17.5, 18] with low carbon and O2 > 2 is air
   dilution only.
4. [A] `validity_gates.py::triangle_gate`: `if volumetric_sum > 16.0` -> `> 17.5`, comment `(17.5, 18]` with the same
   citation. This makes the code VALID band equal the ontology and vocab (Goal sentence 2).
5. Tests (old -> new), each checked on the throwaway copy:
   - `test_ontology.py::test_validity_gates_match_wiki`: `sum_valid_max == 16.0` -> `== 17.5`; docstring
     `[14.0, 16.0]` -> `[14.0, 17.5]`.
   - `test_validators.py::test_wiki_drift_thresholds_match_vocab`: no change. It compares ontology with vocab;
     it passes once edit 2 lands (rehearsal: not in the failed list). The task lists it as a P0-alone failure only.
   - `test_rule_engine.py::test_wideband_o2_bias_low_co2_window_follows_triangle`: `{"min": 5.7, "max": 11.0}` ->
     `{"min": 5.7, "max": 12.5}` (17.5 - 5.0 - 0.0); docstring 14-16 -> 14-17.5. This widens the wideband
     O2_SENSOR_BIASED_LOW CO2 window as a consequence of the gate, not to pass a test: undiluted rich λ 0.85 has
     CO2 11.6 with CO 5.6 (table), which the old 11.0 window excluded.
   - `test_rule_engine.py::test_leak_physical_when_fuel_trim_positive` (and its two siblings
     `..._sampling_error_when_fuel_trim_in_band`, `..._unchanged_when_fuel_trim_none` for "same gases"): reading
     `o2=11.5` (sum 16.7) -> `o2=12.5` (sum 17.7); docstring "16–18 band" -> "17.5–18 band". Assertions unchanged
     (LEAK/EXTERNAL_O2_SUSPECT; SAMPLE_INVALID/INVALID; SAMPLE_INVALID/INVALID). Rehearsal: the siblings still pass
     unchanged, but they then no longer exercise the leak band; the move keeps them on it.
   - [A] `test_validity_gates.py::test_triangle_external_o2_suspect` and
     `::test_sample_validity_o2_suspect_passes_dilution`: reading `o2=2.0` (sum 17.1) -> `o2=2.7` (sum 17.8);
     docstring/comment `16 < sum ≤ 18` -> `17.5 < sum ≤ 18`. Assertions unchanged.
   - [A] `test_rule_engine.py::test_collision_routes_to_external_o2`,
     `test_t_gasa_2_collision_validity.py::test_collision_above_the_band_stays_suspect`,
     `test_t_p8_7_hc_discriminator.py::test_exhaust_leak_normal_hc_routes_to_exhaust_air_leak` and
     `::test_high_hc_collision_routes_to_rich_misfire_not_exhaust_leak`: they assert validity
     `EXTERNAL_O2_SUSPECT` for collision readings with sum in (16, 17.5]. Chemistry assertions stay; I move each
     reading's O2 so the sum is in (17.5, 18] and keep the validity assertion (preferred: it keeps the test on the
     band it names). **Two of these files are not in `### Files to touch ###`** (finding F1).
   - NEW `test_validity_gates.py::test_undiluted_lean_sum_17_is_not_leak_or_invalid`, parametrized on fuel_trim
     (None, 0.0, 12.0): reading HC 80, CO 0.15, CO2 13.4, O2 3.6, NOx 100 (Sun MGA lean, sum 17.15) through
     `classify(..., STABILIZED_IDLE, load_ontology(), fuel_trim=t)`; asserts chem not in {EXHAUST_AIR_LEAK,
     SAMPLE_INVALID} and validity != INVALID. BASE: fails at 0.0 and 12.0 (probe above). Patched copy (A): VVT_FAILURE /
     VALID at all three. Under B it passes too (validity EXTERNAL_O2_SUSPECT).

### Choices the task leaves open

- **Decision 1 (needs Cowork) — the code VALID band.** A (recommended): edit `validity_gates.py::triangle_gate` and the
  four collateral tests; needs `validity_gates.py`, `test_t_gasa_2_collision_validity.py` and
  `test_t_p8_7_hc_discriminator.py` added to `### Files to touch ###`. B (in current scope): leave `triangle_gate` at
  16.0; a sum in (16, 17.5] stays `EXTERNAL_O2_SUSPECT` (warn and continue, not invalid). B satisfies the NEW test and
  criteria 1-4 but not Goal sentence 2 ("The VALID band ... in code ... agree"): ontology/vocab say VALID to 17.5,
  `triangle_gate` says VALID to 16.0. Rejected as default because it leaves the disagreement the row exists to remove.
- **Decision 2 — leak key.** Taken: sum above the undiluted ceiling (ontology `sum_valid_max`, 17.5) up to
  `sum_external_o2_max` (18.0) AND CO+CO2 < 15.0 AND the existing HC/CO/O2 chemistry. Rejected: carbon floor alone
  (CO+CO2 < 15 with O2 high, any sum <= 18) — Sun's undiluted lean row has CO+CO2 13.05 and the model gives 13.96 at
  λ 1.10, so it re-flags the very reading the row must clear. Note: the wiki lines ruled in W0306 / W0789 (T-AUD-533) state the
  carbon-only form ("high O2 with CO + CO2 below about 15 %"); the plan narrows it with the sum ceiling, because
  the same ruling W1438 says undiluted lean reaches about 17 % — Cowork should confirm this reading of R1. Rejected: a lower carbon floor (about 11.7 = λ 1.30)
  — no source line; it is a λ ceiling in disguise.
- **`sum_external_o2_max` and P2.** `sum_external_o2_max` stays 18.0 (above 18 is ambient/probe, §4.1). P2 becomes
  `{ min: 17.5, max: 18.0 }`.
- **Tradeoff that lost.** Gas-only trim split for light air dilution: a diluted sample with sum in (16, 17.5]
  (stoichiometric exhaust plus up to about 37 % air: sum = 15.44 + 5.51·share) no longer goes to the fuel-trim
  leak/sampling split. Gas data cannot separate it from a lean engine (wiki §4.4 "cannot distinguish"; CALC: diluted
  stoich and lean λ give the same CO+CO2+O2 pair). Such a reading with CO2 <= 13 and O2 >= 2 still reaches
  `EXHAUST_AIR_LEAK` by the §7.7 bound match (probe: HC 15, CO 0.2, CO2 9.0, O2 7.5 -> EXHAUST_AIR_LEAK at every
  trim). Under A a probe-leak reading in that band at trim 2.0 now reads `EXHAUST_AIR_LEAK/VALID`, not
  `SAMPLE_INVALID`. The corpus delta (step 5) measures the effect.

### Rules and gates this plan adds

| rule | checked on | runs over | false pass | false fail | changes later steps |
|---|---|---|---|---|---|
| leak band (17.5, 18] + CO+CO2 < 15 | throwaway copy, gaslab suite (294 tests) + 7 probe readings | every gaslab `classify` call with fuel_trim set; v7 corpus 314 cases (step 4) | air-diluted sample with sum <= 17.5 is not trim-split (tradeoff above) | none known: undiluted max 17.25 < 17.5 | yes: corpus outcomes and the gaslab-code register lines of `rule_engine.py` |
| VALID <= 17.5 [A] | same | every `sample_validity` call (gaslab, wired composition) | a lightly diluted sample reads VALID | none known | yes: `sample_validity` in wired outputs; corpus delta |
| NEW test | BASE (red at trim 0.0 / 12.0) and patched copy (green) | gaslab suite | — | — | no |

Rehearsal populations (throwaway copy `C:/4DApp/recheck/T-AUD-555/rh`, `git archive HEAD labs/gaslab harness`;
`cd rh/labs/gaslab && PYTHONDONTWRITEBYTECODE=1 $PY -m pytest -p no:cacheprovider -q`):
- BASE: `294 passed, 3 skipped, 4 deselected`.
- B edits (1-3): `3 failed, 291 passed` — test_validity_gates_match_wiki, test_leak_physical_when_fuel_trim_positive,
  test_wideband_o2_bias_low_co2_window_follows_triangle.
- A edits (1-4): `9 failed, 285 passed` — the three above plus test_collision_routes_to_external_o2,
  test_collision_above_the_band_stays_suspect, test_exhaust_leak_normal_hc_routes_to_exhaust_air_leak,
  test_high_hc_collision_routes_to_rich_misfire_not_exhaust_leak, test_triangle_external_o2_suspect,
  test_sample_validity_o2_suspect_passes_dilution. All are validity/band pins; no chemistry assertion failed.

### Commands after approval and the paths they write

1. Baseline: Verification steps 1-3, 6, 7 (step 2 restores `case_library.html`); then
   `cd apps/wired && PYTHONDONTWRITEBYTECODE=1 timeout -k 10 600 $PY -B v7/run_suite.py > /dev/null 2>&1; ls -t v7/runs | head -1`
   -> writes `apps/wired/v7/runs/<BASE_RUN>/` (gitignored? checked at step 8); record `BASE_RUN:` here.
2. NEW test first; run it (red on BASE). Then edits 1-5; inner loop (`py_compile`, `ruff check`, `ruff --select S`,
   pyright on touched `.py`); gaslab suite. Commit 1 by explicit path.
3. Verification steps 1-5; record counts and every moved case.
4. `resync_register.py --register wiki --base 59f463f5` and `--register gaslab-code --base 59f463f5`, dry run then
   `--apply` -> writes `labs/gaslab/audit_tasks/wikiaudit/candidates.csv`, `apps/wired/audit_tasks/codeaudit/candidates_gaslab.csv`,
   `claims_gaslab.csv`. Expected CHANGED lines: ontology line 23 (P0 value), vocab §10.6 lines 420-421, rule_engine
   lines from `_is_external_o2_suspect_leak` onward (shifted by the added lines). Any other line or a GONE -> hard stop (R5).
   W1438 `value` -> 17.5 in `wikiaudit/claims.csv` via Python `csv`, line ending kept. `facts/facts.py build` ->
   `FACTS.csv`, `FACT_MEMBERS.csv`. Commit 2.
5. Verification steps 6-8; note and RESULT; commit 3.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck + plan (plan stop) | 2026-12-11T23:46:28Z | 2026-12-11T23:53:22Z | 6 | ABSENT |

---

# Redispatch 1 — implement (plan: APPROVED, `corrections/T-AUD-555_plan_correction_1.md`, option A + C2)

## Baseline (First action, redispatch, 2026-12-11T23:56:27Z)

```
git status --porcelain            -> ?? T-AUD-555.blocker.json, ?? T-AUD-555.md (this row's own note files)
git branch --show-current         -> audit-T-AUD-fixes-20261211
git rev-parse --short HEAD        -> 2b674c46          BASE=2b674c46
contracts.py:25                   HC_FACTOR: float = 0.0006 (PT)
gas_lab_ontology.yaml:23          P0 literal
rule_engine.py:84                 P1 literal
GAS_VOCABULARY.md:423             P2 literal (line 421 at plan time; T-AUD-550 96848cfe added 2 lines above §10.6)
```
Correction 1 carries no `### Plan-time digest ###` table, so no digest check applies.

## Readiness challenge (redispatch)

- (a) Starting state matches: branch and P0/P1/P2/PT literals as pinned. HEAD moved 59f463f5 -> 2b674c46 since the
  plan (T-AUD-550 docs/wiki/registers, the plan approval and second review); `git diff --stat 59f463f5 HEAD` lists no
  file under `labs/gaslab/gaslab` or `labs/gaslab/tests`, so the rehearsal still holds. BASE for R4 is 2b674c46 (the
  short sha the First action prints now). YES.
- (b) The two NEW tests are written first and run red on BASE before any production edit (recorded below).
- (c) Independent expected values: Sun MGA lean HC 80/CO 0.15/CO2 13.4/O2 3.6 -> sum 17.15 <= 17.5 (VALID band),
  CO+CO2 13.55 < 15, so the C2 helper matches and validity reads EXTERNAL_O2_SUSPECT with trim set, VALID with trim
  None; Codex 12 % dilution HC 44/CO 0.18/CO2 13.41/O2 2.51 -> sum 16.10, CO+CO2 13.59 -> helper matches, sum <= 17.5,
  validity EXTERNAL_O2_SUSPECT at trim 12.0. Wideband CO2 window max = 17.5 - 5.0 - 0.0 = 12.5.
- (d) No contradiction prevents implementation. One SOFT location finding: C2 says the trim split runs "in
  `classify`", but the split lives in `_definitive_match` (rule_engine.py:281), which `classify` calls. I add the
  sum > `sum_valid_max` condition at that split, and the warning flag in `classify` at line 458 as C2 states.
- (e) Teach-back: move the VALID ceiling to 17.5 (ontology, vocab, `triangle_gate`), key the leak helper on
  16 < sum <= 18 plus CO+CO2 < 15, trim-split only above 17.5, and warn (EXTERNAL_O2_SUSPECT) on a VALID sample the
  helper matches. The decisive check is the NEW tests: the Sun MGA lean reading is not EXHAUST_AIR_LEAK/SAMPLE_INVALID
  and the 12 % dilution keeps its warning, red on BASE and green after, with the three suites green.

### Assumptions worked past (redispatch)

- C2 places the split "in `classify`"; it is in `_definitive_match`. Editing that function's split condition is the
  only way to obey C2; recorded as a SOFT finding in the blocker JSON.
- `_calibrate_o2_bias_low_bounds` keeps its `sum_valid_max` fallback 16.0: the plan does not name the function and
  the ontology key is always present.

## Baseline gates (BASE 2b674c46, before any edit)

- Step 1 gaslab: `294 passed, 3 skipped, 4 deselected`
- Step 2 comlab: `1057 passed, 5 skipped` (case_library.html restored)
- Step 3 wired: `212 passed`
- Step 6: `CLAIMS OK` comlab 745/795, gaslab 188/191, rest 406/447, vinlab 135/135
- Step 7: `OK facts: 2079 facts, 3797 claims; ... CONTRADICTED 5 ...`
- Corpus counts: fault_family 86, fault_code 149, state 7, confidence 111, perception_gap 67, demotion_note_contains 5

BASE_RUN: 20261212_005805

## Red gate (NEW tests on BASE code, before any production edit)

`cd labs/gaslab && pytest -q tests/unit/test_validity_gates.py -k "undiluted or light_air"` -> `3 failed, 1 passed`:
- `test_undiluted_lean_sum_17_is_not_leak_or_invalid[None-VALID]`: validity EXTERNAL_O2_SUSPECT (old 16.0 gate), expected VALID.
- `[0.0-EXTERNAL_O2_SUSPECT]`: chem SAMPLE_INVALID. `[12.0-EXTERNAL_O2_SUSPECT]`: chem EXHAUST_AIR_LEAK.
- `test_light_air_dilution_keeps_external_o2_warning` passes on BASE by design: it guards that the warning survives
  (C2). Under option A without the C2 flag the sum 16.10 reads VALID, so it would fail there.

After edits: the 9 band pins of the rehearsal failed (same list as the plan), then were moved per C1/C3 -> gaslab
`298 passed, 3 skipped, 4 deselected` (294 + 4 NEW parametrised cases).

## Edits (commit 1 2e51bfa5, amended once before any `--apply`)

- ontology `sum_valid_max` 16.0 -> 17.5 (citation inline on the same line).
- vocab §10.6 `normal {15.0, 17.5}`, `external_o2_suspect {17.5, 18.0}`.
- `validity_gates.triangle_gate` `> 16.0` -> `> 17.5`, docstring and comments.
- `rule_engine._is_external_o2_suspect_leak`: `16.0 < sum <= sum_external_o2_max` (ontology, fallback 18.0) and
  `co + co2 < 15.0` (Bridge TSN 17, W1438); HC/CO/O2 conditions kept.
- `rule_engine._definitive_match`: trim split only when the sum is above `sum_valid_max` (ontology, fallback 17.5).
- `rule_engine.classify`: `external_o2_warning` flag set before `validity = sample_validity(reading)`; a VALID
  validity becomes EXTERNAL_O2_SUSPECT once.
- Tests: `test_validity_gates_match_wiki` 16.0 -> 17.5; wideband CO2 window max 11.0 -> 12.5 (derived:
  17.5 - 5.0 - 0.0, C3); three leak-band tests O2 11.5 -> 12.5 (sum 17.7); `test_collision_routes_to_external_o2`
  O2 2.5 -> 3.7 (sum 17.7); `test_triangle_external_o2_suspect` and `test_sample_validity_o2_suspect_passes_dilution`
  O2 2.0 -> 2.7 (sum 17.8); `test_collision_above_the_band_stays_suspect` O2 7.0 -> 7.7; p8_7 normal-HC O2 6.0 -> 6.7,
  high-HC O2 7.0 -> 7.7 (sum 17.7). Every assertion kept. Stale `[14, 16]` comments in touched tests updated.
- `test_validators.py::test_wiki_drift_thresholds_match_vocab`: no change needed (passes with the vocab edit).

Amendment: the first wiki dry run printed `CHANGED C1214 gas_lab_ontology.yaml:23->23 # Undiluted petrol exhaust ...`
and `moved 354`: my separate comment line above `sum_valid_max` made the resync map C1214 onto the comment. Not an
approved line (R5), so no `--apply` ran; I folded the citation onto the `sum_valid_max` line and amended commit 1
(local, unpushed). The second dry run printed only approved lines.

## Corpus (R3)

- BASE_RUN 20261212_005805 and after-runs 20261212_010105 (commit 1 pre-amend) and 20261212_010400 (final HEAD).
- Per-dimension counts, before and after, identical: fault_family 86, fault_code 149, state 7, confidence 111,
  perception_gap 67, demotion_note_contains 5.
- Step 5: no moved case; `compared 314`. Full-verdict JSON diff BASE vs after: 0 of 314. Population check: 311 of
  314 cases carry a fault_family; outcomes FAIL 183, PASS 130, RAN 1.

## Registers (R4, BASE 2b674c46)

Dry runs (after the amendment):
```
CHANGED C1053 docs/GAS_VOCABULARY.md:422->422 normal: { min: 15.0, max: 17.5 }
CHANGED C1054 docs/GAS_VOCABULARY.md:423->423 external_o2_suspect: { min: 17.5, max: 18.0 }
CHANGED C1214 gaslab/data/gas_lab_ontology.yaml:23->23 sum_valid_max: 17.5 ...
RESYNC wiki base=2b674c46 moved 0 changed 3 gone 0 claims re-keyed 3 crosscheck rows 0 (dry run)
CHANGED K0144 labs/gaslab/gaslab/rule_engine.py:84->86 16.0 < volumetric_sum <= sum_max ...
CHANGED K0204 labs/gaslab/gaslab/validity_gates.py:31->32 if volumetric_sum > 17.5: ...
RESYNC gaslab-code base=2b674c46 moved 60 changed 2 gone 0 claims re-keyed 61 crosscheck rows 61 (dry run)
```
Every CHANGED line is an approved edit; no GONE. `--apply` printed the same counts.
Claim values (Python `csv`, LF kept): W1438 16.0 -> 17.5; W1326 15.0 – 16.0 -> 15.0 – 17.5; W1327 16.0 – 18.0 ->
17.5 – 18.0; GK0135 16.0 – 18.0 -> > 16.0 (18.0 is no longer on the line; check_code_claims required it) and its
citation; GK0194 16.0 – 18.0 -> 17.5 – 18.0 and its citation. `facts/facts.py build` wrote FACTS.csv and
FACT_MEMBERS.csv with no diff. Commit 2 51803436.
SOFT findings (record `T-AUD-555.blocker.02.json`): C2's "in classify" split is in `_definitive_match`; the resync
also rewrote `crosscheck_gaslab.csv` (not in Files to touch), kept because step 6 checks its line keys.

## VERIFICATION GATE

| step | result |
|---|---|
| 1 gaslab | `298 passed, 3 skipped, 4 deselected` |
| 2 comlab | `1057 passed, 5 skipped` (case_library.html restored) |
| 3 wired | `212 passed` |
| 4 corpus | counts block printed, identical to base |
| 5 delta | no moved case, `compared 314` |
| 6 claims | four `CLAIMS OK` (comlab 745/795, gaslab 188/191, rest 406/447, vinlab 135/135) |
| 7 facts | `OK facts: 2079 facts, 3797 claims; ...` |
| 8 status | only this row's untracked note files before commit 3 |
| task-end | py_compile OK; ruff and ruff S `All checks passed!`; pyright `0 errors, 0 warnings`; deployed-layout import OK; isolation `violations: 4` |

Verdict: CLEAN. Previous decisive failure absent: the Sun MGA lean reading is no longer SAMPLE_INVALID (trim 0.0) or
EXHAUST_AIR_LEAK (trim 12.0).

## CODE REVIEW

- Scope: `git diff 2b674c46 --stat -- labs/gaslab` lists only plan/C1 files plus the two wikiaudit registers (R4).
  `crosscheck_gaslab.csv` is the one write outside Files to touch (SOFT, above).
- Provenance: every new literal carries a citation (15.0 Bridge TSN 17/W1438; 17.5 and 18.0 fallbacks GAS_WIKI §6.1 /
  vocab §10.6).
- Contracts/boundaries: no new field, no cross-lab import. Anti-orphan: `external_o2_warning` read on the next line.
- Out of scope held: `co_plus_co2_floor`, `sum_valid_min`, collision `triangle_sum_threshold` 16.0, CO bound (C4),
  wiki files untouched. `_calibrate_o2_bias_low_bounds` keeps fallback 16.0 (not a named function).
- Findings: none blocking.

## Time (redispatch)

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck + plan (plan stop) | 2026-12-11T23:46:28Z | 2026-12-11T23:53:22Z | 6 | ABSENT |
| redispatch: implement, verify, registers | 2026-12-11T23:56:27Z | 2026-12-12T00:05:19Z | 8 | ABSENT |
