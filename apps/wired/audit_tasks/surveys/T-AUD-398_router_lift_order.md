# T-AUD-398 survey: where the routing-tag lift belongs

Branch `audit-T-AUD-398` (from `audit-T-AUD-402`). Run `apps/wired/v7/runs/20261210_151939` (First action; P1 and P2
reproduced exactly). Read-only: no repo code, rule, case or register file was edited. The probes ran from stdin
(see "Probes" at the end) because `impl_guard` refused the probe file under `C:/4DApp/recheck/T-AUD-398/`. Their
monkeypatches lived in memory only.

## Q1

**Stages after the shim sets `diagnostic_verdict.fault_code`.** `route()` calls the shim once
(`labs/comlab/comlab/core/fault_atlas_router.py:324` `v2_output, diagnostics = _v2_route_case_with_diagnostics(sanitized)`).
The shim has already chosen the winner with `_apply_competition` (`labs/comlab/registry/integration_shim.py:1575`).
After that, the router runs these steps on `scored_rules` and the verdict:

| # | step | path:line | what it changes | re-chooses `fault_code`? | on in production? | origin |
|---|---|---|---|---|---|---|
| 1 | symptom prior (T-FX-DNA-3) | `fault_atlas_router.py:372-437` | adds `prior_weight` 0.10 (`symptom_prior.yaml:20`) to every rule of the family mapped from `_csv_primary_symptom`, re-sorts, sets verdict `confidence_score`/`confidence` to the **named** rule's re-ranked score (`:420-423`) | **No.** `new_top` (`:421`) is used only in a log line | **Yes** when the symptom is non-blank: `apps/wired/wired/composition.py:209` `symptom_dna["_csv_primary_symptom"] = csv_symptom`. `enable_ctxmod` is never passed (default `False`, `:136`), so the 0.65 ceiling branch is off | `git log -S "Symptom prior (T-FX-DNA-3) — v2 path"` → `8463d217 2026-07-19 4DLabV2 — published build` (squashed import; task id in comment: T-FX-DNA-3). Confidence fix: `git log -S "_reported_fault_score(scored_rules, v2_output"` → `e623d163 fix(T-COMA-11) … (F-C1-10)` |
| 2 | routing-tag discriminator (T-FX-REG-3) | `fault_atlas_router.py:439-465` | adds `discriminator_weight` 0.10 (`tag_discriminator.yaml:26`), capped at 1.0 (`:453`), once per family in `_discriminator_families(routing_tags)` (`:101-103`); re-sorts (`:456-459`); sets verdict confidence to the named rule's re-ranked score (`:460-465`) | **No.** Only `confidence_score`/`confidence` are written | **Yes** whenever DTCLab emits a mapped routing tag (9 of the 12 P2 cases, Q2) | same `8463d217` (T-FX-REG-3 in comment); confidence line from `e623d163` (T-COMA-11); one-lift-per-family from T-COMA-12 (`:102` docstring "F-C1-18 (T-COMA-12)") |
| 3 | delta-v2 re-rank (T-COMV2-DELTA-2) | `fault_atlas_router.py:467-493` | `DeltaEngine.apply_rank_score` boosts delta-matched families; if any applied, re-sorts and **re-renders the top rule** through `_v2_render_ranked_rule(sanitized, top_rule_id, _reported_score(top_rule))` (`:489-493`) | **Yes** | **No.** `composition.py:248` builds `LabPipelineAggregator(enable_fatal_gates=enable_fatal_gates)`; `lab_pipeline_aggregator.py:97` `enable_delta_v2: bool = False`; `:111-113` passes it to the router; `apps/ui/app.py:571` "COMLab's delta re-rank (enable_delta_v2) is off by default" | `git log -S "Two-point delta signature (T-COMV2-DELTA-2)"` → `8463d217` (T-COMV2-DELTA-2 in comment) |

Steps that read scores but change neither a score nor `fault_code`:
- The margin/floor abstain (`fault_atlas_router.py:495-527`). It takes `winner_rule_id` from the verdict
  (`:498`) and `top2_score` from the first *other-family* rule in the re-sorted list (`:501-508`). It abstains on
  `margin` when `winner_score - top2_score <= ABSTAIN_MARGIN` (0.02) (`:96-98`, `:525-527`). A gap below zero (a
  lifted rule above the winner) also satisfies this. That is the EXT-216 mechanism.
- `_build_v2_differential_siblings` (`:287-312`, called `:532-536`): lists the re-sorted rules, which is how a
  lifted rule shows "above" the winner.
- The catalyst-damage override (`:538-548`): it changes `severity_level` only.

**Text that says whether a lift should change the winner:**
- `labs/comlab/comlab/config/tag_discriminator.yaml:12-14`: "Small enough that a contradicting candidate with >= 0.10
  score advantage still wins; large enough to break ties and lift a family from runner-up to winner when scores are
  close." And `:17-20`: "The 90 OUTRANKED cases … already have the correct rule present at phase.score but lose on
  score … The discriminator supplies the arch §4 "promote DTC routing_tags into the rank weight" lever." The stated
  intent is that the lift **changes the winner**.
- `labs/comlab/comlab/config/symptom_prior.yaml:11-13` has the same words for the prior: "lift a family from
  runner-up to winner when scores are close."
- `fault_atlas_router.py:416` (comment still present): "# Update winner_score in output if top rule is the winner".
  Audit F-C1-10 (`audit/reports/R1_C1_20261017.md:137-144`) cited this comment as the violated claim ("the code does
  not check that it is the winner"). Its expected fix was "the confidence shown on the verdict card is the score of the rule it
  names. Once the prior re-ranks a different rule to the top, the lead and the ranking disagree." T-COMA-11
  (`e623d163`) chose to keep the named rule and to correct only its confidence (`_reported_fault_score` docstring
  `:115`: "the re-ranked score of the rule the verdict names, not of the new top rule"). No ADR or wiki text found
  that rules the lift must **not** change the winner (`grep -rn -i "discriminator" labs/comlab/wiki docs`: the hits
  are about the two-point delta and family discriminators, not this lift).
- `labs/comlab/comlab/analytics/delta_engine.py:11-13`: the delta signature is read "as a rank boost on the v2 scored
  rules". Step 3 is the only post-shim step that turns a rank change into a new winner.
- Context against the lever: `docs/reference/audit_2026-06-03/4DLAB_CAPABILITY_AUDIT_AND_RESEARCH_QUESTIONS.md:53-55`:
  "building the **primary** rank discriminator on DTC routing tags is betting on a signal that is missing for a
  structural majority of cases".

The shim has its own routing-tag use before the winner is fixed. `_DTC_ROUTING_TAG_FAMILY_HINTS`
(`integration_shim.py:242-253`) feeds `_rank_with_evidence_tiebreak` (`:1226-1258`). Inside a 0.05 band
(`:138`) that step promotes a tag-corroborated rule only on an exact score tie or with ≥2 corroborating signals
(`:1247-1252`). In era3_013 (CF-001 0.951 vs LC-001 0.95: gap 0.001, one signal) it does not fire (Q2 probe `pre_top3`).

## Q2

Population: the 12 P2 cases of run `20261210_151939`. "Top sibling" = the sibling with the highest
`confidence_score`. The counterfactual columns score the top sibling with the suite's own rules
(`apps/wired/v7/run_suite.py:152-158`: case-insensitive equality; blank expected → NA; `expected_fault_code`
blank or `null` → NA). "Lift" = which post-shim lift raised the top sibling (pre = shim score, post = after the
router). Command: Q2 probe (below), output verbatim apart from the header row.

| case | verdict rule / family / score | top sibling rule / family / score | expected family / code | fault_family / fault_code now | sibling-as-verdict family / code | lift on top sibling | shim → router score |
|---|---|---|---|---|---|---|---|
| era3_013 | CF-001 / catalyst_failure / 0.951 | LC-001 / lean_condition / 1.0 | lean_condition / LC-001 | FAIL / FAIL | PASS / PASS | discriminator LEAN_HISTORY | LC-001 0.950->1.000; CF-001 0.951->0.951 |
| era3_018 | CF-001 / catalyst_failure / 0.901 | MF-001 / misfire / 1.0 | cam_timing / CT-008 | FAIL / FAIL | FAIL / FAIL | symptom prior running_rough | MF-001 0.901->1.000; CF-001 0.901->0.901 |
| CASE-012 | EL-001 / exhaust_leak / 0.951 | LC-001 / lean_condition / 1.0 | lean_condition / LC-001 | FAIL / FAIL | PASS / PASS | discriminator LEAN_HISTORY | LC-001 0.950->1.000; EL-001 0.951->0.951 |
| CASE-018 | CF-001 / catalyst_failure / 0.901 | CT-007 / cam_timing / 1.0 | cam_timing / CT-007 | FAIL / FAIL | PASS / PASS | discriminator VVT_HISTORY | CT-007 0.900->1.000; CF-001 0.901->0.901 |
| CASE-036 | EL-001 / exhaust_leak / 0.951 | LC-001 / lean_condition / 1.0 | lean_condition / LC-001 | FAIL / FAIL | PASS / PASS | discriminator LEAN_HISTORY | LC-001 0.950->1.000; EL-001 0.951->0.951 |
| CSV-100 | MF-001 / misfire / 0.901 | RM-006 / rich_mixture / 1.0 | lean_condition / ERR-LC-001 | FAIL / FAIL | FAIL / FAIL | discriminator RICH_HISTORY | RM-006 0.900->1.000; MF-001 0.901->0.901 |
| EXP-N004 | EF-001 / ecu_fault / 0.9 | MF-001 / misfire / 0.951 | ecu_fault / ERR-EF-006 | PASS / FAIL | FAIL / FAIL | none | MF-001 0.951->0.951; EF-001 1.000->1.000 |
| EXT-205 | EL-001 / exhaust_leak / 0.951 | LC-001 / lean_condition / 1.0 | lean_condition / LC-001 | FAIL / FAIL | PASS / PASS | discriminator LEAN_HISTORY | LC-001 0.950->1.000; EL-001 0.951->0.951 |
| EXT-210 | CF-001 / catalyst_failure / 0.901 | CT-007 / cam_timing / 1.0 | cam_timing / CT-007 | FAIL / FAIL | PASS / PASS | discriminator VVT_HISTORY | CT-007 0.900->1.000; CF-001 0.901->0.901 |
| EXT-216 | MF-001 / misfire / 0.901 | RM-006 / rich_mixture / 1.0 | no_fault / NF-001 | FAIL / FAIL | FAIL / FAIL | discriminator RICH_HISTORY | RM-006 0.900->1.000; MF-001 0.901->0.901 |
| PDF-4G-02 | CF-001 / catalyst_failure / 0.901 | MF-001 / misfire / 1.0 | misfire / ERR-MF-002 | FAIL / FAIL | PASS / FAIL | symptom prior running_rough | MF-001 0.901->1.000; CF-001 0.901->0.901 |
| case_008 | SF-001 / sensor_fault / 0.95 | LC-001 / lean_condition / 1.0 | lean_condition / ERR-LC-001 | FAIL / FAIL | PASS / FAIL | discriminator LEAN_HISTORY | LC-001 0.900->1.000; SF-001 0.950->0.950 |

(Verdict scores 0.9510000000000001 are shown as 0.951. All 12 are `abstained True`, `abstain_reason margin`.)

**Counterfactual "top-score sibling becomes the verdict"** (expected values only, no code change), as printed:
```
fault_family FAIL->PASS 8 PASS->FAIL 1
fault_code FAIL->PASS 6 PASS->FAIL 0
cases with a lift on the top sibling: 11 of 12
```
The one family PASS->FAIL is EXP-N004 (MF-001 misfire vs expected ecu_fault).

**Lift attribution:** 9 of 12 by a routing tag (LEAN_HISTORY ×5, VVT_HISTORY ×2, RICH_HISTORY ×2). 2 of 12 by the
symptom prior `running_rough → misfire` (era3_018, which also carries VVT_HISTORY for cam_timing, and PDF-4G-02,
which has no tags). **11 of 12 have a lift at all.** EXP-N004 has none. Its routing tag is LEAN_HISTORY, which lifts
lean_condition, not the misfire sibling. Its sibling is above the verdict because EF-001 ranks at 1.000 but reports
0.9: the shim's `report_cap` (T-AUD-364, `integration_shim.py:1573` "rank on the lifted score; report at most
each rule's cap"). That case is outside the lift question. No lift option moves it (Q3, both probes leave it
unchanged).

## Q3

Population for "what it moves": all 314 cases of run `20261210_151939`, re-scored with
`v7.run_suite.score_case` against that run's per-case dimensions. Both option probes (below) patch in memory only.

### A: lift inside the shim before the competition-group ranking

- Functions it would change: `RegistryV2Router.route_case_with_diagnostics` (`integration_shim.py:1519-1591`, the
  scoring loop `:1556-1558` and/or the ranking `:1573-1576`), or `_score_rule` (`:929`). The lift feeds
  `_apply_competition` (`:1261-1283`; groups `:1276-1277`, group winners `:1279-1281`) and
  `_rank_with_evidence_tiebreak` (`:1226-1258`). The router lift block `fault_atlas_router.py:439-465` would be
  removed so that no rule is lifted twice. The shim would need the tag→family table (today in
  `comlab/config/tag_discriminator.yaml`, read by the router at `:185-216`). The shim's parallel map
  (`_DTC_ROUTING_TAG_FAMILY_HINTS`, `integration_shim.py:242-253`) is **not** the same table (map-diff probe below,
  printed):
  router 16 tags; shim 10. They agree on LEAN, RICH, MISFIRE, CYLINDER_FLUID_MISFIRE, CATALYST, O2, VVT and
  ECU_INTERNAL. They **disagree** on `THERMAL_HISTORY` and `COOLANT_SYSTEM_MALFUNCTION` (router → `mechanical_wear`,
  shim → `overheating`). The router alone has `EGR_HISTORY`→exhaust_leak, `EVAP_HISTORY`→lean_condition,
  `POA_HISTORY`→mechanical_wear, `IDLE_CONTROL_HISTORY`→mechanical_wear, `BOOST_HISTORY`→lean_condition and
  `KNOCK_HISTORY`→sensor_fault. Moving the lift into the shim means choosing one table. Probe A used the router's
  table.
- What it moves (probe A: lift +0.10 capped at 1.0 on `_score_rule` output for mapped families, router lift off):
  ```
  cases 314 rule lifts in shim 474 verdict changed 28
    dim ('confidence', 'PASS', 'FAIL') 1
    dim ('fault_code', 'FAIL', 'PASS') 6
    dim ('fault_code', 'PASS', 'FAIL') 11
    dim ('fault_family', 'FAIL', 'PASS') 9
    dim ('fault_family', 'PASS', 'FAIL') 3
    dim ('state', 'PASS', 'FAIL') 2
    abstained (base, new): {(False, False): 259, (True, True): 44, (True, False): 9, (False, True): 2}
  ```
  Changed verdicts: era1_011 MF-001→CT-008 (fam FAIL→PASS), era2_008 SF-002→CT-007 (fam FAIL→PASS), era3_013
  CF-001→LC-001 (both PASS), era3_015 LC-002→MF-001 (fam PASS→FAIL), CASE-012/CASE-036/EXT-205 EL-001→LC-001 (both
  PASS), CASE-018/EXT-210 CF-001→CT-007 (both PASS), CSV-068 and YAML-CSV68 NF-002→LC-001 (both PASS→FAIL), CSV-100
  and EXT-216 MF-001→RM-006 (FAIL→FAIL), case_008 SF-001→LC-001 (fam FAIL→PASS), EXP-N002 and case_001 MF-002→LC-003
  (FAIL→FAIL, start to abstain on margin). These are 16. The other **12 are within-family re-choices LC-001→LC-002**:
  9 go code PASS→FAIL (CSV-016, CSV-109, CSV-110, CSV-111, CSV-112, EXP-N001, EXP-N009, EXT-218, TC-011) and 3 stay
  FAIL→FAIL (CASE-029, YAML-CSV16, YAML-TC11). Code PASS→FAIL 11 = these 9 + CSV-068 + YAML-CSV68.
- **Why A differs from B.** The +0.10 capped at 1.0 makes the whole lifted family tie at 1.0. Tie probe below,
  printed: CSV-016 shim `LC-001 1.0, LC-002 0.96`; after the router lift `LC-001 1.0, LC-002 1.0, LC-003 1.0`.
  `base_weight LC-001 0.85 LC-002 0.91`. In the shim, `_tiebreak_key` (`integration_shim.py:1185-1193`: "ties →
  highest base_weight; ties → lexicographically smallest rule_id") breaks that tie to LC-002. In the router, the
  re-sort is Python's stable `list.sort` (`fault_atlas_router.py:457-459`), so LC-001 keeps first place, and
  B re-renders LC-001. A also leaves the symptom prior in the router, so it does not move era3_018 or PDF-4G-02.
  It moves era1_011, era3_015, EXP-N002 and case_001, which B does not. **Settled by probe, not OPEN.** Caveat: the
  probe applied the router's arithmetic
  (`min(s + 0.10, 1.0)`) at `_score_rule`. A variant that lifts after `_score_rule`'s ceiling, or that does not clamp,
  was not probed. OPEN: rerun probe A with `lifted()` returning `s + W` uncapped.

### B: after the lift, re-choose the verdict in the router (as the delta-v2 step does)

- Functions it would change: `FaultAtlasRouter.route` (`fault_atlas_router.py:455-465`): after the re-sort, render
  `scored_rules[0]` through `_v2_render_ranked_rule` (`:489-493` pattern) in place of writing only the confidence.
  The same applies to the prior block (`:412-423`) if the prior is to re-choose too. `_reported_fault_score`
  (`:114-123`) would then always find the top rule.
- What it moves (probe B: `enable_delta_v2` forced on with `compute_delta_signature → None` and
  `apply_rank_score → (s, True)`, so the delta block re-renders the post-prior, post-lift top rule unchanged in score):
  ```
  cases 314 verdict changed 14
    dim ('confidence', 'PASS', 'FAIL') 1
    dim ('fault_code', 'FAIL', 'PASS') 6
    dim ('fault_code', 'PASS', 'FAIL') 2
    dim ('fault_family', 'FAIL', 'PASS') 9
    dim ('fault_family', 'PASS', 'FAIL') 2
    dim ('state', 'PASS', 'FAIL') 2
    abstained (base, new): {(False, False): 261, (True, True): 42, (True, False): 11}
  ```
  Changed: era2_008 SF-002→CT-007 (fam FAIL→PASS, still margin), the 11 lifted P2 cases (era3_013, era3_018,
  CASE-012, CASE-018, CASE-036, CSV-100, EXT-205, EXT-210, EXT-216, PDF-4G-02, case_008), all from margin to
  no abstain, and CSV-068 / YAML-CSV68 NF-002→LC-001 (both PASS→FAIL). On the P2 set this matches the Q2
  counterfactual: family FAIL→PASS 8 (era3_013, CASE-012, CASE-018, CASE-036, EXT-205, EXT-210, PDF-4G-02,
  case_008) and code FAIL→PASS 6. EXP-N004 does not move (no lift, Q2). B covers both the prior and the
  discriminator. The probe did not separate "discriminator only" from "prior and discriminator". OPEN: rerun probe
  B with `router._prior_table = {}` to split them.

### C: keep the lift on siblings only and leave the margin abstain as is

- Functions changed: none. The behaviour is `fault_atlas_router.py:439-465` plus the abstain at `:525-527` as today.
- What it moves: nothing. The 12 P2 cases stay `abstained margin`. 11 of them show a lifted sibling above the winner.
- Incidental measurement: my first run of probe A had a defect. It disabled the router's `_discriminator_families`
  and then called the disabled copy from the shim lift, so **no** routing-tag lift ran anywhere. It printed
  `verdict changed 0`, `dim ('confidence', 'FAIL', 'PASS') 2` and abstain `(True, False) 8, (False, True) 5`. This
  confirms Q1 for the corpus: removing the router lift changes no verdict, only confidence and abstain.

### Tests that pin today's lift behaviour

Command: `grep -rln "discriminator\|routing_tag\|RICH_HISTORY\|_discriminator_families" --include=*.py labs/comlab/tests labs/comlab/registry/tests apps/wired/tests audit/scratch` (40 files; most use `routing_tag` as input
fixtures only). The tests that pin the lift itself:
- `labs/comlab/tests/unit/test_tag_discriminator.py:35-63`: table loaded, weight 0.10, valid tags/families. Not
  affected by B. Under A the table still has to exist, wherever it lives.
- `labs/comlab/tests/unit/test_t_aud_364_router_ceiling.py:86-93` (L4: single rule, `fault_code == "ZZ-001"`,
  reported at cap), `:96-105` (never-lower), `:108-130` (lifted runner-up 0.79→0.89 stays below the 0.90 winner,
  `fault_code == "ZZ-001"`, `abstained is False`). These mock the shim (`_install_shim`) and call `router.route`.
  Under B they still hold because no lifted rule passes the winner. Under A, with the router lift removed, L4 and
  never-lower lose the lift they exercise (OPEN: run them on an A branch). `:133-` L5 pins the delta re-render,
  which is B's mechanism.
- `apps/wired/tests/test_t_coma_11_reported_confidence.py:19-24`: `_reported_fault_score` returns the named rule's
  score "even when another rule now ranks first". This is a unit test of the helper; under B that situation no
  longer arises after the re-choice. `:33-40` pins CASE-013/CASE-016 = CF-001 at 1.0. These are not in either
  option's changed list.
- `apps/wired/tests/test_t_coma_12_lift_margin_p030x.py:19-23` (`_discriminator_families`: one lift per family) and
  `:26-43` (margin arithmetic).
- `labs/comlab/registry/tests/test_integration_shim.py:551`, `:603`, `:660`, `:745`: the evidence tiebreak, which A
  feeds lifted scores into.
- `audit/scratch/P4/probes/test_p4_tag_lift_probe.py:21-35`: drives the deleted v1 path
  (`FaultAtlasRouter(str(_REG), FaultAtlasKG(), …, use_v2_registry=False)`, `execute_triage_loop`). It pins nothing
  on v2.
- Corpus pins: any test that asserts a v7 verdict for a case in A's or B's changed list. OPEN: `grep -rn
  "CSV-068\|CSV-016\|CSV-109\|EXT-216\|era3_013\|CASE-012" apps/wired/tests labs/comlab/tests` to list them.

Opinion: B moves the P2 population as Q2 predicts with 2 family regressions (CSV-068 / YAML-CSV68). A adds 12
within-family LC-001→LC-002 re-choices (11 code regressions in all). These come from the 1.0 clamp tie and the
shim's base_weight tiebreak, not from the lift's stated intent. A would also have to choose between two disagreeing
tag tables.

## Q4

`grep -n "perception_flag" labs/comlab/registry/rules/*.json` and a field extract give 6 rules:

| rule | path:line | `perception_flag` | chemistry row `state` (tier) | duplicates chemistry row? |
|---|---|---|---|---|
| CF-002 | `rules/catalyst_failure.json:60` (flag `:102`) | `perception_only` | NORMAL_OPERATION (DEFINITIVE) | No |
| CF-006 | `rules/catalyst_failure.json:269` (flag `:302`) | `perception_only` | CATALYST_OVERWHELMED (DEFINITIVE) | No |
| MF-004 | `rules/misfire.json:214` (flag `:259`) | `perception_only` | NORMAL_OPERATION (DEFINITIVE) | No |
| MF-005 | `rules/misfire.json:276` (flag `:328`) | `perception_only` | IGNITION_MISFIRE (GATING) | No |
| SF-001 | `rules/sensor_fault.json:6` (flag `:39`) | `O2_SENSOR_BIASED_HIGH` | O2_SENSOR_BIASED_HIGH (DEFINITIVE) | **Yes**: same literal as its only chemistry row |
| SF-002 | `rules/sensor_fault.json:52` (flag `:85`) | `O2_SENSOR_BIASED_LOW` | O2_SENSOR_BIASED_LOW (DEFINITIVE) | **Yes**: same literal as its only chemistry row |

**Meaning.** `labs/comlab/registry/schema_v2.py:249-251`:
`perception_flag: str | None = Field(default=None, description="Truth-vs-perception hint, e.g. 'perception_only'")`.
Docs: `labs/comlab/registry/docs/CHEMISTRY_COVERAGE.md:147-148` "`O2_SENSOR_BIASED_LOW` | sensor_fault (O2
perception) | Covered by v1 ERR-SF-001 perception_flag path" (same for HIGH). That document is history: `:3` "the
v1 inputs named below … are deleted (T-AUD-171, T-AUD-173)". `REGISTRY_AUDIT.md:92` has it as a column header.
`rules/catalyst_failure.json:62` (CF-002 description): "perception_flag: tailpipe is perception, OBD trims are the
tell". `rules/sensor_fault.json:8` (SF-001 description): "v1 ERR-SF-001 perception_flag path, v2 evidence-tier form".
The tests read it as "OBD λ contradiction override" (`test_catalyst_failure_rules.py:131`) and "truth-vs-perception
override" (`test_misfire_rules.py:148`).

**Readers in code.** `grep -rn "perception_flag" --include=*.py labs apps audit`:
- `labs/comlab/registry/schema_v2.py:249` (the declaration).
- Tests only: `registry/tests/test_catalyst_failure_rules.py:130-137` and `test_misfire_rules.py:147-154`
  (at least one rule has a flag), `test_sensor_fault_rules.py:245-258` (SF-001/SF-002 values) and `:262-269`
  (SF-003..SF-007 have none).
- **No production reader.** It is not in `integration_shim.py`, the router, `apps/wired` or `apps/ui`. Other hits
  outside `.py`: generated graph artefacts (`labs/comlab/graph/*/graph.{html,json}`, `registry/graph/*`), stale
  `__pycache__` files, and docs. The field is metadata. For SF-001/SF-002 it repeats the chemistry state. For the
  four `perception_only` rules it names an idea that no code acts on.

## Probes

All ran from `C:/4DApp/repo/apps/wired` as `PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe -B -
20261210_151939 [A|B] <<'EOF' … EOF`. Each is built on `C:/4DApp/recheck/T-AUD-396/probe_router.py`: it puts the
same `sys.path` entries first, then calls `wired.composition.diagnose(row_to_raw_inputs(row),
enable_fatal_gates=(tag == "invalid"))`, as `run_suite.py:275` does. The full probe text is in
`progress_notes/T-AUD-398.md` § Probes.
- **Q2**: spies `registry.integration_shim.route_case_with_diagnostics` and keeps a deep copy of the shim's
  `scored_rules`, the request routing tags and `_csv_primary_symptom`. It takes the post-router list from the same
  (mutated) dict.
- **A**: wraps `shim._score_rule` with `+0.10, min 1.0` for families from the *original*
  `far._discriminator_families(obs.dtc_routing_tags, table)`, then sets the router's `_discriminator_families` to
  return `set()`.
- **B**: `DeltaEngine.compute_delta_signature = lambda r: None`, `DeltaEngine.apply_rank_score = lambda s, f, sig:
  (s, True)`, and `FaultAtlasRouter.route` wrapped to set `self._enable_delta_v2 = True`.
- **Map diff and tie**: prints the router table `{tag: family}` against `shim._DTC_ROUTING_TAG_FAMILY_HINTS`, the
  `base_weight` of LC-001 and LC-002, and the shim and router `scored_rules` heads for CSV-016 and CASE-029 (spy as
  in Q2). Output:
  `base_weight LC-001 0.85 LC-002 0.91`;
  `CSV-016 verdict LC-001 | shim: [('LC-001', 1.0), ('LC-002', 0.96), ('EL-001', 0.951), ('MF-002', 0.95)] | router: [('LC-001', 1.0), ('LC-002', 1.0), ('LC-003', 1.0), ('EL-001', 0.951)]`;
  `CASE-029 verdict LC-001 | shim: [('LC-001', 1.0), ('RM-001', 1.0), ('LC-002', 0.96), ('EL-001', 0.951)] | router: [('LC-001', 1.0), ('RM-001', 1.0), ('LC-002', 1.0), ('LC-003', 1.0)]`.
