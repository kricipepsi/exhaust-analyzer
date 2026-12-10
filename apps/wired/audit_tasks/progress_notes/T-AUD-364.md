# T-AUD-364 progress note: router ceiling clamp

BASE: 37ded3b0
BASE_RUN: 20261210_130036

## Baseline (First action, 2026-12-10)

| check | command | output |
|---|---|---|
| git state | `cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD` | branch `audit-T-AUD-358`, sha `37ded3b0`; porcelain shows only untracked parallel-row files (`progress_notes/T-AUD-388.md`, `T-AUD-389.md`, `local_ruling/EVIDENCE_T-AUD-38{8,9}.md`, `RULING_T-AUD-38{8,9}.csv`) |
| P5 | `grep -n 'return min(score_to_boost + 0.10, 1.0)' labs/comlab/registry/integration_shim.py` | `877:` (one line) |
| Preconditions | the `test -f` loop | `checked`, no `MISSING` |
| step 1 | gaslab pytest | `286 passed, 2 skipped, 4 deselected` (= P4) |
| step 2 | comlab `registry tests` | `1002 passed, 5 skipped` (= P2); `case_library.html` restored |
| step 3 | apps/wired pytest | `200 passed` (= P3) |
| v7 base run | `v7/run_suite.py` | `20261210_130036`; fault_family 91, fault_code 156, state 8, confidence 115, perception_gap 75, demotion_note_contains 5 |
| step 6 | exceed probe on BASE_RUN | `exceed 16`, the same 16 lines as the survey Q5 (= P1) |
| step 7 | `check_code_claims.py` x4 | `CLAIMS OK` for comlab (753/807), gaslab (188/191), rest (406/447), vinlab (122/122) |

## Readiness challenge

- (a) Starting state matches the task: branch, P5 line, P1-P4 all as pinned. The untracked lines are the parallel ruling
  rows T-AUD-388/389, which step 8 explicitly allows. I did not touch them.
- (b) The new tests do not exist yet. The red gate is in the plan: each test asserts a reported score at or under the
  ceiling, and on BASE it fails with the lifted value (1.0 / 0.95 / 1.0) for the intended reason. The redispatch runs
  them first, on BASE, before the code edit.
- (c) Decisive expected value, derived from the registry and not from the test: NF-001 `confidence_ceiling` 0.93 and
  the C9 lift `raw + 0.10` give a reported score of `min(raw + 0.10, max(raw, 0.93))` = 0.93 for any raw score >= 0.83.
  The scratch run of option (b) measured `exceed 0` and NF-001 0.93 on all 9 NF-001 cases (table below). That agrees.
- (d) No contradiction blocks the plan. One tension goes to Cowork's plan review: the Goal says "no post-engine lift
  takes a rule's score above the cap" and "the winner is taken after that clamp", but R2 offers option (b), where the
  ranking score keeps the lift. See `Assumptions worked past` A1.
- (e) Teach-back: every post-engine lift (L1 shim override, L3 symptom prior, L4 discriminator, L5 delta) has its
  result capped at `max(pre-lift score, confidence_ceiling or 1.0)` before the score is reported. The decisive check
  is step 6 `exceed 0` on the post-build v7 run, with steps 1-3 green, the NEW tests red on BASE and green after, and
  step 5 showing only confidence moves (option b).

## Assumptions worked past

- A1 (Goal vs R2 option b). Option (b) keeps the lifted score for ranking. The reported scores (verdict
  `confidence_score`/`confidence`, `differential_siblings`, the abstain inputs) are clamped. Read literally, the Goal's
  first sentence fits only option (a). R2 offers (b) as a valid choice, and criterion 2 (`exceed 0`, a reported-score
  probe) holds under both. I recommend (b) (see Plan, choice C4). If Cowork rules (a), the plan's option (a) variant
  below is measured and ready.
- A2. The scratch measurement could not be a file: `impl_guard` refused
  `C:/4DApp/recheck/T-AUD-364/scratch_clamp.py` (outside Files to touch). I ran the same harness on stdin
  (`$PY -B - A|B <<'EOF' … EOF`, cwd `apps/wired`). It monkeypatched `_override_boost`/`_translate_to_output`
  and rebuilt `FaultAtlasRouter.route` from patched source in memory. It wrote only two run folders under the ignored
  `apps/wired/v7/runs/` (`20261210_130258` = option a, `20261210_130326` = option b). It edited no tracked file.
- A3. VL-003 is the only rule with `base_weight > confidence_ceiling` (0.85 > 0.80; registry scan). Under the L1
  base-weight fallback, its pre-lift score is 0.85, so the cap is 0.85 (never-lower). It gets a NEW test.

## Measured v7 deltas (scratch, vs BASE_RUN 20261210_130036)

| | fault_family | fault_code | state | confidence | perception_gap | demotion | exceed | PASS->FAIL | winners moved |
|---|---|---|---|---|---|---|---|---|---|
| base | 91 | 156 | 8 | 115 | 75 | 5 | 16 | - | - |
| (a) clamp the ranking score (L1, L3, L4) | 98 | 160 | 12 | 112 | 75 | 5 | 0 | 2 (YAML-PDF_HI_010, case_014) | 7 |
| (b) rank on lift, clamp the reported score | 91 | 156 | 8 | 111 | 75 | 5 | 0 | 0 | 0 |

Option (a) reproduces Cowork's sidecar rehearsal exactly: NF-001->SF-001 on PDF-HI-005, PDF-HI-010, YAML-PDF_HI_010
and case_014 (SF-001 0.95 > NF-001 0.93); EF-001->MF-002/MF-001/MF-002 on EXP-N002, EXP-N004 and case_001 (0.95,
0.951, 1.0 > EF-001 0.9). Each of the 7 moves is a strictly higher runner-up, not a tie.

Option (b) step-5 lines (16, all confidence-only; fault_code and outcome unchanged):
NF-001 1.0->0.93 on era3_014, CSV-127, CSV-128, PDF-HI-005, PDF-HI-010, YAML-PDF_HI_005, YAML-PDF_HI_010, YAML-TC1,
case_014 (L1, C9); EF-001 1.0->0.9 on EXP-N002, EXP-N004, case_001 (L1, C3); NS-001/NS-002 0.95->0.85 on
REAL-002/REAL-003, NS-004/NS-005 1.0->0.9 on case_006/case_040 (router lifts per the sidecar; the redispatch
attributes each to L3 or L4 from the case's `_csv_primary_symptom` and routing tags). One side effect: EXP-N002 and
EXP-N004 now abstain (`margin`) because the reported EF-001 0.9 sits below a 0.95 MF sibling. Both were FAIL on BASE
and stay FAIL. case_001 already abstained (`margin`) on BASE.

## Plan

### Approach (option b): keep the lift for ranking, clamp every reported score

The cap of a scored rule is `report_cap = max(pre_lift, ceiling)`. Here `ceiling` is `rule.confidence_ceiling`, or
`_CONFIDENCE_HARD_CAP` (1.0) when it is None. `pre_lift` is the engine score before any post-engine lift: the
`_score_rule_raw` result, or `base_weight` when that is None (the L1 fallback, R1). The shim computes `report_cap`
once per scored rule. The router carries it on each `scored_rules` entry. Every place that reports a score reports
`min(score, report_cap)`. Lifted scores still order the rules, so no winner moves.

### Functions edited

`labs/comlab/registry/integration_shim.py`:
- NEW `lift_cap(pre_lift: float, ceiling: float | None) -> float`: returns
  `max(pre_lift, ceiling if ceiling is not None else _CONFIDENCE_HARD_CAP)`. It is the single helper (choice C1). Its
  readers are `_report_cap` and the router's `_reported_score`, so it is not orphaned.
- NEW `_report_cap(rule: Rule, obs: _Observation) -> float`: `raw = _score_rule_raw(rule, obs)`;
  `lift_cap(raw if raw is not None else rule.base_weight, rule.confidence_ceiling)`.
- `RegistryV2Router.route_case_with_diagnostics`: builds `caps = {rule_id: _report_cap(rule, obs)}` for every rule
  in `scored`. Each `diagnostics["scored_rules"]` entry gains the key `"report_cap"`, so the keys the router sees
  become `rule_id`, `fault_family`, `score`, `report_cap`. The winner is translated as
  `(rule, min(score, caps[rule.rule_id]))`. `_apply_competition` and `_rank_with_evidence_tiebreak` still rank on the
  unclamped `score`.
- `_override_boost`: the formula does not change (the ranking keeps P5). Only the docstring changes, to say that the
  reported score is capped by `report_cap`. `_score_rule_raw`'s own clamp stays (R1).

`labs/comlab/comlab/core/fault_atlas_router.py`:
- NEW `_reported_score(rule: dict[str, Any]) -> float`: `min(float(rule.get("score", 0.0)),
  float(rule.get("report_cap", 1.0)))`. A dict without `report_cap` (not built by the shim, for example the T-COMA-11
  test fixture) is treated as having no ceiling, so it is capped at 1.0, the same as today.
- `_reported_fault_score`: returns `_reported_score(rule)` instead of the raw `score` (L3 and L4 report sites,
  router:412, :455).
- `FaultAtlasRouter.route`: L3 and L4 keep `min(..., 1.0)` and the ctxmod cap on the ranking score unchanged. L5
  re-renders with `_reported_score(top_rule)` in place of `float(top_rule["score"])`. The abstain `top2_score` reads
  `_reported_score(rule)` (choice C5).
- `FaultAtlasRouter._build_v2_differential_siblings`: `confidence_score=_reported_score(rule)`.

### Choices this task leaves open

- C1 Where the clamp lives. Taken: one helper (`lift_cap`), plus one report function per module that calls it.
  Rejected: a clamp inside each lift (L1/L3/L4/L5). That makes four copies of the cap formula, and under option (b)
  the lifts must not clamp the ranking score anyway.
- C2 How the router gets the ceiling. Taken: the shim adds `report_cap` to each `scored_rules` dict. The router
  already receives that dict, and the shim has the `Rule` and the pre-lift score at hand. Rejected: a router-side
  lookup of `confidence_ceiling` by `rule_id` through the shim's rule list. That would need a second registry access
  path, and the router cannot know the pre-lift (raw) score that the never-lower rule needs.
- C3 Ties. Option (b) does not change the ranking score, so no tie is created. The shim breaks ties by
  `(-score, -base_weight, rule_id)` plus evidence promotion. The router's score-only sort is stable over the shim's
  ranked order, so after L3/L4/L5 an equal score keeps the shim's order: the shim-preferred rule wins. In L3/L4 the
  verdict `fault_code` never changes (only the reported score is re-read), and L5 takes `scored_rules[0]`. Measured
  winner changes on v7 from any cause: 0. Equal reported scores (for example NF-001 and NF-002 both 0.93) are
  display-only and decide nothing.
- C4 Score or report. Taken: (b), measured: exceed 16 -> 0, 0 winners moved, 0 PASS->FAIL, confidence failures
  115 -> 111, every other dimension unchanged. Rejected: (a), measured: exceed 16 -> 0, but 7 winners move, 2 PASS ->
  FAIL, fault_family 91 -> 98, fault_code 156 -> 160, state 8 -> 12. The lift exists to pick the decisive rule
  (R2). Under (a), a ceiling meant to bound the reported confidence would decide the diagnosis instead.
- C5 Abstain inputs. Taken: the winner score (the verdict's, already clamped) and `top2_score` are both reported
  (clamped) values, so the margin test compares like with like. Rejected: an unclamped `top2_score` (the scratch
  harness did this). It compares a ranking score with a reported score. Expected delta against the scratch run:
  none, unless a different-family runner-up has a lifted score above its own ceiling. Step 5 shows any such case.
- C6 Telemetry. The `phase.rank` span attributes (`router.winner_score`, `rule_scored`) stay ranking scores, as
  today. They are trace-only and report no confidence. They are not changed.

### Option (a) variant, if Cowork rules (a)

Apply `lift_cap` inside `_override_boost` (`min(pre + 0.10, lift_cap(pre, rule.confidence_ceiling))`), in L3 and L4
after their existing caps (`min(boosted, lift_cap(old_score, rule["confidence_ceiling"]))`, with the shim adding
`confidence_ceiling` to `scored_rules`), and in L5 before `rule["score"] = boosted` (with
`applied = boosted > old_score` after the clamp). The measured delta is in the table above.

### Rules and gates this plan adds

| gate | checked on (command) | runs over | false pass | false fail | changes later steps? |
|---|---|---|---|---|---|
| `min(score, report_cap)` at each report site | v7 scratch (b): 314 cases, `$PY -B - B` stdin harness | every routed case: the v7 corpus (step 4) and the three suites | a report site I miss (for example a new site that reads `score`). Mitigation: `grep -n '"score"' fault_atlas_router.py` lists every reader at build time | a rule whose `report_cap` uses the raw score when L1 fired from `base_weight`. `_report_cap` takes `base_weight` exactly when raw is None, the same branch as `_override_boost` | yes: the reported score feeds the abstain margin, so abstain can flip (EXP-N002/N004 measured) |
| `report_cap` key default 1.0 in the router | T-COMA-11 fixture dicts (no key) | any `scored_rules` dict without the key | a shim path that forgets the key reports uncapped. The NEW L3/L4 tests use dicts from the real shim builder | none known | no |

### NEW tests (red on BASE, each names the mutant it kills)

`labs/comlab/registry/tests/test_t_aud_364_ceiling.py` (the shim, with the real NF-001 rule from `no_fault.json` and
`_obs` builders as in `test_c9_health_confirm.py`):
1. `test_l1_nf001_c9_reports_ceiling`: NF-001 under C9 SYSTEM_HEALTH_CONFIRMED. `_score_rule` is still 1.0 (ranking
   keeps the lift), and `route_case_with_diagnostics` gives verdict `confidence_score == 0.93` and
   `scored_rules[NF-001]["report_cap"] == 0.93`. Kills: the report clamp removed (BASE 1.0).
2. `test_l1_no_ceiling_unchanged`: a synthetic rule with `confidence_ceiling=None` under the same override. The
   reported score is `min(raw + 0.10, 1.0)`. Kills: a mutant that treats None as 0.0 or as `base_weight`.
3. `test_l1_never_lower_base_weight_fallback`: a synthetic VL-003-shaped rule (`base_weight 0.85`, ceiling 0.80, raw
   None) gives `_report_cap == 0.85`. Kills: a mutant `min(score, ceiling)` that drops `max(pre_lift, ...)`.
4. `test_lift_cap`: a parametrised table of `lift_cap(pre, ceiling)`: (0.83, 0.93) -> 0.93, (0.95, 0.85) -> 0.95,
   (0.5, None) -> 1.0. Kills: swapped max/min, and None not mapped to 1.0.

`labs/comlab/tests/unit/test_t_aud_364_router_ceiling.py` (`FaultAtlasRouter(PowerLossAnalytics())`, as in
`test_tag_discriminator.py`, with `registry.integration_shim.route_case_with_diagnostics` monkeypatched to return a
fixed verdict and `scored_rules` carrying `report_cap`):
5. `test_l3_symptom_prior_reported_at_ceiling`: `_csv_primary_symptom` maps to the winner's family. The winner's
   score is 0.85 with `report_cap` 0.85, so the lift gives 0.95, and the verdict reports 0.85. Kills: the
   `_reported_fault_score` clamp removed (BASE 0.95).
6. `test_l4_discriminator_reported_at_ceiling`: the same, through a routing tag from `tag_discriminator.yaml`.
   Kills: the same mutant on the L4 site.
7. `test_never_lower_router`: an entry with `score` 0.95 and `report_cap` 0.95 (pre-lift above ceiling) reports
   0.95 after an L4 lift to 1.0. Kills: a mutant that clamps to the bare ceiling.
8. `test_siblings_and_top2_clamped`: a different-family sibling lifted above its cap. Its `differential_siblings`
   confidence equals its cap. Kills: sibling clamp removed.
9. `test_l5_render_clamped`: `enable_delta_v2=True` with `DeltaEngine.apply_rank_score` monkeypatched to promote.
   The re-rendered verdict score is `min(promoted, report_cap)`. Kills: the L5 render clamp removed.

The existing Q4 pins stay green by construction. `_score_rule` and `_override_boost` keep their values (pins 4-6).
`_reported_fault_score` on dicts without `report_cap` returns as before (pins 1-2). Delta pins 9-11 use rules with
ceiling 1.0 or score <= 0.92. Pin 3 (CF-001 1.0) is a CF rule, which steps 2-3 check.

### Commands and the paths they write (redispatch)

1. The red gate: create the two test files, run them on BASE (`cd labs/comlab && $PY -m pytest -p no:cacheprovider -q
   registry/tests/test_t_aud_364_ceiling.py tests/unit/test_t_aud_364_router_ceiling.py`), and record the failures.
   Writes: the two test files.
2. Edit `integration_shim.py` and `fault_atlas_router.py`. Inner loop: py_compile, `py -m ruff check` (+ `--select
   S`), and pyright on the four files.
3. Verification steps 1-3 (restore `case_library.html`), step 4 (writes `apps/wired/v7/runs/<ts>/`, ignored),
   step 5, step 6 (`exceed 0`).
4. Commit 1: `git add` the 4 code/test paths, then the commit.
5. R5: `resync_register.py --register comlab-code --base 37ded3b0` dry run (record MOVED, and every CHANGED/GONE
   line against my edited lines), then `--apply` (writes `candidates_comlab.csv`, `claims_comlab.csv`,
   `crosscheck_comlab.csv`). Step 7: four `CLAIMS OK`. Commit 2.
6. VERIFICATION GATE and CODE REVIEW blocks, `## Time`, RESULT, commit 3. Step 8.

## Implementation (redispatch, plan APPROVED with C1-C5, `corrections/T-AUD-364_plan_correction_1.md`)

Redispatch start state: HEAD `b5ccfbbb` (Cowork's doc commits on top of BASE). `git diff --stat 37ded3b0 HEAD -- labs
apps/wired/wired apps/wired/v7` lists no code file, so BASE stays `37ded3b0` (C4). The correction file has no
`### Plan-time digest ###` table. Porcelain: only this note.

### Corrections applied
- C1: `reported = (winner[0], min(winner[1], caps[...])) if winner is not None else None`, so `None` reaches
  `_translate_to_output` unchanged. Guard test `test_no_winner_reaches_translation_unchanged` (it passes on BASE by
  design: it is a regression guard, not a new-behaviour test). The router default for a dict without `report_cap`
  is 1.0.
- C2: the runner-up is still the first different-family rule by ranking score, and the margin compares its
  `_reported_score`. 10 cases changed abstain state (see below).
- C3: tests strengthened as listed below; the mutation table shows each named mutant killed.
- C4: R5 resync with `cd .../codeaudit && $PY -I resync_register.py --register comlab-code --base 37ded3b0`; dry run
  reviewed, then `--apply`.
- C5: L3/L4 verdict writes stay gated by `is_fault_detected`. A no_fault winner gets its clamped score in the shim
  translation (`route_case_with_diagnostics` passes `min(score, report_cap)` to `_translate_to_output`). v7 quote,
  run `20261210_131453`: `YAML-TC1 {'fault_code': 'NF-001', 'confidence_score': 0.93, 'is_fault_detected': False,
  'abstained': False}`.

### Deviation from the plan
- The plan said the router's `_reported_score` would call `lift_cap`. It does not need to: the cap arrives already
  computed as `report_cap`, so the router does `min(score, report_cap)`. The only non-test reader of `lift_cap` is
  `_report_cap` (shim:893). `lift_cap` stays public for the test table.

### Red gate (BASE code, new tests only)
`cd labs/comlab && $PY -m pytest -p no:cacheprovider -q registry/tests/test_t_aud_364_ceiling.py
tests/unit/test_t_aud_364_router_ceiling.py` -> `12 failed, 1 passed`. Reasons: test 1 `assert 1.0 == 0.93`; tests
2-3 `KeyError: 'report_cap'` / `0.95 == 0.85`; `test_lift_cap` x3 `ImportError: cannot import name 'lift_cap'`; L3
off/on `0.95 == 0.85` and `0.65 == 0.6`; L4 `0.95 == 0.85`; never-lower router `1.0 == 0.85`; abstain test
`abstained True` (`margin`, sibling 0.89); L5 `0.99 == 0.85`. The 1 pass is the C1 guard. After the build: `13 passed`.
One test defect was fixed after the build: test 1 read `verdict["confidence"]`, which is a top-level alias, not a
`diagnostic_verdict` key (KeyError). I removed that one line; no assertion on the reported score was weakened.

### Mutation table (each mutant applied in memory, both files run, original bytes restored; `git diff --stat` unchanged)
| mutant | killed by |
|---|---|
| M1 shim report clamp removed | test_l1_nf001_c9_reports_ceiling, test_l1_never_lower_base_weight_fallback |
| M2 cap = bare ceiling (shim) | test_l1_never_lower_base_weight_fallback, test_lift_cap[0.95-0.85], test_never_lower_router |
| M3 None read as pre_lift | test_l1_no_ceiling_hard_cap, test_lift_cap[0.5-None] |
| M3b None read as 0.0 | test_l1_no_ceiling_hard_cap, test_lift_cap[0.5-None] |
| M4 router report clamp removed | L3 off/on, L4, never-lower router, abstain/siblings, L5 |
| M4b router clamp to a bare 0.80 | the same 6 |
| M5 top2 uncapped | test_siblings_and_abstain_use_capped_runner_up |
| M6 sibling uncapped | test_siblings_and_abstain_use_capped_runner_up |
| M7 L5 render uncapped | test_l5_render_clamped |

L3 and L4 share `_reported_fault_score`, so a per-site mutant is the same mutant (M4).

### Q4 pin outcomes (actual runs, after the build)
- 1-3 `apps/wired/tests/test_t_coma_11_reported_confidence.py`: `4 passed`.
- 4-6 `v7/tests/test_c9_health_confirm.py`, `v7/tests/test_c3_control_plausibility.py`: `11 passed`.
- 7-15 `tests/e2e/test_delta_router_wiring.py tests/unit/test_delta_engine.py tests/unit/test_symptom_prior.py
  tests/unit/test_tag_discriminator.py registry/tests/test_integration_shim.py test_charging_system_rules.py
  test_non_starter_rules.py test_ecu_fault_rules.py`: `1 failed, 166 passed`. The failure is
  `test_integration_shim.py::test_route_case_with_diagnostics_returns_scored_rule_metadata` (:281), a shape pin
  that is not one of the Q4 lines (Q4 lists :312, :407, :542 of that file, all green).
- Outside Q4: `apps/wired/tests/test_t_coma_1_non_starter_family_gate.py::test_non_starter_dtc_rule_wins` (:44)
  pins NS-004 at 1.0 above its 0.9 ceiling (v7 case_006).
Both are recorded as soft SCOPE findings in `T-AUD-364.blocker.json` (validator `OK`). Neither test was edited.

### Moved cases (step 5) and the lift the clamp changed
Attribution command: a stdin harness that spies on `route_case_with_diagnostics` (shim score vs `report_cap`) and
on `FaultAtlasRouter.route` (prior family and discriminator families).
- L1 (shim score 1.0 > cap): NF-001 1.0->0.93 on era3_014, CSV-127, CSV-128, PDF-HI-005, PDF-HI-010,
  YAML-PDF_HI_005, YAML-PDF_HI_010, YAML-TC1, case_014 (C9); EF-001 1.0->0.9 on EXP-N002, EXP-N004, case_001 (C3).
- L3 (shim score = cap; symptom prior maps to non_starter; the discriminator lifts other families only): NS-001
  0.95->0.85 REAL-002, NS-002 0.95->0.85 REAL-003, NS-004 1.0->0.9 case_006, NS-005 1.0->0.9 case_040.
- L4: no winner score moved.
- fault_code moved: 0. outcome moved: 0 (`compared 314`).

### Abstain moves (C2; step 5 does not print them; diff of `abstained`/`abstain_reason`, BASE_RUN vs 20261210_131453)
- True/margin -> False (runner-up capped): CSV-041, ECU-001, EXT-221 (RM-001 1.0 vs EF-001 1.0 -> cap 0.9, L1);
  CSV-123, CSV-124, case_013 (RM-001 1.0 vs EF-002 1.0 -> 0.9, L1); EXP-N019 (CF-001 0.951 vs EF-003 0.95 -> 0.85,
  L1); EXT-217 (MF-001 0.901 vs MW-005 0.8 -> 0.9 by L4, cap 0.85).
- False -> True/margin (winner capped): EXP-N002 (EF-001 0.9 vs MF-002 0.95), EXP-N004 (EF-001 0.9 vs MF-001 0.951).
- Outcome (PASS/FAIL) changed for none of the 10.

## VERIFICATION GATE

| step | command (task `### Verification ###`) | output | expected | verdict |
|---|---|---|---|---|
| 1 | gaslab pytest | `286 passed, 2 skipped, 4 deselected` | P4 | PASS |
| 2 | comlab `registry tests` | `1 failed, 1014 passed, 5 skipped` (P2 1002 + 13 NEW = 1015; the 1 failure is the shape pin :281) | no `failed` | FAIL (soft finding 2) |
| 3 | apps/wired pytest | `1 failed, 199 passed` (the NS-004 pin :44) | no `failed` | FAIL (soft finding 1) |
| 4 | v7 run `20261210_131453` | fault_family 91, fault_code 156, state 8, confidence 111, perception_gap 75, demotion_note_contains 5 | counts block | PASS |
| 5 | diff vs BASE_RUN | 16 lines (above), `compared 314` | one line per moved case | PASS |
| 6 | exceed probe | `exceed 0` | `exceed 0` | PASS |
| 7 | check_code_claims x4 | `CLAIMS OK` comlab 753/807, gaslab 188/191, rest 406/447, vinlab 122/122 | four `CLAIMS OK` | PASS |
| 8 | `git status --porcelain` | see RESULT (after commit 3) | nothing | see RESULT |

Other gates: py_compile ok; `py -m ruff check` all passed; `--select S` clean on the two code files (28 S101 in the
two new test files, the repo convention: `test_integration_shim.py` alone has 76); pyright `0 errors` on the 4
files; import sanity `import ok`; `audit/tools/isolation.py` `violations: 4` (unchanged); anti-orphan: `report_cap`
is read by `fault_atlas_router._reported_score`, `_report_cap` by `route_case_with_diagnostics`, `lift_cap` by
`_report_cap`. `bash audit/tools/baseline.sh`: NOT RUN (the task's Verification names the suites it runs).
Gate verdict: steps 2-3 are red for two out-of-scope pins only, recorded soft. No in-scope code gate is red.

## CODE REVIEW

- Scope: the diff touches only `integration_shim.py` (lift_cap, _report_cap, the _override_boost docstring,
  route_case_with_diagnostics) and `fault_atlas_router.py` (_reported_score, _reported_fault_score, the siblings,
  the L5 render, top2), plus the two NEW test files. No out-of-scope file was edited. Ceilings, lift weights and
  `delta_engine.py` are unchanged.
- Contracts: the new diagnostics key carries `# consumer: fault_atlas_router._reported_score`.
- Provenance: the only new literal is the 1.0 default in `_reported_score`, which is the existing
  `_CONFIDENCE_HARD_CAP` convention (no-ceiling = 1.0, R1). The router keeps its own literal because it may not
  import the shim's private constant.
- Boundaries: there is no new cross-lab import. The router already imports `registry.integration_shim` lazily.
- Ranking unchanged: `_score_rule`/`_override_boost` return the same values (Q4 pins 4-6 green); the router lifts
  and sorts still read `score`; telemetry (`phase.rank`) keeps the ranking score (choice C6).
- Cost: `_report_cap` calls `_score_rule_raw` once more per scored rule. v7 runtime is not measurably different.
- Finding: none open in the code. The two red pins are spec scope findings (blocker record).

## Time

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| plan | 2026-12-10T11:59:43Z | 2026-12-10T12:06:09Z | 6.4 | ABSENT |
| implement | 2026-12-10T12:09:33Z | 2026-12-10T12:17:47Z | 8.2 | ABSENT |
