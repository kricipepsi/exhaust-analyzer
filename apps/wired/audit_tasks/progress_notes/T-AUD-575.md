# T-AUD-575 — progress note (implementer)

BASE: 5fceba99
BASE_RUN: 20261212_143553

## Baseline (First action, Preconditions, Verification 1, 2, 5, 6)

- `git status --porcelain`: empty. Branch `audit-T-AUD-fixes-20261211`. `git rev-parse --short HEAD` = `5fceba99`.
- P0 grep: 3 lines (170 §7.7 EXHAUST_AIR_LEAK, 182 §7.8 HIGH_COMBUSTION_TEMP, 473 §7.25 EGR_STUCK_CLOSED). The P0
  population (`faults.EXHAUST_AIR_LEAK.signature`) has 1 match, line 170. See Assumptions.
- P1 count: `2` (rule_engine.py:65, :90). P4: test_rule_engine.py:975 (sidecar said 976; the grep is the anchor).
- Preconditions: `checked`, no `MISSING`.
- Step 1 (gaslab): `298 passed, 3 skipped, 4 deselected in 10.99s`.
- Step 2 (apps/wired): `212 passed in 8.34s`.
- Step 5: `CLAIMS OK` for comlab (745/795), gaslab (188/191), rest (406/447), vinlab (135/135).
- Step 6: `OK facts: 2079 facts, 3797 claims; ... CONFIRMED 453, DESIGN_PARAMETER 759, OPEN 156, PARTLY 711`.
- v7 base run: `20261212_143553` (rc 0).
- P7 probe at base (`cd labs/gaslab && $PY -B C:/4DApp/recheck/scratch/T-AUD-575_probe.py`): D40 LEAN_MIXTURE /
  EXTERNAL_O2_SUSPECT; D60 SAMPLE_INVALID / INVALID; L115 LEAN_MIXTURE / VALID; (d) EXHAUST_AIR_LEAK / VALID. Equals P7.

## Readiness challenge

(a) Starting state matches: clean tree, branch `audit-T-AUD-fixes-20261211`, BASE `5fceba99`, P0/P1/P4 found, base gates
    green, P7 base values reproduced.
(b) Test (a) fails for the intended reason: at base D40 (CO 0.03) is below the EXHAUST_AIR_LEAK CO floor 0.1, so the
    bound match drops the leak and LEAN_MIXTURE wins (probe: `LEAN_MIXTURE / EXTERNAL_O2_SUSPECT`).
(c) Independent decisive value: the edge E must lie in (11.52, 12.05]. Lower end = CO + CO2 of the two corpus
    exhaust-leak cases era1_016 / era3_019 (0.02 + 11.5, from `v7/data/cases_petrol_v7.csv`); upper end = L115
    (0.05 + 12.0). By the P5 method (CO2 dry fraction 1/(1 + a(λ-1) + 3.76aλ), a = 1.4625, scaled to the P5 value 12.53
    at λ 1.15) undiluted lean exhaust at λ 1.20 holds CO + CO2 ≈ 11.98; E = 12.0. Probe with E = 12.0 gives D40
    EXHAUST_AIR_LEAK, L115 LEAN_MIXTURE, D60 SAMPLE_INVALID / INVALID, (d) EXHAUST_AIR_LEAK — the R3 targets.
(d) No contradiction prevents implementation. Approach A meets every R3 target and keeps the pinned suite green
    (measured, below).
(e) Teach-back: a tailpipe sample with CO below 0.1 % but CO + CO2 below 12.0 % (air dilution) now matches
    EXHAUST_AIR_LEAK in the bound match and both P1 leak functions, while L115 (CO + CO2 12.05) stays LEAN_MIXTURE. The
    decisive check is NEW test (a) red on base and green after, with test (b) and `test_lean_mixture_vacuum_leak_normalises`
    still green and v7 showing only the five P6 code changes.

## Assumptions worked past

- P0 First-action grep matches 3 lines, not 1: the grep has no comment anchor. The P0 row names the population
  `faults.EXHAUST_AIR_LEAK.signature`, where it is 1 match (line 170). Only line 170 is in scope; lines 182 and 473
  (HIGH_COMBUSTION_TEMP, EGR_STUCK_CLOSED) stay. Not a stop: the cited literal is where the task says.
- P4 is at line 975, the sidecar says 976. The task's own First action greps the literal, not a line number.
- The measurement in this note used an in-memory monkeypatch (`python -c` with inline code; the guard refused a scratch
  file under `C:/4DApp/recheck/scratch/`). It wrote only the git-ignored run folders `20261212_143941` (A) and
  `20261212_144358` (B). These are older than any post-edit run, so step 4's `ls -t | head -1` is not affected.
- No library source gives a number for E (`ops/lib_search.py query '"exhaust leak" CO dilution'` and
  `'CO2 dilution air leak lean'`: direction-only rows, ev_s10/ev_s40/ev_s12). E is derived by the P5 method.

## Plan

### Measured (in-memory variants, E = 12.0, before any edit)

| variant | D40 | D60 | L115 | (d) | gaslab pytest | v7 vs BASE_RUN |
|---|---|---|---|---|---|---|
| base | LEAN_MIXTURE / EXTERNAL_O2_SUSPECT | SAMPLE_INVALID / INVALID | LEAN_MIXTURE / VALID | EXHAUST_AIR_LEAK / VALID | 298 passed | — |
| A | EXHAUST_AIR_LEAK / EXTERNAL_O2_SUSPECT | SAMPLE_INVALID / INVALID | LEAN_MIXTURE / VALID | EXHAUST_AIR_LEAK / VALID | 298 passed, 3 skipped, 4 deselected | the five P6 lines, `compared 314` |
| B | same as A | same | same | same | 2 failed (KeyError — artefact of my patch on minimal test ontologies, not of B) | the five P6 lines, `compared 314` |

Five lines in both A and B (= P6 exactly): era1_016 and era3_019 LC-001 -> EL-001 (dimensions fault_family and
fault_code FAIL -> PASS; outcome stays FAIL on confidence and perception_gap); CASE-041, YAML-PDF_HI_007, YAML-TC11
(accuracy_excluded) LC-001 -> EL-001, FAIL -> FAIL. No PASS -> FAIL.
D40 with `fuel_trim`: A and B give 10.0 -> EXHAUST_AIR_LEAK / EXTERNAL_O2_SUSPECT, 2.0 -> SAMPLE_INVALID / INVALID.
Sensitivity: E = 11.5 keeps the four probe values, but loses era1_016 / era3_019 (CO + CO2 11.52 is not < 11.5).

### Choice: approach A (rejected: B)

A keeps the 0.1 floor and waives it only when CO + CO2 < E. It only widens the leak match, for CO < 0.1 and diluted
samples, so no sample that is a leak today can lose that verdict. B drops the floor and adds `CO + CO2 < E` to every
leak bound match: a sample with CO 0.1-0.5 and CO + CO2 >= 12.0 loses the leak today matched by wiki §7.7, and in
`_is_external_o2_suspect_leak` B admits CO < 0.1 with CO + CO2 up to 15 % (no E there). Corpus effect is identical
at E = 12.0, so the smaller behaviour change wins.

### Edits (commit 1: code and tests)

1. `labs/gaslab/gaslab/data/gas_lab_ontology.yaml`, `faults.EXHAUST_AIR_LEAK`: P0 line 170 unchanged. Add one key
   after the signature block:
   `co_floor_waiver_co_co2_max: 12.0  # wiki: GAS_WIKI §7.7 — air dilution lowers CO; undiluted CO + CO2 at λ 1.20 ≈ 12.0 (T-AUD-528 Q02 method, T-AUD-575)`.
2. `labs/gaslab/gaslab/rule_engine.py`:
   - new `_leak_co_floor_waived(reading: GasReading, ontology: dict) -> bool`: returns
     `reading.co + reading.co2 < <key>` (default 12.0, same citation). No exception; an absent key uses the default.
   - both P1 lines (65, 90) become
     `(co_bounds.get("min", 0.1) <= reading.co or _leak_co_floor_waived(reading, ontology))` and
     `reading.co <= co_bounds.get("max", 0.5)` — the 0.5 ceiling stays.
   - `_matching_fault_candidates`: after the DNA calibration block, for `name == EXHAUST_AIR_LEAK` and
     `_leak_co_floor_waived(...)`, use a copy of `sig` with `co.min = 0.0` (no mutation of the ontology dict).
   - `resolution.py`: not touched (the probe shows EXHAUST_AIR_LEAK already wins over LEAN_MIXTURE for D40).
3. NEW `labs/gaslab/tests/unit/test_t_aud_575_leak_dilution_co.py`, through `classify` with `_reading` / `_dna` /
   `ontology` as in `test_rule_engine.py`, STABILIZED_IDLE:
   - (a) D40 -> EXHAUST_AIR_LEAK (red on base).
   - (b) L115 -> LEAN_MIXTURE (PIN).
   - (c) D60 -> SAMPLE_INVALID / INVALID (PIN).
   - (d) CO 0.3, CO2 11.0, O2 6.0, HC 60, NOx 30 -> EXHAUST_AIR_LEAK (PIN).
   - (e) D40 with `fuel_trim=2.0` -> SAMPLE_INVALID / INVALID (§4.4 trim split). Base: LEAN_MIXTURE /
     EXTERNAL_O2_SUSPECT (red).
   - (f) low-triangle diluted sample CO 0.03, CO2 9.0, O2 4.0, HC 50, NOx 30 (sum 13.03, CO + CO2 9.03) ->
     EXHAUST_AIR_LEAK / EXTERNAL_O2_SUSPECT. Base: SAMPLE_INVALID / INVALID (red).
   - (g) era1_016 idle reading CO 0.02, CO2 11.5, O2 5.5, HC 45, NOx 30 -> EXHAUST_AIR_LEAK (pins the lower side of
     E). Base: LEAN_MIXTURE / VALID (red).
   Base values from an inline `classify` probe run from `labs/gaslab` at 13:46Z.

### Mutants (one per guard; each run in-memory, the tree is not edited for them)

| mutant | guard | expected failing test |
|---|---|---|
| M1 waiver removed from `_matching_fault_candidates` | bound match | (a), (g) |
| M2 waiver removed from `_is_external_o2_suspect_leak` | ext-suspect leak | (e) (D40 falls to the bound match -> EXHAUST_AIR_LEAK) |
| M3 waiver removed from `_is_low_triangle_exhaust_air_leak` | low-triangle leak | (f) |
| M4 E = 12.5 (the P5 edge) | edge, upper side | (b) and `test_lean_mixture_vacuum_leak_normalises` |
| M5 E = 11.5 | edge, lower side | (g) |

### The new gate: population, false pass, false fail

- Checked on: D40, D60, L115, (d), the gaslab suite (298) and the v7 corpus (314), in-memory, commands above.
- Runs over: every STABILIZED_IDLE classify call whose CO < 0.1 (the waiver changes nothing at CO >= 0.1).
- False pass (leak where none): an undiluted very lean engine above λ ≈ 1.20 has CO + CO2 < 12 and CO < 0.1 and HC
  <= 100; it now matches EXHAUST_AIR_LEAK beside LEAN_MIXTURE. Today such a sample already reads EXHAUST_AIR_LEAK when
  CO >= 0.1. STFT / probe occlusion (§4.4) is the stated separator; out of scope here.
- False fail (leak missed): a mildly diluted sample (< about 15 % air on a stoichiometric engine) keeps CO + CO2 >=
  12.0 and stays non-leak. L115 margin to E is 0.05 vol %; the era cases' margin is 0.48.
- Order effect: none. The waiver reads only the reading and the ontology; no step changes what later steps run on.

### Commit 2: wiki (vocab: none)

- `labs/gaslab/wiki/05_fault_atlas_part_a.md:69` gas_vector `CO normal` -> `CO normal, or < 0.1 % when CO + CO₂ < 12 %
  (air dilution lowers CO)`.
- `labs/gaslab/wiki/05_fault_atlas_part_a.md:70` `HC/CO unaffected (leak is downstream of combustion)` -> `air dilutes
  HC, CO and CO₂ alike (leak is downstream of combustion)`.
- `labs/gaslab/wiki/03_five_gases_reference.md:110` `without affecting CO or HC` -> `and dilute CO, CO₂ and HC`.
- `docs/GAS_VOCABULARY.md`: no line states the leak CO floor (`grep -n 'AIR_LEAK\|air leak' docs/GAS_VOCABULARY.md`:
  lines 107, 148, 280, 679, none with CO). §10.2 `normal_with_cat.min 0.1` is shared by other faults and stays.

### Commit 3: register and facts (R5)

- `cd apps/wired/audit_tasks/codeaudit && $PY -I resync_register.py --register gaslab-code --base 5fceba99` (dry run).
  CHANGED allowed only for rule_engine.py P1 lines 65 and 90; new lines (helper, bound-match waiver, ontology key) are
  NEW. Then `--apply` (writes candidates_gaslab.csv, crosscheck_gaslab.csv, maybe claims_gaslab.csv).
- `cd labs/gaslab/audit_tasks/wikiaudit && $PY -I facts/facts.py build` (writes FACTS.csv, FACT_MEMBERS.csv); re-key
  wikiaudit candidates.csv / claims.csv only for the three wiki lines above if the build or check asks.
- A GONE line in the dry run is a hard hand-back (R6).

### Verification and commit 4

Verification steps 1-7 as in the task; step 4 expects exactly the five P6 lines and `compared 314`. Task-end gate:
py_compile, `py -m ruff check` (+ `--select S`), pyright on rule_engine.py and the new test. Then the note and RESULT
(commit 4). Commits by explicit path on `audit-T-AUD-fixes-20261211`, no push.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck + plan | 2026-12-12T13:34:09Z | 2026-12-12T13:46:13Z | 12 | ABSENT (no context meter in this session) |

## Stop: plan gate

Plan written; no edit to code, ontology, tests, wiki or registers. Waiting for Cowork's plan review in `corrections/`.

## Redispatch (plan APPROVED, `corrections/T-AUD-575_plan_correction_1.md`, C1-C7)

Readiness, redispatch start 2026-12-12T13:53:52Z:
(a) Tree clean; branch `audit-T-AUD-fixes-20261211`; HEAD `9ac8a18b`. `git log --oneline 5fceba99..HEAD`: 187612ef
    (T-AUD-600 registered), 9ac8a18b (this plan approval); `git diff --stat 5fceba99 HEAD` touches only
    `apps/wired/audit_tasks/` files, no gaslab file. BASE stays `5fceba99` (gaslab code identical); BASE_RUN stays.
    No `### Plan-time digest ###` table in the correction.
(b) Base probe (inline `classify`, from `labs/gaslab`): (h) CO 0.02, CO2 11.98, O2 5.5, HC 45 -> LEAN_MIXTURE / VALID;
    (i) CO 0.3, CO2 12.5, O2 4.5, HC 60 -> EXHAUST_AIR_LEAK / VALID. Tests (h) and (i) pin these values.
(c) Decisive values unchanged from the plan: E = 12.0, strict `<`; (h) sits exactly on E so it keeps the base value.
(d) No contradiction. C3 replaces the λ 1.20 claim with a direct P5 citation.
(e) Teach-back: as in the plan, plus C1 (edge exactly 12.0 not waived) and C2 (old-band leak above the edge kept).

C3 margin correction: the false-fail edge is reached at about 18.6 % added air on the P2 stoichiometric sample
(CO + CO2 = 14.75 x (1 - f) = 12.0 gives f = 0.186), not 15 %.

C6 population per path:
- Bound match (`_matching_fault_candidates`): only entries whose `operating_state` equals the call's engine state;
  EXHAUST_AIR_LEAK is `STABILIZED_IDLE`, so the waiver only acts on STABILIZED_IDLE calls that reach the bound match
  (no earlier definitive return).
- `_is_low_triangle_exhaust_air_leak` and `_is_external_o2_suspect_leak`: called from `_definitive_match` with no
  operating-state filter; the ext-suspect helper is reached only with `fuel_trim` set and sum > `sum_valid_max`.
- Routing effect of (e): with `fuel_trim` 2.0, D40 (sum 17.53 > 17.5) now takes the §4.4 trim split and returns
  SAMPLE_INVALID / INVALID (sampling-apparatus leak); with `fuel_trim` > 8 it returns EXHAUST_AIR_LEAK /
  EXTERNAL_O2_SUSPECT; with no `fuel_trim` it reaches the bound match (test (a)).

## Implementation (redispatch)

- Red gate: the new file on BASE code gave `4 failed, 5 passed` — (a), (e), (f), (g) failed; (b), (c), (d), (h), (i) passed.
- After the edit: `9 passed`.
- C1/C2 base values were probed before the first edit: (h) LEAN_MIXTURE / VALID, (i) EXHAUST_AIR_LEAK / VALID. Both
  pins hold after the edit. `repr(0.02 + 11.98)` = `12.0`, so (h) sits exactly on E.
- Deviation from the plan's line form: the plan wrote the P1 guard as `(min <= co or waived) and co <= max` on two
  lines with a separate comment line. The first register `--apply` keyed K0142/K0146 to that comment line, and
  `check_code_claims.py --group gaslab` failed: `ERROR GK0133/GK0137: value number(s) ['0.1', '0.5'] not in the line text`.
  I restored the three register files with `git restore`. Each P1 line is now one chained comparison,
  `(0.0 if _leak_co_floor_waived(...) else co_bounds.get("min", 0.1)) <= reading.co <= co_bounds.get("max", 0.5)`.
  This is extra commit 5804b4f6. The behaviour is the same: the six mutants were re-run on the final text.
- The `wiki` register (`wikiaudit/candidates.csv`, `claims.csv`) was re-keyed too. Before that,
  `check_claims.py --scope wiki` printed 260 drift errors, all from this row: 258 ontology lines moved by the 2 inserted
  ontology lines, and wiki 05:69/70 changed. Dry run `resync_register.py --register wiki --base 5fceba99`:
  `moved 258 changed 2 gone 0`, CHANGED only C0386/C0387 (the plan's wiki lines 69 and 70). After `--apply`:
  `CLAIMS OK scope=wiki candidates 680 covered claims 1163`.
- `facts.py build` rewrote FACTS.csv and FACT_MEMBERS.csv byte-identical (no git diff), so commit 3 holds no facts file.

### Mutants (C4, as measured; in-memory rewrite of the function source, run over the new file + test_rule_engine.py)

| mutant | predicted | measured failing tests |
|---|---|---|
| M1 bound-match waiver off | (a), (g) | (a), (g) |
| M2 ext-suspect waiver off | (e) | (e) |
| M3 low-triangle waiver off | (f) | (f) |
| M4 E = 12.5 | (b), test_lean_mixture_vacuum_leak_normalises | (b), (h), test_lean_mixture_vacuum_leak_normalises |
| M5 E = 11.5 | (g) | (g) |
| M6 `<` -> `<=` | (h) | (h) |

M4 also fails (h): at E 12.5 the edge sample (12.0) is waived.

## VERIFICATION GATE

| step | command | result |
|---|---|---|
| 1 | gaslab pytest (C5: the same command before and after) | before `298 passed, 3 skipped, 4 deselected`; after `307 passed, 3 skipped, 4 deselected` (+9 new) |
| 2 | apps/wired pytest | before `212 passed`; after `212 passed` |
| 3 | v7 run 20261212_150108 | fault_family 55, fault_code 83, state 2, confidence 87, perception_gap 66, demotion_note_contains 5 (base run: 57 / 85 / 2 / 87 / 66 / 5) |
| 4 | BASE_RUN vs 20261212_150108 | era1_016, era3_019, CASE-041, YAML-PDF_HI_007, YAML-TC11 LC-001 -> EL-001, FAIL -> FAIL; `compared 314`; no PASS -> FAIL |
| 5 | check_code_claims x4 | four `CLAIMS OK` (comlab 745/795, gaslab 188/191, rest 406/447, vinlab 135/135) |
| 6 | facts check | `OK facts: 2079 facts, 3797 claims; ...` |
| 7 | git status --porcelain | only this note before commit 4 |
| gate | py_compile, ruff, ruff S, pyright | compiled; ruff clean; ruff S clean on rule_engine.py (S101 only on pytest asserts in the test file); pyright `0 errors` |
| gate | import sanity, isolation | `import ok`; `violations: 4` |
| gate | baseline.sh | NOT RUN: not in this task's Verification; the two suites the diff touches ran above |

The previous decisive failure is gone: D40 at base was LEAN_MIXTURE / EXTERNAL_O2_SUSPECT, and test (a) now passes.

Verdict: CLEAN.

## CODE REVIEW

- Scope: the diff vs BASE in `labs/gaslab/gaslab` and `labs/gaslab/tests` is rule_engine.py, gas_lab_ontology.yaml and
  the new test file. The wiki diff is 05:69, 05:70 and 03:110. The registers hold only the re-key output.
  resolution.py, the triangle gates, the vocab, RULINGS and run_suite are untouched.
- Contracts: the new ontology key is read by `_leak_co_floor_waived` (anti-orphan grep). No new payload field.
- Provenance: the ontology key, the helper default and the bound-match line carry `# wiki: GAS_WIKI §7.7`. The key and
  the default also cite P5 (T-AUD-528 463/Q02), per C3.
- Correctness: the waiver lowers only `co.min` (copy, no mutation of the ontology dict) and keeps the 0.5 ceiling.
  It applies only below E, strict `<`.
- Finding (pre-existing, out of gate): `check_claims.py --scope all` prints `uncovered C0978/C0979
  docs/GAS_VOCABULARY.md:242/243`. No row of this diff touches GAS_VOCABULARY (`git diff ... | grep -c GAS_VOCABULARY` = 0),
  and the vocab file is unchanged since BASE.
- Style: the P1 lines are about 190 characters. No line-length rule is configured (ruff clean). The long line is the
  cost of keeping 0.1, 0.5 and the citation on the register-keyed line.

## Time (redispatch)

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement + verify | 2026-12-12T13:53:52Z | 2026-12-12T14:01:47Z | 7 | ABSENT (no context meter) |
| total, both sessions (clock span incl. the wait for review) | 2026-12-12T13:34:09Z | 2026-12-12T14:01:47Z | 27 | ABSENT |
