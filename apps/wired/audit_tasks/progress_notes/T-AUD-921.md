# T-AUD-921 progress note: GASLab specificity metric (T-AUD-673 D3)

Session 1 (plan stop). No repo file is edited except this note. Scratch scripts are in `C:/4DApp/recheck/T-AUD-921/`.

## Baseline

First action (`cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD`):
- At 09:19Z the status showed only T-AUD-922 files (`apps/ui/app.py`, `labs/comlab/comlab/core/lab_pipeline_aggregator.py`,
  `labs/comlab/comlab/schemas/response.py`, `labs/comlab/registry/integration_shim.py`, `?? apps/wired/audit_tasks/progress_notes/T-AUD-922.md`,
  `?? labs/comlab/tests/unit/test_t_aud_922_absent_gas_power_loss.py`). At 09:29Z `git status --porcelain` printed nothing.
- Branch `audit-T-AUD-fixes-20261211`. **BASE = `798e6368`.**
- Preconditions: `checked`, no `MISSING` line.

Verification on BASE:
1. `REPRO D3 chem=LEAN_MIXTURE spec(LEAN_MIXTURE=5334.05<LEAN_MISFIRE=5431.55) abstained=True vs LEAN_MISFIRE (abstained=False)`
2. `359 passed, 1 skipped, 4 deselected in 27.35s`
3. `296 passed in 45.36s`
4. (empty)

## Readiness challenge

- (a) Starting state matches the task: branch `audit-T-AUD-fixes-20261211`, BASE `798e6368`, only parallel-row files were dirty, all four precondition paths exist. The rule engine anchors are where the task says: `rule_engine.py:22` `_specificity`, `:36` `_candidate_rank`, `ranking.py:171` and `:245`.
- (b) The failure is the intended one: probe D3 prints `REPRO … chem=LEAN_MIXTURE` on BASE, so NEW test (a) (`classify` = LEAN_MISFIRE) is red on BASE. The red run of the test file itself happens on redispatch, before the production edit. Writing the test is an edit, and the plan gate stops before the first edit.
- (c) Independent expected values. I computed the median width of each gas over the 30 non-catch-all faults (hc 375, co 0.5, co2 5, o2 0.75, nox 100, λ 0.165) and summed width/median:
  LEAN_MISFIRE 86.0485 < LEAN_MIXTURE 88.3879, so D3 gives LEAN_MISFIRE. This matches classify under the patch (`diff_m2p.py`: `D3 LEAN_MISFIRE`).
- (d) There is one contradiction in the leads, settled by the evidence below: lead (i) with lead (ii) cannot keep TIMING_RETARDED reachable. The plan therefore picks another metric, which R3 allows. Nothing else blocks.
- (e) Teach-back: `_candidate_rank` orders non-catch-all candidates by a per-gas width that each gas's typical (median) fault width normalises, so the ppm gases no longer dominate, and orders catch-all against catch-all in raw-width order. The decisive check is probe D3 → `NOREPRO D3`, with the POA test unchanged and passing, every ChemicalSignature still reachable, and the new test (a) red when the raw sum is restored.

### Assumptions worked past
- A1. The T-AUD-922 files vanished from `git status` between 09:19Z and 09:29Z. I take this to mean the parallel row committed. They are not mine, so I take no action.
- A2. R1 (a) says "a formula over the ontology envelopes". I read "envelopes" as the ontology signature boxes, so a scale that the boxes themselves give (the median width per gas) qualifies, not only the global min-max span.

## Survey: lead (i) is a dead end (a named dead end)

Lead (i): global-span normalisation for non-catch-alls, raw order for catch-all against catch-all. Measured with `recheck/T-AUD-921/t921_patch.py` (pytest plugin, monkeypatches `_candidate_rank`):
- D3: LEAN_MISFIRE 3.0720 < LEAN_MIXTURE 3.2239 → LEAN_MISFIRE. POA: raw → POA_SIGNATURE. TR reading (hc50 co0.2 co2 14 o2 0.2 nox20): FLAT_CAMSHAFT 0.2474 < TR 0.3283 → FLAT_CAMSHAFT.
- GASLab suite: `2 failed, 357 passed, 1 skipped, 4 deselected`: `test_rule_engine_reachability.py::test_all_chemical_signature_values_reachable` and `test_validators.py::test_chemical_signature_30_values_emit` (TIMING_RETARDED is never emitted).
- Lead (ii) cannot rescue it, for a structural reason. TR's only region outside FLAT_CAMSHAFT is co2 in [11, 13), because the boxes are identical except co2 (11-16 against 13-16) and nox (0-50 ⊂ 0-100). The bounds are inclusive (`rule_engine.py:128`). In that region co ≤ 0.5 and o2 ≤ 0.5, so co+co2+o2 < 14.0, and `validity_gates.py:28` makes the sample INVALID → `SAMPLE_INVALID`. An exhaustive search confirms it: `recheck/T-AUD-921/tr_search.py`, 1125 readings with hc {0,50,100}, co {0..0.5}, co2 {11..12.9}, o2 {0..0.5}, nox {0,20,50} gave 0 TIMING_RETARDED. A grid addition therefore cannot make TR reachable under lead (i). Deferring TR is forbidden (R2).

Other metrics scored and rejected:
- Copeland per-gas vote among the survivors (`t921_alt.py`, `T921_METRIC=copeland`): D3 ✓, POA ✓, TR ✓, 57+96 readings change. Rejected: the key depends on the candidate set, so `_candidate_rank(name, faults)` needs a new argument (ranking.py `:245` and test_t_aud_723 call it with two), and `test_catch_all_ranked_after_specific_fault` fails (`1 failed, 358 passed`).
- Median normalisation for all candidates, catch-alls included (`median_all`): flips POA (POA 176.35 > IO 175.85), and 420 readings go POA → INCOMPLETE_OXIDATION. Rejected (R2).
- Median for non-catch-alls with raw width for catch-alls (`median`): metric correct, but `test_t_aud_723_bdd_orphans.py::test_catch_all_ranked_after_specific_fault` fails, because its line 121 compares the catch-all key with the specific key, and the raw 5416.5 is not below 97.9. That test file is not in Files to touch. Rejected in favour of M2p below, which uses the same order on a common scale.
- Volume (product of widths): D3 picks LEAN_MIXTURE (LEAN_MISFIRE's co width is twice as large). Rejected by hand arithmetic, not run.

## Plan

### (a) The metric (M2p)
Let F be the ontology faults, K = (hc, co, co2, o2, nox, lambda), and w_g(n) = max - min of fault n's signature on gas g.
Let m_g = median of w_g(x) over the non-catch-all faults x in F (`signature_type != "catch_all"`; today 30 of 34).
- non-catch-all n: `spec(n) = Σ_g w_g(n) / m_g`
- catch-all n: `spec(n) = |K| · Σ_g w_g(n) / Σ_g m_g` (the pooled form on the same scale: it orders catch-alls exactly as the raw sum does, as lead (i) asks)
- `_candidate_rank(n) = (is_catch_all(n), spec(n))`. The return type stays `tuple[bool, float]`, and catch-alls still sort last (first key unchanged).
- Guard: if m_g is 0 (no such ontology today), use 1.0 for that gas, so the division cannot fail. If there is no non-catch-all fault, `statistics.median` raises `StatisticsError`. That cannot happen with the shipped ontology, and every classify path needs one.

Code shape in `rule_engine.py` (the metric only):
- `_typical_widths(faults: dict) -> dict[str, float]` (new; read by `_ranking_specificity`).
- `_ranking_specificity(name: str, faults: dict) -> float` (new; read by `_candidate_rank` and by the new test).
- `_candidate_rank` calls `_ranking_specificity` instead of `_specificity`. Its docstring cites T-AUD-673 D3 / T-AUD-921.
- `_specificity` stays unchanged (raw sum). It still feeds `ranking.py:171` and the probe's `spec_*` print. Its docstring line "Used as a tie-breaker…" moves to the new function. No memo: the medians are recomputed per call (34 × 6 values). Faults is a mutable dict, so a memo would go stale (skill § Memos).

Choice: I keep `_specificity` raw and add a new function. I reject changing `_specificity` itself: `ranking._raw_score` adds `1/specificity` to `channels/6`. Today that term is below 0.012. On the M2p scale (3.8 to 306) it would reach 0.26 and reorder `rank_candidates` and `classify_top3` confidences. That is a change in behaviour this row does not ask for.

### (b) Scores on the three survey cases (classify, probe DNA, STABILIZED_IDLE; `diff_m2p.py`)
| case | candidates after differentiators: spec (M2p) | winner (today → M2p) |
|---|---|---|
| D3 hc250 co0.05 co2 11 o2 5 nox100 | LEAN_MIXTURE 88.3879, LEAN_MISFIRE 86.0485 | LEAN_MIXTURE → **LEAN_MISFIRE** |
| POA test reading + reading_high | POA_SIGNATURE 306.0166, INCOMPLETE_OXIDATION 309.7307 (both catch-all; raw 24553.5 / 24851.5) | POA_SIGNATURE → **POA_SIGNATURE** |
| TR hc50 co0.2 co2 14 o2 0.2 nox20 | TIMING_RETARDED 3.7970, FLAT_CAMSHAFT 3.8970, WORN_ENGINE 4.9503 | TIMING_RETARDED → **TIMING_RETARDED** |

The margins are thin: TR beats FC by 0.100 (2.6 %), and MISFIRE beats MIXTURE by 2.34 (2.6 %). The new tests pin both.

### (c) Tests and reachability readings whose outcome changes
- GASLab suite under M2p (plugin `t921_m2p.py`, `cd labs/gaslab && PYTHONPATH=C:/4DApp/recheck/T-AUD-921 … pytest -p no:cacheprovider -p t921_m2p -q`): `359 passed, 1 skipped, 4 deselected`. **No existing GASLab test changes outcome.** `test_catch_all_ranked_after_specific_fault` keeps passing (EVAP 67.5072 < INCOMPLETE_COMBUSTION 97.9455).
- Wired suite under M2p: `296 passed`. Probe D3 under M2p (`probe_m2p.py`, runpy after the patch): `NOREPRO D3`.
- Reachability population (`diff_m2p.py`: the `_probe_grid()` plus the `_fault_midpoint_readings()` plus the 5 extra probes, × 4 DNA variants = 30388 classify calls): **192 calls change, 48 distinct readings, all grid points, no fault midpoint**. Each changes on all 4 DNA variants. Seen-value set unchanged (old − new = ∅, new − old = ∅).
  By transition: LEAN_MIXTURE → LEAN_MISFIRE 24 readings; RICH_MISFIRE → INCOMPLETE_COMBUSTION 9; FLAT_CAMSHAFT → WORN_PISTON_RINGS 9; O2_SENSOR_BIASED_LOW → WORN_ENGINE 6. First ten (hc, co, co2, o2, nox):
  1. (50, 1.0, 14.0, 0.3, 0) O2_SENSOR_BIASED_LOW → WORN_ENGINE
  2. (50, 1.0, 14.0, 0.3, 50) O2_SENSOR_BIASED_LOW → WORN_ENGINE
  3. (50, 1.0, 14.0, 0.3, 100) O2_SENSOR_BIASED_LOW → WORN_ENGINE
  4. (100, 0.0, 16.0, 0.0, 100) FLAT_CAMSHAFT → WORN_PISTON_RINGS
  5. (100, 0.0, 16.0, 0.3, 100) FLAT_CAMSHAFT → WORN_PISTON_RINGS
  6. (100, 0.0, 16.0, 0.5, 100) FLAT_CAMSHAFT → WORN_PISTON_RINGS
  7. (100, 0.1, 16.0, 0.0, 100) FLAT_CAMSHAFT → WORN_PISTON_RINGS
  8. (100, 0.1, 16.0, 0.3, 100) FLAT_CAMSHAFT → WORN_PISTON_RINGS
  9. (100, 0.1, 16.0, 0.5, 100) FLAT_CAMSHAFT → WORN_PISTON_RINGS
  10. (100, 0.5, 16.0, 0.0, 100) FLAT_CAMSHAFT → WORN_PISTON_RINGS
  Example of the other two: (1000, 2.0, 10.0, 2.0, 0) RICH_MISFIRE → INCOMPLETE_COMBUSTION (o2 = 2.0 sits on the collision rule's `O2 > 2 %` edge, so specificity decides); (200, 0.0, 10.0, 5.0, 0) LEAN_MIXTURE → LEAN_MISFIRE. Full list: `C:/4DApp/recheck/T-AUD-921/m2p_changed.txt`.
- **R3 (ii) grid addition: not needed.** TIMING_RETARDED is reached at existing grid points (first: (0, 0.0, 14.0, 0.0, 0)), so `test_rule_engine_reachability.py` is not modified.

### (d) Effect on `gaslab/ranking.py`
None, and it is not modified. `:171` reads `_specificity`, which stays raw. `:245` pre-sorts by `_candidate_rank`, but `_sort_key` (`:196-206`) is a total order that ends on `signature.value`, so the pre-sort cannot change the result. Measured: `rank_diff.py` compared 5104 `rank_candidates` outputs (every third grid reading plus midpoints, × 2 DNA), with 0 differences.
Residual risk, recorded for Cowork: on the D3 reading `rank_candidates` still lists LEAN_MIXTURE first (both 0.83352, raw inverse breaks the tie). `classify` will say LEAN_MISFIRE. No production consumer calls `gaslab.ranking.rank_candidates` / `classify_top3` outside `labs/gaslab` (grep over `apps` and `labs`, non-test). Aligning it would need its own row.

### NEW test file `labs/gaslab/tests/unit/test_t_aud_673_d3_specificity.py`
Probe DNA (EURO_4, PORT_INJECTION, NA, catalyst), STABILIZED_IDLE, `load_ontology()`.
- (a) `test_d3_lean_misfire_beats_lean_mixture`: D3 reading → `ChemicalSignature.LEAN_MISFIRE`.
- (b) `test_poa_reading_keeps_poa_signature`: the POA test's reading + reading_high → `POA_SIGNATURE`.
- (c) `test_timing_retarded_reading_keeps_timing_retarded`: hc50 co0.2 co2 14 o2 0.2 nox20 → `TIMING_RETARDED`.

### Commands and the paths they write (redispatch)
1. Write the test file. Run it on BASE code: expect (a) FAILED with `LEAN_MIXTURE`, (b) and (c) pass. Record the failure line. Writes: the test file.
2. Edit `rule_engine.py` (the metric only). Run the inner loop: `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, pyright on both files. Writes nothing.
3. Mutant (raw-width sum restored), with no repo write: the pytest plugin `C:/4DApp/recheck/T-AUD-921/t921_mutant.py` sets `rule_engine._candidate_rank` to `(is_catch_all, _specificity(...))`. Run `cd labs/gaslab && PYTHONPATH=C:/4DApp/recheck/T-AUD-921 PYTHONDONTWRITEBYTECODE=1 $PY -m pytest -p no:cacheprovider -p t921_mutant -q tests/unit/test_t_aud_673_d3_specificity.py` and expect (a) to fail. Writes: the plugin under `recheck/` only.
4. Verification steps 1-4, with the task's exact commands. Writes nothing (`PYTHONDONTWRITEBYTECODE`, no cacheprovider).
5. Commit 1: `git add labs/gaslab/gaslab/rule_engine.py labs/gaslab/tests/unit/test_t_aud_673_d3_specificity.py`, then the commit on its own. Commit 2: the note and `results/RESULT_T-AUD-921.md`.

### Gates the plan adds: population, false pass, false fail
- New test (a). Checked on: the D3 reading, BASE (red via probe evidence) and M2p (green via the harness). Runs over: that one reading (`pytest tests/unit/test_t_aud_673_d3_specificity.py`). False pass: LEAN_MISFIRE through another path (a grammar rule or a differentiator) while the metric is still raw. The mutant step rules this out. False fail: an ontology width edit that moves a median and closes the 2.6 % margin. That is a real regression signal, not noise.
- New tests (b) and (c). Checked on: their readings under BASE and M2p (both green). False pass for (b): POA wins for a reason other than the catch-all branch (only POA/IO survive, so the branch is exercised). False fail for (c): a median shift that closes the 0.100 TR/FC margin. That signals a real reachability loss.
- The changed classify outputs (48 grid readings) feed the reachability tests. That is the only step that changes what later steps run against, and the measured seen-set is unchanged.

Stopping here for plan review (plan gate). No blocker JSON (plan stop).

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| plan (session 1) | 2026-12-15T09:19:28Z | 2026-12-15T09:31:28Z | 12.0 | ABSENT |

# Session 2 (redispatch, plan APPROVED with correction 01)

Clock at start: 2026-12-15T09:34:58Z.

## Baseline (session 2)

- First action: `git status --porcelain` printed only `?? apps/wired/audit_tasks/progress_notes/T-AUD-921.md` (this note). Branch `audit-T-AUD-fixes-20261211`. **BASE = `ab828f4e`** (HEAD moved from `798e6368` by 17 Cowork and parallel-row commits). `git diff --stat 798e6368 HEAD -- labs/gaslab audit/logic_20261213/probes/T-AUD-673` is empty, so the plan's measurements still hold.
- Preconditions: `checked`, no `MISSING` line.
- Correction 01 has no `### Plan-time digest ###` table, so there is no digest to recompute.
- Verification on BASE `ab828f4e`:
  1. `REPRO D3 chem=LEAN_MIXTURE spec(LEAN_MIXTURE=5334.05<LEAN_MISFIRE=5431.55) abstained=True vs LEAN_MISFIRE (abstained=False)`
  2. `359 passed, 1 skipped, 4 deselected in 21.55s`
  3. `296 passed in 36.62s`
  4. `?? apps/wired/audit_tasks/progress_notes/T-AUD-921.md`

## Readiness challenge (session 2)

- (a) Starting state matches: branch `audit-T-AUD-fixes-20261211`, BASE `ab828f4e`, no GASLab or probe change since the plan's base, and the anchors `rule_engine.py:22` / `:36` are in place.
- (b) Test fails for the intended reason: probe D3 is `REPRO … chem=LEAN_MIXTURE` on BASE. The new test (a) is run red on BASE before the production edit (below).
- (c) Independent expected values (one-liner over `load_ontology()`, 34 faults, 30 non-catch-all): medians hc 375, co 0.5, co2 5, o2 0.75, nox 100, lambda 0.165. M2p: LEAN_MISFIRE 86.0485 < LEAN_MIXTURE 88.3879; TIMING_RETARDED 3.7970 < FLAT_CAMSHAFT 3.8970; POA_SIGNATURE and INCOMPLETE_OXIDATION are catch-alls (raw 24553.5 < 24851.5). These are equal to the plan's values.
- (d) One contradiction, SOFT (see Assumptions worked past, A3, and `T-AUD-921.blocker.json`): C2 (raw sum for catch-alls) fails an existing test outside Files to touch. I implement the plan's pooled form, which gives the same order. Nothing else blocks.
- (e) Teach-back: `_candidate_rank` keeps catch-alls last, and orders specific faults by the sum of each gas's width over that gas's median non-catch-all width, so LEAN_MISFIRE beats LEAN_MIXTURE on D3. The decisive check is probe D3 → `NOREPRO D3`, with the GASLab suite green plus 3 new tests, and new test (a) red when the raw-width sum is restored.

### Assumptions worked past (session 2)
- A3 (SOFT, CONTRADICTION). Correction 01 C2 says that a catch-all `_ranking_specificity` returns `_specificity(name, faults)`. Under that variant (plugin `C:/4DApp/recheck/T-AUD-921/t921_c2.py`) the GASLab suite gives `1 failed, 358 passed, 1 skipped, 4 deselected`: `test_t_aud_723_bdd_orphans.py::test_catch_all_ranked_after_specific_fault`, `assert 5416.5 < 97.94545454545454` (line 121 compares the second key of a catch-all with that of a specific fault). That file is not in Files to touch, and R5 makes a changed outcome a stop. The plan already rejected this variant for that reason. The plan review that proposed C2 marked it "optional". It assumed that catch-alls are only compared with each other, but that test compares the keys directly. **Chosen interpretation:** keep the plan's pooled form `|K| · Σ w / Σ m` for catch-alls. It is the raw sum times a positive constant, so the catch-all order is exactly C2's order. C1, C3 and C4 are applied as written. To get C2 literally, Cowork changes one return line and edits test_t_aud_723 line 121 in a separate row.
- A4. C1 says that a zero median "raises `ValueError` naming the gas". If no non-catch-all fault exists, `statistics.median` raises `StatisticsError` (a `ValueError` subclass). I leave it as it is, because that state cannot occur with the shipped ontology.
- A5. During the session Cowork committed `7e03a3c9` "plan correction 01 amended (C2 withdrawn, B86)": "Keep the plan's pooled catch-all form." That agrees with A3, so the implementation follows the amended correction. Commits `7c923d25`..`6e3dc270` touch no file under `labs/gaslab` or `audit/logic_20261213/probes` (`git diff --stat ab828f4e 6e3dc270 -- labs/gaslab audit/logic_20261213/probes` is empty).

## Implementation (session 2)

- Red gate (new test file on BASE code): `FAILED tests/unit/test_t_aud_673_d3_specificity.py::test_d3_lean_misfire_beats_lean_mixture` with `+ LEAN_MIXTURE` / `- LEAN_MISFIRE`; `1 failed, 2 passed in 0.71s`. (b) and (c) pass on BASE, as the plan says.
- `rule_engine.py`: new `_typical_widths(faults)` (median width per gas over the non-catch-all faults; `ValueError` naming the gas when a median is 0, per C1), and new `_ranking_specificity(name, faults)` (M2p, with the pooled catch-all form; the medians are in its docstring, per C3). `_candidate_rank` reads it, and reads the existing `gaslab.audits._is_catch_all` for the first key. `_specificity` is unchanged except for its docstring, and still feeds `ranking.py:171` and the probe.
- Mutant (raw-width sum restored, plugin `C:/4DApp/recheck/T-AUD-921/t921_mutant.py`, no repo write): `FAILED …::test_d3_lean_misfire_beats_lean_mixture`, `1 failed, 2 passed`.
- Not modified (per the plan): `ranking.py` and `test_rule_engine_reachability.py`. The reachability tests pass under the full suite.

## VERIFICATION GATE

| # | gate | result |
|---|---|---|
| V1 | probe D3 | `NOREPRO D3` (base: `REPRO D3 chem=LEAN_MIXTURE …`) |
| V2 | GASLab suite | `362 passed, 1 skipped, 4 deselected in 34.43s` (base 359 + 3 new; no failed or error) |
| V3 | wired suite | `296 passed in 31.14s` (base 296) |
| V4 | `git status --porcelain` after commit 1 | only this row's note, blocker record and (later) RESULT. They go into commit 2 |
| G1 | py_compile, `py -m ruff check`, `py -m ruff check --select S` | compiled; `All checks passed!` (rule_engine.py). Test file S101 ×3 on pytest `assert`, the same as its sibling `test_t_aud_673_d14_catch_all_last.py` (2 × S101) |
| G2 | pyright 1.1.410 on both files | `0 errors, 0 warnings, 0 informations` |
| G3 | deployed-layout import | `import ok` |
| G7 | `audit/tools/isolation.py` | `violations: 0` |
| G8 | anti-orphan | `_typical_widths` is read by `_ranking_specificity`, and `_ranking_specificity` by `_candidate_rank` (rule_engine.py) |
| G5 | `bash audit/tools/baseline.sh` | NOT RUN: the task's Verification names the scoped suites, and the only touched lab is GASLab (V2) plus its consumer (V3) |

Verdict: CLEAN.

## CODE REVIEW

- Scope: the diff touches only `rule_engine.py` (the metric) and the new test. No ontology, probe, ranking or reachability change.
- Contracts: `_candidate_rank` still returns `tuple[bool, float]`, and catch-alls still sort last. `ranking.py:245` pre-sort is overridden by the total order `_sort_key`. The plan measured 0 differences in 5104 outputs.
- Provenance: no new literal at a boundary. The medians come from the ontology at call time, and the docstring records the shipped values.
- Memo: none. The medians are recomputed per call (34 × 6 values), because `faults` is a mutable dict.
- Finding fixed during the session: my first draft defined a second `_is_catch_all(name, faults)`. It shadowed the name of `gaslab.audits._is_catch_all(entry)`, so I replaced it with an import of the existing helper (audits imports no rule_engine module, so there is no cycle).
- Residuals for Cowork (C4, not changed here): the six `O2_SENSOR_BIASED_LOW → WORN_ENGINE` grid readings flip on a band edge (T-AUD-929). `rank_candidates` still lists LEAN_MIXTURE first on D3 (T-AUD-930).

Verdict: CLEAN.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implementation (session 2) | 2026-12-15T09:34:58Z | 2026-12-15T09:43:09Z | 8.2 | ABSENT |
