# T-AUD-396 — EXT-216 sensor override survey

Read-only survey on branch `audit-T-AUD-396`. All paths are from `C:/4DApp/repo`. Probe scripts are outside the
clone, in `C:/4DApp/recheck/T-AUD-396/`. Each probe runs EXT-216 through the suite's own loader
(`v7.load_corpus.row_to_raw_inputs`) and `wired.composition.diagnose`, and wraps one function to print its inputs or
outputs. It changes no behaviour. Run them from `C:/4DApp/repo` with
`PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe -B <probe> EXT-216`.

Baseline run `apps/wired/v7/runs/20261210_140905/results.json`, EXT-216: `SF-002` / `sensor_fault` / `0.95`,
`abstained true`, `abstain_reason "margin"`, sibling `RM-006` / `rich_mixture` / `1.0`. This matches P1.

**Short answer.** Both defects are present, and a third link joins them:
1. Chemistry: GASLab does **not** report `O2_SENSOR_BIASED_LOW` for EXT-216. It reports
   `VACUUM_REGULATOR_DIAPHRAGM_RUPTURE` (Q1). SF-002's chemistry row is therefore unmet.
2. Perception gate leak: the perception detector suppresses the bias verdict (`guard_suppressed=True`,
   `bias_verdict=None`, because λ(chem) 0.7697 < 0.90). The shim still reads the raw `lambda_perception_delta` 0.1803.
   That satisfies SF-002's DEFINITIVE OBD row (`gt 0.05`), so SF-002 fires on that row alone and scores 0.85 + 0.10 = 0.95 (Q2).
3. Winner selection: the shim picks SF-002 (0.95) over RM-006 (0.9). After the shim, the router's routing-tag lift
   (RICH_HISTORY from P0172) raises RM-006 to 1.0. The verdict code is not re-chosen; only the margin abstain sees the
   new order (Q2, Q3).

## Q1

**Chemistry state for P0: `VACUUM_REGULATOR_DIAPHRAGM_RUPTURE`, sample validity `EXTERNAL_O2_SUSPECT`.**

Command: `C:/4DApp/.venv/Scripts/python.exe -B C:/4DApp/recheck/T-AUD-396/probe_gas.py EXT-216`. It wraps
`rule_engine._matching_fault_candidates` and `composition._run_gaslab`. Output (log lines removed):
```
raw gas inputs: {'hc': 650, 'nox': 15, 'co': 5.5, 'co2': 11.0, 'o2': 0.2, 'lambda_measured': 0.82, 'engine_state': 'STABILIZED_IDLE', 'block_test_passed': False}
signature values: {'hc': 650.0, 'co': 5.5, 'co2': 11.0, 'o2': 0.2, 'nox': 15.0, 'lambda': 0.7697}
dna.upstream_o2_type: NARROWBAND confidence: PARTIAL
matched candidates: ['VACUUM_REGULATOR_DIAPHRAGM_RUPTURE', 'GDI_HPFP_INTERNAL_SEAL_LEAK', 'POA_SIGNATURE', 'EGR_STUCK_OPEN', 'VVT_FAILURE', 'INCOMPLETE_OXIDATION']
GASLab payload: chemical_state=VACUUM_REGULATOR_DIAPHRAGM_RUPTURE lambda_chem=0.7697000825934338 lambda_measured=0.82 sample_validity=EXTERNAL_O2_SUSPECT
verdict: SF-002 sensor_fault 0.95 is_fault_detected= True
```

Assignment chain:
- `apps/wired/wired/composition.py:446` `def _run_gaslab(...)` builds the `GasReading` (hc, co, co2, o2, nox) and
  passes `lambda_measured=gas_inputs.get("lambda_measured")` (`composition.py:480`) in the context. It calls
  `process(reading, context)` (`composition.py:486`), then mirrors `chemical_state=_enum_value(gas_payload.chemical_state)` (`composition.py:489`).
- `labs/gaslab/gaslab/process.py:39` `chem_state, validity = classify(`. `lambda_measured` is a pass-through only:
  `process.py:77` `lambda_measured=context.lambda_measured,  # T-FX-7: pass-through to COMLab boundary`.
  `grep -rn "LAMBDA_MISMATCH\|lambda_measured" labs/gaslab/gaslab/*.py` finds no use of the measured λ in
  `rule_engine.py`, and no implementation of RULE_LAMBDA_MISMATCH.
- `labs/gaslab/gaslab/rule_engine.py:91` `_signature_values` matches on `"lambda": lambda_chem(reading)` (the
  Brettschneider λ, 0.7697), not on the measured λ.
- `rule_engine.py:230` `if _signature_matches(sig, values):` keeps each ontology box whose six channels sit inside the
  bounds. `rule_engine.py:467` collects them; `rule_engine.py:478-479`
  `best = min(candidates, key=lambda n: _candidate_rank(n, faults))` / `return ChemicalSignature(best), validity`
  picks the narrowest non-catch-all box (`_specificity`, `rule_engine.py:22`).
- Deciding thresholds for the winner, `labs/gaslab/gaslab/data/gas_lab_ontology.yaml:336-345`
  (`VACUUM_REGULATOR_DIAPHRAGM_RUPTURE`): `hc: { min: 300, max: 20000 }`, `co: { min: 3.0, max: 15.0 }`,
  `co2: { min: 0.0, max: 13.0 }`, `o2: { min: 0.0, max: 0.3 }`, `nox: { min: 0, max: 50 }`,
  `lambda: { min: 0.5, max: 0.85 }  # wiki: GAS_WIKI §7.19 — < 0.85`. All six P0 values sit inside.

Where `O2_SENSOR_BIASED_LOW` is defined:
- Code enum: `labs/gaslab/gaslab/contracts.py:52` `O2_SENSOR_BIASED_LOW = "O2_SENSOR_BIASED_LOW"`.
- Ontology box, `gas_lab_ontology.yaml:259-265`: `hc: { min: 0, max: 100 }`, `co: { min: 0.5, max: 3.0 }`,
  `co2: { min: 13.0, max: 16.0 }`, `o2: { min: 0.0, max: 0.3 }`, `nox: { min: 0, max: 100 }`,
  `lambda: { min: 0.5, max: 1.0 } # wiki: GAS_WIKI §7.14 — < 1.0 (rich)`.
  Wideband recalibration (`rule_engine.py:154-177`): CO 5.0-8.0, λ 0.77-0.85. It applies only when
  `"wideband" in dna.upstream_o2_type.lower()`; EXT-216's DNA is `NARROWBAND` (probe output above).
- Wiki: `labs/gaslab/wiki/05_fault_atlas_part_a.md:105` "λ(chem) **< 1.0 (rich)**", and `:106` "Chemistry λ rich while
  ECU perceives lean — truth-vs-perception mismatch, positive fuel trims on scan tool. `[v2: q6]` expect Δλ ≈
  0.15–0.23 with CO frequently 5–8 %". `labs/gaslab/wiki/04_inter_gas_grammar_validity_gates.md:218`
  "**RULE_LAMBDA_MISMATCH** INDICATES **O2_SENSOR_BIASED_LOW** or **O2_SENSOR_BIASED_HIGH** when Δλ > 0.08".

Can P0 meet that definition?
- **Ontology box (what the code runs): no.** P0 hc 650 > max 100, co 5.5 > max 3.0, co2 11.0 < min 13.0. Only o2 0.2
  and λ(chem) 0.7697 sit inside. The probe's candidate list confirms that `O2_SENSOR_BIASED_LOW` did not match.
- **Measured λ 0.82:** GASLab never reads it for the state (see `process.py:77`). Against the wiki definition,
  0.82 < 1.0 is rich, so the "λ(chem) rich" half is met. The wiki's second half (ECU perceives lean, positive trims) is
  not: freeze-frame trims are −25.0 (P0), and the live trims are `stft_idle_pct -0.7`, `ltft_idle_pct 3.9`
  (probe_router output, Q2).
- **SF-002 against its own source:** the rule text says "gas analyser confirms stoichiometric chemistry (normal
  operation)" (`labs/comlab/registry/rules/sensor_fault.json:54`). The GASLab definition it gates on
  (`sensor_fault.json:57` `"state": "O2_SENSOR_BIASED_LOW"`) is a **rich** box. So the description and the
  chemistry row disagree with each other. A stoichiometric reading would match neither this box nor P0 (λ 0.77 / 0.82).

## Q2

**The shim picks SF-002 at 0.95 because its DEFINITIVE OBD row reads a perception delta that the perception guard had
already suppressed. RM-006 reaches 1.0 only in the router, after the winner is fixed.**

Note: `apps/wired/wired/composition.py` holds none of the selection steps. It only calls
`LabPipelineAggregator(enable_fatal_gates=enable_fatal_gates).process(request)` (`composition.py:248`).
`grep -c "competition_group\|_within_abstain_margin\|confidence_ceiling\|guard_suppressed" apps/wired/wired/composition.py` → `0`.
The router steps are in `labs/comlab/comlab/core/fault_atlas_router.py` (recorded as a soft finding in
`progress_notes/T-AUD-396.blocker.json`).

Scored list. Command: `C:/4DApp/.venv/Scripts/python.exe -B C:/4DApp/recheck/T-AUD-396/probe_router.py EXT-216`.
```
C3 None | C4 None | C5 SENSOR_HEALTH_UNPROVEN_ABSTAIN | C6 None | C9 SYSTEM_HEALTH_CONFIRMED
obd stft_idle_pct -0.7 ltft_idle_pct 3.9
dtc_routing_tags: [<DTCRoutingTag.RICH_HISTORY: 'RICH_HISTORY'>]
SF-002 raw 0.95 | scored 0.95 | report_cap 1.0 | group sensor_fault | ceiling None | base 0.85
RM-006 raw 0.9 | scored 0.9 | report_cap 1.0 | group rich_mixture | ceiling None | base 0.9
shim scored (rule, score, report_cap): [('SF-002', 0.95, 1.0), ('MF-001', 0.901, 1.0), ('MF-003', 0.9, 1.0), ('RM-006', 0.9, 1.0), ('SF-008', 0.88, 0.88), ('CF-003', 0.85, 1.0), ('EF-002', 0.85, 0.9), ('LC-003', 0.8, 1.0), ('RM-002', 0.8, 0.8), ('SF-004', 0.8, 0.8), ('SF-005', 0.7, 0.8), ('SF-006', 0.7, 0.75), ('OV-004', 0.7, 0.7), ('IF-003', 0.47, 0.6)]
router post-lift scored (rule, family, score, reported): [('RM-006', 'rich_mixture', 1.0, 1.0), ('SF-002', 'sensor_fault', 0.95, 0.95), ('MF-001', 'misfire', 0.901, 0.901), ('MF-003', 'misfire', 0.9, 0.9), ('RM-002', 'rich_mixture', 0.9, 0.8), ('SF-008', 'sensor_fault', 0.88, 0.88), ('CF-003', 'catalyst_failure', 0.85, 0.85), ('EF-002', 'ecu_fault', 0.85, 0.85), ('LC-003', 'lean_condition', 0.8, 0.8), ('SF-004', 'sensor_fault', 0.8, 0.8), ('SF-005', 'sensor_fault', 0.7, 0.7), ('SF-006', 'sensor_fault', 0.7, 0.7), ('OV-004', 'overheating', 0.7, 0.7), ('IF-003', 'ignition_fault', 0.47, 0.47)]
final: SF-002 0.95 abstained True margin
ABSTAIN_FLOOR 0.8 ABSTAIN_MARGIN 0.02
```

Step by step:
1. **Perception gate (suppresses, but is not honoured).** `labs/comlab/comlab/core/lab_pipeline_aggregator.py:412`
   `perception_lambda = select_perception_lambda(` takes the OBD λ (0.95) over the measured λ.
   `labs/comlab/comlab/core/perception_contradiction.py:180` `delta = round(normalized_obd_lambda - lambda_chem, ...)`
   gives 0.1803. `perception_contradiction.py:50-51` `_LAMBDA_TRUTH_FILTER_LOW: float = 0.90` /
   `_LAMBDA_TRUTH_FILTER_HIGH: float = 1.10`, and `:186`
   `if lambda_chem < _LAMBDA_TRUTH_FILTER_LOW or lambda_chem > _LAMBDA_TRUTH_FILTER_HIGH:` returns
   `bias_verdict=None, guard_suppressed=True` with the delta kept. The comment there reads "deeply abnormal gas
   chemistry invalidates the sensor-bias comparison; route the chemistry fault family instead of fabricating an O2
   bias verdict". `lab_pipeline_aggregator.py:485` puts this result in the payload as `perception_result`.
   Command `C:/4DApp/.venv/Scripts/python.exe -B C:/4DApp/recheck/T-AUD-396/probe_tiebreak.py EXT-216`:
   ```
   perception_result.guard_suppressed True bias_verdict None | resolved lambda_perception_delta 0.1803
   obd normalized_obd_lambda 0.95
   ```
   The shim's PID resolver ignores the guard: `labs/comlab/registry/integration_shim.py:312`
   `"lambda_perception_delta": (("perception", "lambda_perception_delta"),)`, and `integration_shim.py:438-446`
   (`elif source == "perception":` ... `val = getattr(pr, field)`) reads the field with no check of
   `guard_suppressed` or `bias_verdict`. SF-002's `"perception_flag": "O2_SENSOR_BIASED_LOW"`
   (`sensor_fault.json:85`) is a schema field only (`labs/comlab/registry/schema_v2.py:249`). The shim reads it
   nowhere: `grep -rn "perception_flag" labs/comlab/comlab labs/comlab/registry/*.py` lists only `schema_v2.py:249`.
2. **SF-002 raw score.** Rows (`sensor_fault.json:55-82`): chemistry `O2_SENSOR_BIASED_LOW` DEFINITIVE; OBD
   `lambda_perception_delta gt 0.05` DEFINITIVE; DTC `P0131/P0132 none_present` GATING; `base_weight 0.85`.
   `integration_shim.py:1073` `if not _gating_passes(rule, obs):`: P0172 is not P0131/P0132, so the gate passes. The chemistry row
   is unmet (`_check_chemistry_evidence`, `integration_shim.py:623-627`, needs `obs.chemistry_state == ev.state`;
   obs is `VACUUM_REGULATOR_DIAPHRAGM_RUPTURE`). The OBD row is met: `integration_shim.py:1094`
   `score += _TIER_BONUS_DEFINITIVE` (0.10, `integration_shim.py:133`). 0.85 + 0.10 = 0.95; probe `raw 0.95`.
   Firing predicate (b) holds on the OBD row. A DEFINITIVE chemistry row is not GATING, so its absence does not stop firing.
3. **Sensor override (C2-C9).** `_score_rule` (`integration_shim.py:916`) applied no override to either rule. The
   probe prints `scored == raw` for both. C4/C6 are `None`, and C5 `SENSOR_HEALTH_UNPROVEN_ABSTAIN` is not in
   `c5_decisive`. C9 `SYSTEM_HEALTH_CONFIRMED` changes only NF-001/NF-002. C2 reads `stft_idle_pct`: −0.7 + 3.9 = 3.2,
   not `<= -15.0`, so `c2_state` is not TRUE_RICH and RM-001/003/004 return `None` (they are absent from the list).
4. **Ceiling.** Both rules have `confidence_ceiling None`. `integration_shim.py:1116-1117`
   `ceiling = rule.confidence_ceiling if rule.confidence_ceiling is not None else _CONFIDENCE_HARD_CAP` /
   `return min(score, ceiling)` leaves 0.95 and 0.9. Report caps are both 1.0 (`integration_shim.py:1561`).
5. **RM-006 shim score 0.9.** `labs/comlab/registry/rules/rich_mixture.json:210-223`: one chemistry row
   `VACUUM_REGULATOR_DIAPHRAGM_RUPTURE` GATING, `base_weight 0.9`. A GATING row earns no bonus
   (`integration_shim.py:1058` docstring "GATING evidence is counted only as a precondition"), so 0.9.
6. **Competition group.** `integration_shim.py:1268`
   `group_winners.append(_rank_with_evidence_tiebreak(group_members, obs)[0])`: sensor_fault → SF-002 (0.95),
   rich_mixture → RM-006 (0.9). `integration_shim.py:1270` `return _rank_with_evidence_tiebreak(group_winners, obs)[0]`
   → SF-002. The evidence tiebreak (`integration_shim.py:1213-1245`) can promote a corroborated rule within
   `_EVIDENCE_TIEBREAK_SCORE_BAND: float = 0.05` (`:138`) only if `has_exact_score or has_multi_signal_gap`
   (`:1236-1238`, `_corroboration_count(rule, obs) >= 2`). Probe_tiebreak:
   ```
   chem hint for VACUUM_REGULATOR_DIAPHRAGM_RUPTURE -> None
   implied families: ['rich_mixture']
   SF-002 corroborated False count 0
   RM-006 corroborated True count 1
   ```
   RM-006 is 0.05 behind (in band) with count 1, so it is not promoted. `_CHEMISTRY_FAMILY_HINTS` has no entry for
   `VACUUM_REGULATOR_DIAPHRAGM_RUPTURE`. Only the RICH_HISTORY tag (`integration_shim.py:244`) counts.
   `integration_shim.py:1577` `reported = (winner[0], min(winner[1], caps[winner[0].rule_id]))` → SF-002 0.95.
7. **Router lift after the winner is fixed.** `fault_atlas_router.py:449`
   `lift_families = _discriminator_families(_v2_routing_tags, self._discriminator_table)`.
   `labs/comlab/comlab/config/tag_discriminator.yaml:35-36` `RICH_HISTORY:` / `family: rich_mixture`. Then
   `fault_atlas_router.py:453` `boosted = min(old_score + self._discriminator_weight, 1.0)` (weight 0.10, per the router's
   startup log "loaded 16 tag-discriminator mappings (weight=0.10)") lifts RM-006 0.9 → 1.0 and RM-002 0.8 → 0.9
   (reported 0.8, capped). The list is re-sorted. `fault_atlas_router.py:463` updates only the confidence of the rule the
   verdict already names (`_reported_fault_score`), so `fault_code` stays SF-002. The delta-v2 re-render that could
   change it (`fault_atlas_router.py:470`) is off: `enable_delta_v2: bool = False`
   (`lab_pipeline_aggregator.py:97`), and `composition.py:248` passes no value.
8. **Margin.** `fault_atlas_router.py:498` `winner_rule_id = str(verdict_dict.get("fault_code", ""))` = SF-002.
   `:506-507` take the first rule of another family in the re-sorted list as `top2_score`: RM-006 at 1.0.
   `:525` `elif top2_score is not None and _within_abstain_margin(winner_score, top2_score):`, where `:96-98`
   `return winner_score - runner_up_score <= ABSTAIN_MARGIN + _MARGIN_EPSILON` gives 0.95 − 1.0 = −0.05 ≤ 0.02 → `:527` `abstain_reason = "margin"`.
   The siblings (`:533`) come from the re-sorted list, so RM-006 shows at 1.0 above a 0.95 winner.

## Q3

**`abstained True / "margin"` changes no verdict field. The verdict still says `is_fault_detected True`, fault code SF-002 and
the SF-002 headline. Only the UI's framing changes. `run_suite.py` ignores the abstain flag.**

- Verdict fields come from the shim winner: `integration_shim.py:1414` `"is_fault_detected": not no_fault_winner,`,
  `:1415` `"fault_code": rule.rule_id,`, `:1418` `"display_headline": rule.description[:140],`. The router then sets
  only `verdict_dict["abstained"] = abstained` / `verdict_dict["abstain_reason"] = abstain_reason`
  (`fault_atlas_router.py:529-530`). It leaves `is_fault_detected`, `fault_code` and `display_headline` as they were. The P1
  row shows `"is_fault_detected": true`, `"fault_code": "SF-002"`, `"display_headline": "Upstream O2 sensor slow/lazy
  response — biased low: gas analyser confirms stoichiometric chemistry (normal operation) while the O2 voltage i"`.
- UI: `apps/ui/app.py:970` `if verdict.abstained:`. For a reason other than `no_rule`, `:975`
  `st.info("ℹ️ No single confident verdict — top candidates:")` and `:976-977`
  `reason_str = "below floor" if verdict.abstain_reason == "floor" else "within margin"` →
  "Reason: candidates are within margin". The top card still prints `{verdict.fault_code} — {verdict.fault_name}`
  (`app.py:984`, "neutrally" styled, `dx-card-top2`), then the siblings. The user sees SF-002 first, framed as one of
  several candidates.
- `apps/wired/v7/run_suite.py`: `grep -c "abstain" apps/wired/v7/run_suite.py` → `0`. `score_case`
  (`run_suite.py:94`) reads `is_fault_detected`, `fault_code`, `fault_family` and `confidence_score` only. An abstained verdict
  is scored as a named fault: `run_suite.py:162-168` maps `is_fault_detected True` to `actual_state = "named_fault"`.
  EXT-216's oracle (`expected_fault_family no_fault`, `expected_fault_code NF-001`,
  `expected_state insufficient_evidence`, conf 0.90-1.00, `expected_perception_gap false`) gives
  `fault_family FAIL, fault_code FAIL, state FAIL, confidence PASS, perception_gap PASS` (P1 row). The
  `perception_gap` PASS comes from `run_suite.py:184` `actual_pg = (pa.get("o2_sensor_bias_verdict") is not None)`,
  which is `None` here because the bias verdict was suppressed.

## Q4

**0 cases get `O2_SENSOR_BIASED_LOW` from GASLab, so the literal Q1-state cut is empty. 9 cases get EXT-216's actual
state `VACUUM_REGULATOR_DIAPHRAGM_RUPTURE`, all with measured λ outside 0.97-1.03; 2 of those end with `SF-`
(both SF-002, both margin-abstained).**

Command: `PYTHONDONTWRITEBYTECODE=1 timeout -k 10 280 C:/4DApp/.venv/Scripts/python.exe -B C:/4DApp/recheck/T-AUD-396/probe_corpus.py`.
It runs every row of `apps/wired/v7/data/cases_petrol_v7.csv` with `enable_fatal_gates=(tag == "invalid")`, as
`run_suite.py:275` does. Measured λ is GASLab's `lambda_measured` pass-through.
```
cases in CSV: 314 | diagnosed: 311 | raised: 3

[O2_SENSOR_BIASED_LOW] cases with state: 0 | lambda_measured absent: 0 []
  with measured lambda <0.97 or >1.03: 0 -> []
  of those with SF- verdict: 0 -> []

[VACUUM_REGULATOR_DIAPHRAGM_RUPTURE] cases with state: 9 | lambda_measured absent: 0 []
  with measured lambda <0.97 or >1.03: 9 -> [('CSV-100', 0.75), ('EXP-N002', 0.84), ('EXP-N003', 0.75), ('EXP-N030', 0.82), ('EXT-216', 0.82), ('EXT-227', 0.86), ('PDF-HI-001', 0.8692), ('YAML-CSV100', 0.7), ('YAML-PDF_HI_001', 0.8692)]
  of those with SF- verdict: 2 -> [('CSV-100', 'SF-002', 'margin'), ('EXT-216', 'SF-002', 'margin')]
```
The 3 raised cases are excluded from every count above (population 311). Their ids were not printed.
`OPEN:` which 3 cases raised. Settle with the same probe plus `print(r["case_id"])` in the `except` branch.

Same run, all SF-002 verdicts (the population the Q2 perception leak reaches):
```
[SF-002 verdicts] 12:
   era2_008 chem SAMPLE_INVALID lm 1.01 lc 0.9414 bias None guard False delta 0.058552 abst True margin
   CASE-010 chem SAMPLE_INVALID lm 0.96 lc 0.9561 bias None guard False delta 0.093869 abst False None
   CASE-045 chem SAMPLE_INVALID lm None lc 0.9125 bias None guard False delta 0.087451 abst False None
   CSV-100 chem VACUUM_REGULATOR_DIAPHRAGM_RUPTURE lm 0.75 lc 0.7118 bias None guard True delta 0.238204 abst True margin
   CSV-117 chem POA_SIGNATURE lm 1.0 lc 0.9179 bias None guard False delta 0.08215 abst False None
   EXP-N014 chem POA_SIGNATURE lm 0.94 lc 0.8983 bias None guard True delta 0.151741 abst False None
   EXP-N018 chem POA_SIGNATURE lm 0.88 lc 0.8637 bias None guard True delta 0.086283 abst False None
   EXP-N023 chem SAMPLE_INVALID lm 1.01 lc 0.9414 bias None guard False delta 0.058552 abst False None
   EXT-216 chem VACUUM_REGULATOR_DIAPHRAGM_RUPTURE lm 0.82 lc 0.7697 bias None guard True delta 0.1803 abst True margin
   MECH-001 chem POA_SIGNATURE lm 0.99 lc 0.8731 bias None guard True delta 0.12691 abst False None
   MECH-005 chem POA_SIGNATURE lm 0.98 lc 0.9175 bias None guard False delta 0.082465 abst False None
   case_044 chem POA_SIGNATURE lm 1.0 lc 0.7323 bias None guard True delta 0.26766 abst False None
```
In all 12, SF-002's chemistry row (`O2_SENSOR_BIASED_LOW`) is unmet and `bias_verdict` is `None`. In 6 of them
(`guard True`: CSV-100, EXP-N014, EXP-N018, EXT-216, MECH-001, case_044) the perception guard had suppressed the
comparison. This is a survey cut, not a ruling. Whether each SF-002 verdict is right against its oracle is not
printed here. `OPEN:` per-case oracle outcome. Settle with the `outcome`/`dimensions` fields of those 12 ids in
`apps/wired/v7/runs/20261210_140905/results.json`.
