# Survey T-AUD-364 (read-only evidence; no verdicts)

Repo: C:/4DApp/repo (branch audit-T-AUD-358 per prompt; not re-checked). Paths below relative to it.

## Q1. Places a rule score is set or raised after `_score_rule_raw`

Line numbers found in the current files (the prompt's numbers had drifted by a few lines).

### L1. integration_shim `_override_boost` (labs/comlab/registry/integration_shim.py:865-877)
```
865 def _override_boost(rule: Rule, obs: _Observation) -> float | None:
866     """Return the C2-C9 override score: the raw score + 0.10, clamped at 1.0.
875     raw_score = _score_rule_raw(rule, obs)
876     score_to_boost = raw_score if raw_score is not None else rule.base_weight
877     return min(score_to_boost + 0.10, 1.0)
```
Formula: min(raw_or_base_weight + 0.10, 1.0). Cap: 1.0 only. It does not use rule.confidence_ceiling.
Called from `_score_rule` (shim:880), which is called at shim:1507 (`s = _score_rule(rule, obs)`). Call sites of `_override_boost`:
- :904 C3 CONTROL_REFERENCE_FAULT, EF-001/002/003
- :927 C5 decisive, LC-001/002/003 and VL-001/002/003
- :936 C4 LEAK, EL-001/003
- :941 C4 PERSIST_LEAN, LC-001/002
- :946 C4 PERSIST_BIAS, SF-001/002/008
- :954 C6 decisive, SF-005/008/001/002
- :964 C9 SYSTEM_HEALTH_CONFIRMED, NF-001/NF-002:
  ```
  959     if c9_state == HealthConfirmationState.SYSTEM_HEALTH_CONFIRMED:
  960         if rule.rule_id in ["NF-001", "NF-002"]:
  964             return _override_boost(rule, obs)
  ```
- :984 C2 TRUE_RICH, RM-001/003/004
- :988 C2 LOW_OSC_OR_HIGH_INDEX, CF-001/002/006/007

The fallthrough `return _score_rule_raw(rule, obs)` is at :991.

### L2. Raw engine clamp, for reference (shim:1080-1081)
```
1080     ceiling = rule.confidence_ceiling if rule.confidence_ceiling is not None else _CONFIDENCE_HARD_CAP
1081     return min(score, ceiling)
```
`_CONFIDENCE_HARD_CAP: float = 1.0` is at shim:143. Raw formula (docstring :1030-1033): base_weight + 0.10 per satisfied non-GATING DEFINITIVE + 0.05 per satisfied non-GATING SUGGESTIVE, clamped at min(confidence_ceiling, 1.0).

### L3. Router symptom prior (labs/comlab/comlab/core/fault_atlas_router.py:364-407)
```
366 csv_symptom_v2 = _symptom_dna.get("_csv_primary_symptom", "")
367 if csv_symptom_v2 and csv_symptom_v2 in self._prior_table:
370     weight = self._prior_weight
388     for i, rule in enumerate(scored_rules):
389         if rule.get("fault_family") == target_family:
390             old_score = float(rule.get("score", 0.0))
391             boosted = old_score + weight
392             if self._enable_ctxmod:
394                 boosted = min(boosted, max(old_score, self._max_symptom_prior_weight))
395             else:
396                 boosted = min(boosted, 1.0)
397             scored_rules[i]["score"] = boosted
405     scored_rules.sort(key=lambda r: float(r.get("score", 0.0)), reverse=True)
412     new_top_score = _reported_fault_score(scored_rules, v2_output["diagnostic_verdict"])
414     v2_output["diagnostic_verdict"]["confidence_score"] = new_top_score
```
- Formula: score + weight, where weight = `_prior_weight` (symptom_prior.yaml:20 `prior_weight: 0.10`). With enable_ctxmod it is also multiplied by a load_state modifier (:373-379).
- Cap: enable_ctxmod False gives min(.,1.0). enable_ctxmod True gives min(., max(old_score, 0.65)) (`max_symptom_prior_weight: 0.65`, symptom_prior.yaml:21).
- Neither branch uses confidence_ceiling.
- Which branch runs: the `FaultAtlasRouter` constructor default is `enable_ctxmod: bool = False` (:128). `LabPipelineAggregator.__init__` builds `FaultAtlasRouter(self._analytics, enable_delta_v2=enable_delta_v2)` (lab_pipeline_aggregator.py:111-114) and does not pass enable_ctxmod. The apps/wired call is `LabPipelineAggregator(enable_fatal_gates=enable_fatal_gates)` (composition.py:248), so enable_delta_v2 and enable_ctxmod both stay at their defaults, False.
- apps/wired sets `symptom_dna["_csv_primary_symptom"] = csv_symptom` when the triage has csv_primary_symptom (composition.py:207-209).
- Which rules get the lift: those whose fault_family == target_family. This includes NF-001 only if the table maps to no_fault. The table was not read.

### L4. Router routing-tag discriminator (fault_atlas_router.py:441-457)
```
441 lift_families = _discriminator_families(_v2_routing_tags, self._discriminator_table)
442 for i, rule in enumerate(scored_rules):
443     if rule.get("fault_family") in lift_families:
444         old_score = float(rule.get("score", 0.0))
445         boosted = min(old_score + self._discriminator_weight, 1.0)
446         scored_rules[i]["score"] = boosted
448 if _v2_routing_tags:
449     scored_rules.sort(key=lambda r: float(r.get("score", 0.0)), reverse=True)
455     new_top_score = _reported_fault_score(scored_rules, v2_output["diagnostic_verdict"])
456     v2_output["diagnostic_verdict"]["confidence_score"] = new_top_score
```
Formula: min(score + discriminator_weight, 1.0). tag_discriminator.yaml:26 gives `discriminator_weight: 0.10`. Cap: 1.0 only.

### L5. Router delta engine (fault_atlas_router.py:462-485; labs/comlab/comlab/analytics/delta_engine.py:253-254)
```
462 if self._enable_delta_v2:
466     for rule in scored_rules:
468         boosted, applied = DeltaEngine.apply_rank_score(old_score, str(rule.get("fault_family", "")), delta_signature)
473         if applied:
474             rule["score"] = boosted
481         v2_output = _v2_render_ranked_rule(sanitized, str(top_rule.get("rule_id", "")), float(top_rule.get("score", 0.0)))
delta_engine.py:253  promoted = max(static_score, signature.confidence)
delta_engine.py:254  return promoted, promoted > static_score
```
Formula: max(static_score, signature.confidence), applied only to the target family. Cap: none in this function; any cap would be in signature.confidence. Gated by `_enable_delta_v2` (default False at fault_atlas_router.py:127 and lab_pipeline_aggregator.py:97). The wired call at composition.py:248 does not pass it.
After the re-rank the verdict is rebuilt through `render_ranked_rule` -> `_translate_to_output((rule, score), payload)` (shim:1549), which sets `confidence_score` from the passed score (shim:1383).

### L6. Other writes to a scored score
- `_apply_competition` and `_rank_with_evidence_tiebreak` (shim:1177-1234) only reorder; they do not modify scores.
- `_build_v2_differential_siblings` (router:297) copies `rule.get("score")` into sibling confidence_score. It is read-only.

## Q2. Where `confidence_ceiling` is read and applied

grep of `confidence_ceiling` in labs/comlab/**/*.py, non-test, non-schema:
- shim:40-41 (docstring, "Ceiling clamp ... score is min(score, confidence_ceiling)")
- shim:1033 (docstring)
- shim:1080 `ceiling = rule.confidence_ceiling if rule.confidence_ceiling is not None else _CONFIDENCE_HARD_CAP`
- shim:1081 `return min(score, ceiling)`
- Schema only: schema_v2.py:241 (field) and :292-305 (validator warning for solo rules without a ceiling).

Command: Grep `confidence_ceiling|_override_boost|symptom_prior|_score_rule_raw` over labs/comlab/*.py. No reference to `confidence_ceiling` appears in labs/comlab/comlab/core/fault_atlas_router.py or in the delta_engine.py `apply_rank_score` region.

Order, in call order:
1. Raw engine: `_score_rule_raw` applies the ceiling (shim:1080-1081).
2. `_override_boost` calls `_score_rule_raw` (:875), then adds 0.10 and clamps at 1.0 (:877). The ceiling is applied before the +0.10 and not after.
3. The router lifts L3, L4 and L5 run after the shim returns. None of them reads confidence_ceiling.

Call chain from apps/wired:
- apps/wired/v7/run_suite.py:35 `from wired.composition import diagnose`, called at :275 and :284: `diagnose(raw_inputs, enable_fatal_gates=(tag == "invalid"))`
- apps/wired/wired/composition.py:142 `def diagnose(`
- composition.py:248 `return LabPipelineAggregator(enable_fatal_gates=enable_fatal_gates).process(request)`
- labs/comlab/comlab/core/lab_pipeline_aggregator.py:486 `router_output = self._router.route(sanitized)`
- labs/comlab/comlab/core/fault_atlas_router.py:307 `def route`; :316 `v2_output, diagnostics = _v2_route_case_with_diagnostics(sanitized)`
- labs/comlab/registry/integration_shim.py:1570 module `route_case_with_diagnostics` -> :1470 `RegistryV2Router.route_case_with_diagnostics`
- shim:1507 `s = _score_rule(rule, obs)` -> `_override_boost` (:865) or `_score_rule_raw` (:1022)
- shim:1524-1525 `winner = _apply_competition(scored, obs)`; `ranked = _rank_with_evidence_tiebreak(scored, obs)`
- shim:1538 `return _translate_to_output(winner, payload, non_starter_gate), diagnostics`
- Back in router.route: symptom prior (:364-429), then discriminator (:431-457), then delta (:462-485, only if enabled), then the abstain logic (:502-522).

## Q3. Winner and displayed score after the lifts

- Initial winner: `_apply_competition` (shim:1212-1234) picks the best of each competition_group, then the best across groups. Both use `_rank_with_evidence_tiebreak`, whose sort key is `_tiebreak_key`: `return (-score, -rule.base_weight, rule.rule_id)` (shim:1144), plus an evidence-corroboration promotion inside a band (shim:1186-1209).
- The verdict is built by `_translate_to_output` with `"confidence_score": clamped_score` (shim:1383) and `"confidence": clamped_score` (:1393). This uses the winner tuple, which carries the post-`_score_rule` score.
- After the router's L3 and L4 lifts: `scored_rules.sort(key=lambda r: float(r.get("score", 0.0)), reverse=True)` (router:405, 449). `fault_code` is not changed. The displayed score is `_reported_fault_score(scored_rules, verdict)` (router:412, 455), whose docstring says "the re-ranked score of the rule the verdict names, not of the new top rule" (router:106-115). The sort is score-only, with no base_weight tiebreak.
- The L5 delta path (:477-485) re-sorts by score and re-renders the verdict from `top_rule` (rule_id and score).
- Abstain after the lifts: `winner_score = float(verdict_dict.get("confidence_score", 0.0))` (router:489); `top2_score` is the first rule of a different family (:494-500); then the floor/margin checks (:513-519). `differential_siblings` is built from `scored_rules` scores (:525).

## Q4. Tests pinning scores (path:line, asserted value)

Only matches found by grep near the Q1 function names or on 1.0/0.9/0.95/ceiling:
1. apps/wired/tests/test_t_coma_11_reported_confidence.py:23 `_reported_fault_score(SCORED, {"fault_code": "MF-002", ...}) == 0.90` (SCORED has NS-001 0.95 and MF-002 0.90, lines 14-15)
2. apps/wired/tests/test_t_coma_11_reported_confidence.py:30 `== 0.42` (fallback)
3. apps/wired/tests/test_t_coma_11_reported_confidence.py:33 parametrize `("CASE-013","CF-001",1.0)`, `("CASE-016","CF-001",1.0)`; asserted at :40 `round(v.confidence_score, 4) == confidence`
4. apps/wired/v7/tests/test_c9_health_confirm.py:62 `_score_rule(_rule("NF-001"), obs_healthy) == pytest.approx(0.52)` (the rule at :40 has `confidence_ceiling=None`)
5. apps/wired/v7/tests/test_c9_health_confirm.py:79, :134, :153 `_score_rule(NF-001, obs) == _score_rule_raw(NF-001, obs)`
6. apps/wired/v7/tests/test_c3_control_plausibility.py:71 `_score_rule(_rule("EF-001"), obs) == pytest.approx(0.52)`
7. labs/comlab/tests/unit/test_symptom_prior.py:149 `router_v2._prior_weight == pytest.approx(0.10)`. The file also references `_csv_primary_symptom` at :179. The grep found no score assertions in this file.
8. labs/comlab/tests/unit/test_tag_discriminator.py:38 `router_v2._discriminator_weight == pytest.approx(0.10)`. The grep found no score assertions in this file.
9. labs/comlab/tests/e2e/test_delta_router_wiring.py:182 and :195 `confidence_score == pytest.approx(0.85)`; :274 `== pytest.approx(0.92)`
10. labs/comlab/tests/unit/test_delta_engine.py:176 `promoted == pytest.approx(0.92)`; :372, :385, :397, :410, :453 `sig.confidence == pytest.approx(0.92)`
11. labs/comlab/registry/tests/test_integration_shim.py:312 `verdict["confidence_score"] == pytest.approx(0.92)`. This is `render_ranked_rule` on a synthetic rule with `confidence_ceiling=1.0` (:296) and a passed score of 0.92 (:307).
12. labs/comlab/registry/tests/test_integration_shim.py:407 `out["confidence"] <= 0.85`; :542 `out["confidence"] == pytest.approx(0.80)`
13. labs/comlab/registry/tests/test_charging_system_rules.py:177 `cs_001.confidence_ceiling == 0.85`
14. labs/comlab/registry/tests/test_non_starter_rules.py:428 `(base_weight, confidence_ceiling) == (0.8, 0.9)`
15. labs/comlab/registry/tests/test_ecu_fault_rules.py:313 `(rule.base_weight, rule.confidence_ceiling) == expected[rule.rule_id]`

NOT FOUND: any test that calls `route()` or `diagnose()` and asserts that a symptom-prior, discriminator or `_override_boost` lift stays at or under a rule's confidence_ceiling.
Commands tried:
- Grep for `_override_boost|_reported_fault_score|apply_rank_score|_discriminator|_prior_weight|symptom_prior|max_symptom|confidence_ceiling|SYSTEM_HEALTH_CONFIRMED|enable_delta` (count mode) across labs/comlab and apps/wired tests: 29 files, 188 occurrences.
- The assertion-regex Grep reported above.
- The `_csv_primary_symptom` grep.
Not read: test_abstain_*.py contents, test_integration_shim.py beyond the lines above, and the rest of the 29 files.

## Q5. Probe of the latest v7 run

Newest folder: `ls -t` gave `20261210_112836`, then `20261210_112620`, then `20261210_112420`. There are 107 run folders. The folder holds results.json only.
Registry: 84 rules in labs/comlab/registry/rules/*.json, 46 of them with a non-null confidence_ceiling.
Command: `PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe -B -I -c "<read results.json + rules/*.json, print>"`
Output:
```
total 314 null_verdict 3 code_not_in_registry 10 ceiling_none 264 exceed 16
```
Here ceiling_none counts cases whose winning rule has a null ceiling. A score cannot exceed a null ceiling, so those cases are not counted as exceeding. The test is `confidence_score > ceiling + 1e-9`. The 10 codes not in the registry were counted and skipped; the 9 `ERR-ABORT-001` cases are among them, and the tenth was not identified.
```
case_id fault_code score ceiling
era3_014 NF-001 1.0 0.93
CSV-127 NF-001 1.0 0.93
CSV-128 NF-001 1.0 0.93
EXP-N002 EF-001 1.0 0.9
EXP-N004 EF-001 1.0 0.9
PDF-HI-005 NF-001 1.0 0.93
PDF-HI-010 NF-001 1.0 0.93
REAL-002 NS-001 0.95 0.85
REAL-003 NS-002 0.95 0.85
YAML-PDF_HI_005 NF-001 1.0 0.93
YAML-PDF_HI_010 NF-001 1.0 0.93
YAML-TC1 NF-001 1.0 0.93
case_001 EF-001 1.0 0.9
case_006 NS-004 1.0 0.9
case_014 NF-001 1.0 0.93
case_040 NS-005 1.0 0.9
```
The 16 listed lines are all of them. The per-case lift path (override boost, prior or discriminator) was not traced.
