# T-AUD-54 — code ↔ wiki mismatch triage, slice 2 (P053-P079)

## Readiness

- (a) Starting state matches the task. `git branch --show-current` → `fix/T-AUD-54`; `git status --porcelain` → empty;
  the slice count → `27`; `grep -c ''` on the sheet → `53`. HEAD `0bf237f` (dispatch header, = `B`). The precondition
  loop printed `checked` and no `MISSING`.
- (b) Step 1 fails for the intended reason before the append: `ERROR pair ids differ from input range P001..P079
  (order included)`, `TRIAGE FAIL mismatch_triage.csv errors 1`, exit 1; counts `{'IMPACT': 36, 'NOT_SAME': 7,
  'ROUND': 5, 'TIER': 4}` equal P5.
- (c) Decisive expected value, derived independently: 52 accepted rows + 27 slice rows (`awk` count) = 79, so the
  first line must be `TRIAGE OK mismatch_triage.csv rows 79` (= P4); step 2 must print `0` then `27`.
- (d) No contradiction prevents the work. Three `code_condition` labels name a fault id other than the node at the
  cited line (recorded below; the input is copied byte for byte and the rationale names the real node).
- (e) Teach-back: I append 27 rows (P053-P079, input order) to `codeaudit/mismatch_triage.csv` with one R3 class each,
  decided from what the code does with the value, leaving the header and P001-P052 unchanged. The decisive check is
  step 1 printing `TRIAGE OK mismatch_triage.csv rows 79` (exit 0) and step 2 printing `0` then `27`.

## Assumptions worked past

- **Input labels that name the wrong node (SOFT, no blocker file).** Three `code_condition` labels do not match the KG
  node at the cited line. Settled by `grep -n '"ERR-' <kg file>` (the nearest node key above the line):
  P053 `non_starter.json:82` is in ERR-NS-001 (label says ERR-NS-005); P065 `ecu_fault.json:175` is in ERR-EF-007
  (label says ERR-EF-006); P075 `lean_condition.json:221` is in ERR-LC-011 (label says ERR-LC-009). The value and the
  location are right, so the triage stands. I copied the input byte for byte (R1) and name the real node in
  `rationale`. A reviewer can correct this from the evidence, with no data loss, so I did not hand back.
- **Input values from the closing file (R2).** P054 (W0347 ±35 %) and P059 (W0404 14.5-15.5 %) carry
  `wiki_claims_closing.csv` FIX_SOURCED values. The page lines still read ±25 % and 14.5-16 %. I triaged the input
  value and say so in `rationale`. For P054, the page value ±25 % equals the code value.
- **What a KG text decides.** `mechanical_failure_mode` is the verdict headline shown to the user
  (`core/fault_atlas_router.py:2313`), and `ui_diagnostic_string` is the registry text for the fault. As in T-AUD-53,
  I treat these texts as deciding what the technician concludes (P054-P056, P065, P075, P078, P079).
- **Rule-row semantics.** A rule fires when all its GATING rows pass and at least one row of any tier passes. Each
  passing DEFINITIVE row adds +0.10 and each SUGGESTIVE row adds +0.05 (`registry/integration_shim.py` docstring,
  steps 1-2). GASLab assigns IGNITION_MISFIRE only at HC > 1000, O2 > 3.0 and NOx < 50 (`gaslab/rule_engine.py`
  masking rule, `gas_lab_ontology.yaml` signature). So the HC, O2 and NOx rows of misfire-gated rules cannot decide
  inside their gaps (P069, P070, P073, P074). For SUGGESTIVE rows set below the signature, I followed the operator's TIER
  example (misfire HC ≥ 200 vs > 1000).
- **No wiki claim for the tolerance (P059).** The registers hold no CO2 accuracy claim, so `reading_source` is `none`.
  The tolerance is general NDIR practice (OIML R99 class 0, ±0.5 % vol absolute), stated from engineering knowledge and
  not checked at a source (web lookups are out of scope).
- **Pairs where the value decides nothing by itself (R6).** P064 (RM-001 description) and P068 (LC-001 description)
  are rule descriptions. The rule fires on the GASLab state, and the GASLab ontology carries the same boundary
  (RICH_MIXTURE λ ≤ 0.97, LEAN_MIXTURE λ ≥ 1.05). I triaged them against that gate. P075 (ERR-LC-011 headline)
  routes on the GASLab state and not on the number.
- **Out-of-scope observation, recorded only.** `labs/gaslab/wiki/04_inter_gas_grammar_validity_gates.md:193` says
  that the CRANKING bucket emits only SAMPLE_INVALID, RICH_MISFIRE, LEAN_MISFIRE or INCOMPLETE_COMBUSTION. But
  ERR-NS-003 routes on `gas_lab_state` LEAN_MIXTURE and ERR-NS-001 routes on IGNITION_MISFIRE
  (`global_fault_registry.json`). Those routes may not be reachable at cranking. This does not change P066/P067
  (NOT_SAME), and a fix row can check it.

## Triage table (27 pairs)

| pair_id | wiki_claim | wiki_value | code_value | class | fix_side |
|---|---|---|---|---|---|
| P053 | W0215 | ≈ 0.04 | < 1 | NOT_SAME | SHEET |
| P054 | W0347 | ±35 % | ±25 | IMPACT | CODE |
| P055 | W0351 | 5.0 ≤ x < 8.0 | 3-6 | IMPACT | CODE |
| P056 | W0351 | 5.0 ≤ x < 8.0 | 4 | IMPACT | CODE |
| P057 | W0402 | 0–35 | < 50.0 | ROUND | CODE |
| P058 | W0402 | 0–35 | ≤ 30.0 | ROUND | CODE |
| P059 | W0404 | 14.5–15.5 % CO2 | ≥ 14.6 | ROUND | CODE |
| P060 | W0405 | 0–0.35 | 0.5 | ROUND | CODE |
| P061 | W0405 | 0–0.35 | ≤ 0.5 | ROUND | CODE |
| P062 | W0406 | < 100 | 50.0 | IMPACT | CODE |
| P063 | W0406 | < 100 | ≤ 50.0 | IMPACT | CODE |
| P064 | W0411 | < 0.95 | < 0.97 | IMPACT | WIKI |
| P065 | W0411 | < 0.95 | < 0.98 | IMPACT | CODE |
| P066 | W0412 | < 300 | < 100 | NOT_SAME | SHEET |
| P067 | W0416 | > 1.05 | > 1.20 | NOT_SAME | SHEET |
| P068 | W0416 | > 1.05 | ≥ 1.05 | ROUND | CODE |
| P069 | W0417 | > 1000 | > 200 | TIER | NONE |
| P070 | W0417 | > 1000 | ≥ 200.0 | TIER | NONE |
| P071 | W0418 | < 10 | < 13.0 | TIER | NONE |
| P072 | W0419 | > 3.0 | < 4.0 | NOT_SAME | SHEET |
| P073 | W0419 | > 3.0 | ≥ 1.5 | TIER | NONE |
| P074 | W0420 | < 50 | < 80.0 | TIER | NONE |
| P075 | W0421 | ≥ 1.0 | > 1.02 | ROUND | CODE |
| P076 | W0435 | > 2 | ≥ 3.0 | TIER | NONE |
| P077 | W0442 | 13.5–14.5 | ≥ 13.0 | TIER | NONE |
| P078 | W0445 | > 200 | 500+ | NOT_SAME | SHEET |
| P079 | W0445 | > 200 | > 250 | IMPACT | CODE |

Count per class, this slice (27): IMPACT 8, ROUND 7, TIER 7, NOT_SAME 5. All 79 rows (checker): IMPACT 44,
NOT_SAME 12, ROUND 12, TIER 11. This equals P5 plus this slice.

## IMPACT pairs (gap_reading, one line each)

- P054 (±25-±35 %): warm idle on a vehicle with a ±35 % trim rail (Toyota per the closing basis), LTFT +28 %: code text says the trim is past its authority limit and saturated (ERR-EF-001), the wiki value (±35 % rail) says the ECU still has authority
- P055 (3-5 % vol and 6-8 % vol): cranking no-start with weak spark, CO2 4 %: code text gives it as the ERR-NS-002/NS-004 INCOMPLETE_COMBUSTION signature (CO2 3-6 %), the GASLab cranking rule and the wiki value (5.0-8.0 %) say LEAN_MISFIRE; and CO2 7 % is INCOMPLETE_COMBUSTION per the wiki but outside the code text band
- P056 (4-5 % vol): cranking no-start with fouled plugs, CO2 4.5 %: code text gives it as the ERR-NS-004 signature (CO2 4 %), the wiki value (5.0-8.0 %) and GASLab say LEAN_MISFIRE, not INCOMPLETE_COMBUSTION
- P062 (50-100 ppm): healthy warm idle with a working cat and a lone P0171, NOx 70 ppm: the NF-002 GATING row fails (false-lean override blocked), the wiki value (< 100 ppm) says normal idle NOx
- P063 (50-100 ppm): healthy warm idle, no DTC, NOx 70 ppm: the NF-001 GATING row fails (healthy verdict blocked), the wiki value (< 100 ppm) says normal
- P064 (0.95-0.97): mildly rich engine (small leaking injector) at warm idle, Brettschneider λ 0.96: code (RM-001 text and the GASLab RICH_MIXTURE gate λ ≤ 0.97) says RICH_MIXTURE, the wiki value (< 0.95) says not rich mixture
- P065 (0.95-0.98): healthy closed-loop engine at λ 0.975 with a positive trim: code text says truly rich (ECU rich bias confirmed by gas), the wiki value (< 0.95) and the healthy window 0.97-1.03 say not rich
- P079 (200-250 ppm): dead catalyst on a moderately worn engine, with-cat HC 230 ppm at 2500 rpm: the router reaches ERR-CF-004 (GASLab CATALYST_OVERWHELMED at HC > 200) but the code confirm step and headline say not a dead cat (needs > 250), the wiki value says CATALYST_OVERWHELMED

## VERIFICATION GATE

Run from `codeaudit/` as written in `### Verification ###`; `B` = `0bf237f`.
```
# 1.
TRIAGE OK mismatch_triage.csv rows 79
{'IMPACT': 44, 'NOT_SAME': 12, 'ROUND': 12, 'TIER': 11}
exit=0
# 2.
0
27
# 3.
(no output; grep exit 1)
```
- Step 1: the first line equals P4, exit 0. The earlier decisive failure (`ERROR pair ids differ from input range
  P001..P079`, `TRIAGE FAIL ... errors 1`) is gone.
- Step 2: `0` then `27`, so no accepted row was removed or changed and 27 rows were added.
- Step 3: no output. Before the commit, `git status --porcelain` showed only ` M .../mismatch_triage.csv` and
  `?? .../progress_notes/T-AUD-54.md`.
- Sheet format: `file` → `CSV Unicode text, UTF-8 text`; `grep -c $'\r'` → `0`. The rows were written with
  `csv.DictWriter(lineterminator="\n")` in append mode, and the checker compares all 17 input columns.

## CODE REVIEW

- No code, wiki, register, crosscheck sheet or `triage_input.csv` was edited. The only writes are the sheet, this
  note and the RESULT.
- Self-review against R3-R7: each IMPACT row names one real reading, its condition and the two results. Each ROUND
  row names its tolerance and source. Each TIER row names the rule and tier. Each NOT_SAME row names both
  quantities. For R5, the multi-location pairs (P055, P069, P070, P072-P074, P079) decide the same kind of thing at
  every location, so no class had to be raised.
- R7: P064 is `WIKI`, because the wiki < 0.95 leaves 0.95-0.97 outside both its healthy window and its rich state.
  No other pair has a wiki claim that lacks a condition the code states.
- Weakest rulings, for review: P057-P061 (ROUND on a GATING/SUGGESTIVE row where the analyser noise floor covers the
  gap; the alternative is IMPACT), P071/P076/P077 (TIER on SUGGESTIVE score rows, following the operator example),
  P072/P078 (NOT_SAME), P064 (fix_side WIKI by my judgement).
- Clean: the checker prints no ERROR line.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → sheet passes the checker → note | 2026-12-05T22:32:09Z | 2026-12-05T22:41:35Z | 9.4 | ABSENT |
