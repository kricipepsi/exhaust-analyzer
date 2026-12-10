# T-AUD-360: lean_condition vs exhaust_leak winner survey

Branch `audit-T-AUD-360`, HEAD `0058f6db`. Newest run `apps/wired/v7/runs/20261210_015135` (after T-AUD-362 accepted)
reproduces P0/P1: `CASE-012 EL-001 0.951 [('LC-001', 1.0)]`, `CASE-036 EL-001 0.951 [('LC-001', 1.0)]`,
`EXT-205 EL-001 0.951 [('LC-001', 1.0)]`, `CSV-068 NF-002 0.96 []` (task First action).

**Method (two read-only probes; neither writes a file).** From `apps/wired`, with the `run_suite.py:19-31` sys.path
bootstrap, I load the case row with `v7.load_corpus.row_to_raw_inputs(row)` and call
`wired.composition.diagnose(raw_inputs, enable_fatal_gates=False)`. That is the same call as
`apps/wired/v7/run_suite.py:263,284`.
- Probe A wraps `registry.integration_shim.route_case_with_diagnostics` (`integration_shim.py:1567`), the function
  `FaultAtlasRouter.route` calls at `fault_atlas_router.py:316`. It prints `scored_rules[:8]` and `winner_rule_id`
  before any router lift. It also wraps `FaultAtlasRouter.route` to print the router state, and
  `DeltaEngine.apply_rank_score` to print any delta lift.
- Probe B uses the payload captured from the same call. It evaluates each evidence row with the shim's own predicates:
  `_build_observation`, `_check_*_evidence`, `_gating_passes`, `_score_rule_raw`, `_score_rule`,
  `_is_evidence_corroborated` and `_corroboration_count`.

Both probes ran as `PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe - <case ids>` with the script on stdin
(exit 0). The scripts are summarised in the progress note.

## Q1

**Engine `scored_rules` (shim diagnostics, before router lifts): top 8, and `winner_rule_id`.** Probe A output:

```
== CASE-012
  shim winner_rule_id: EL-001
  shim scored_rules top8: [('EL-001', 'exhaust_leak', 0.951), ('LC-001', 'lean_condition', 0.95), ('MF-002', 'misfire', 0.9), ('EF-004', 'ecu_fault', 0.9), ('OV-001', 'overheating', 0.85), ('VL-001', 'vacuum_leak', 0.85), ('SF-008', 'sensor_fault', 0.81), ('LC-003', 'lean_condition', 0.8)]
  shim scored count: 17 verdict: EL-001 0.9510000000000001
== CASE-036
  shim winner_rule_id: EL-001
  shim scored_rules top8: [('EL-001', 'exhaust_leak', 0.951), ('LC-001', 'lean_condition', 0.95), ('MF-002', 'misfire', 0.9), ('EF-004', 'ecu_fault', 0.9), ('OV-001', 'overheating', 0.85), ('VL-001', 'vacuum_leak', 0.85), ('SF-008', 'sensor_fault', 0.81), ('LC-003', 'lean_condition', 0.8)]
  shim scored count: 17 verdict: EL-001 0.9510000000000001
== EXT-205
  shim winner_rule_id: EL-001
  shim scored_rules top8: [('EL-001', 'exhaust_leak', 0.951), ('LC-001', 'lean_condition', 0.95), ('MF-002', 'misfire', 0.9), ('EF-004', 'ecu_fault', 0.9), ('OV-001', 'overheating', 0.85), ('VL-001', 'vacuum_leak', 0.85), ('LC-003', 'lean_condition', 0.8), ('VL-002', 'vacuum_leak', 0.8)]
  shim scored count: 15 verdict: EL-001 0.9510000000000001
```

The engine itself picks EL-001. The router does not flip the winner.

**Observation (Probe B).** All three cases have the same chemistry, DTC and tag:
`obs chem=TIMING_RETARDED dtcs=['P0171'] tags=[LEAN_HISTORY]`. Probe B printed `C3=None C4=None C5=None C6=None C9=None`,
so no override branch of `_score_rule` applies (`integration_shim.py:877-988`), and each score is `_score_rule_raw`.
Trims: CASE-012 `shrtft1 5.0 longft1 12.0`; CASE-036 `8.0 / 18.0`; EXT-205 `8.0 / 10.0`. `map_kpa 30.0` in all three;
`maf 3.8 / 3.5 / 3.8`.

**Evidence rows (Probe B; tier and satisfied flag; observed value in brackets):**

| rule | row | tier | CASE-012 | CASE-036 | EXT-205 |
|---|---|---|---|---|---|
| EL-001 (base 0.851, group exhaust_leak) | chem `EXHAUST_AIR_LEAK` | DEFINITIVE | False | False | False |
| | obd `longft1 ge 10.0` | SUGGESTIVE | True (12.0) | True (18.0) | True (10.0) |
| | dtc any_match `P0171,P0174` | SUGGESTIVE | True | True | True |
| | GATING rows: none. raw = 0.851 + 0.05 + 0.05 | | 0.951 | 0.951 | 0.951 |
| LC-001 (base 0.85, group lean_condition) | chem `LEAN_MIXTURE` | DEFINITIVE | False | False | False |
| | obd `longft1 ge 10.0` | SUGGESTIVE | True | True | True |
| | obd `shrtft1 ge 10.0` | SUGGESTIVE | False (5.0) | False (8.0) | False (8.0) |
| | dtc any_match `P0171,P0174` | SUGGESTIVE | True | True | True |
| | GATING rows: none. raw = 0.85 + 0.05 + 0.05 | | 0.95 | 0.95 | 0.95 |
| LC-002 (base 0.91, group lean_condition) | chem `LEAN_MIXTURE` | **GATING** | **False: gate fails** | **False: gate fails** | **False: gate fails** |
| | chem `TIMING_RETARDED` | SUGGESTIVE | True | True | True |
| | obd `longft1 ge 10.0` | SUGGESTIVE | True | True | True |
| | obd `map_kpa gt 50.0` | SUGGESTIVE | False (30.0) | False (30.0) | False (30.0) |
| | pruned `{'prune_reason': 'chemistry', 'failed_gating_key': 'gas_lab_state'}` | | None | None | None |
| LC-003 (base 0.75, group lean_condition) | chem `LEAN_MIXTURE` | DEFINITIVE | False | False | False |
| | obd `maf lt 3.5` | SUGGESTIVE | False (3.8) | False (3.5) | False (3.8) |
| | obd `longft1 ge 10.0` | SUGGESTIVE | True | True | True |
| | dtc any_match `P0101,P0102` | SUGGESTIVE | False | False | False |
| | GATING rows: none. raw = 0.75 + 0.05 | | 0.8 | 0.8 | 0.8 |

The Context expectation "LC-002 (`longft1 >= 10.0`) should fire" does not hold. LC-002's `longft1` row is satisfied,
but its GATING `LEAN_MIXTURE` chemistry row is not, because the gas lab state is `TIMING_RETARDED`. The GATING row is
intended: `lean_condition.json:65` says "LEAN_MIXTURE is GATING (T-COMA-28, F-C1-2): without lean chemistry the rule
does not fire on normal idle vacuum alone". The T-AUD-342 edge (`shrtft1 >= 10.0`) costs LC-001 one SUGGESTIVE row
(STFT 5-8 %). That leaves LC-001 at 0.95, which is 0.001 below EL-001.

OPEN: why the gas lab state is `TIMING_RETARDED` on near-stoichiometric gas (CASE-012 gas
`hc 20 co 0.06 co2 14.5 o2 0.4 nox 40 lambda 1.01`, from `cases_petrol_v7.csv`). Settle it with Probe A, adding one
print of the gas lab block of the payload that `_build_observation` reads (`integration_shim.py:540`). Then trace that
block back to the GASLab classifier for the same row. The task names no GASLab file, so I did not trace it.

## Q2

**Code that picks the winner** (`labs/comlab/registry/integration_shim.py`):

- `:1133-1141` `_tiebreak_key`: "highest clamped score wins; ties → highest base_weight; ties → lexicographically
  smallest rule_id". It returns `(-score, -rule.base_weight, rule.rule_id)`.
- `:1174-1206` `_rank_with_evidence_tiebreak`: "Sort candidates, then promote corroborated families inside the FT-1
  band." If the top rule is corroborated, it returns the plain sort (`:1183-1184`). If not, a candidate within
  `_EVIDENCE_TIEBREAK_SCORE_BAND` (`:138`, `0.05`) is promoted only when two things are true. The candidate must be
  corroborated, **and** it must have `has_exact_score` (gap `<= _FLOAT_EPSILON`, `:139`, `1e-9`) **or**
  `has_multi_signal_gap` (`_corroboration_count(rule, obs) >= 2`) (`:1194-1201`).
- `:1209-1231` `_apply_competition`: step 4 is "within each `competition_group`, the highest-scoring rule wins". Step 5
  is "across group winners, the highest-scoring wins". Each step calls `_rank_with_evidence_tiebreak` (`:1229`,
  `:1231`). There is no other cross-group step.
- Corroboration hints: `_CHEMISTRY_FAMILY_HINTS` (`:223-240`) has no `TIMING_RETARDED` entry. `:243` maps
  `DTCRoutingTag.LEAN_HISTORY: frozenset({FaultFamily.LEAN_CONDITION})`.

**Step by step with the Q1 numbers (the same for all three cases):**
1. The firing rules include EL-001 0.951, LC-001 0.95 and LC-003 0.8. LC-002 is pruned on its GATING chemistry row (Q1).
2. Step 4. Group `exhaust_leak`: EL-001 (0.951) wins the group. Group `lean_condition`: LC-001 (0.95) is above LC-003
   (0.8), and LC-001 is corroborated (`corr=True`), so the plain sort stands. LC-001 is the group winner.
3. Step 5, across the group winners: the top of the sort is EL-001 0.951. EL-001 is **not** corroborated. Probe B
   printed `implied families: ['lean_condition']` and `EL-001 … corr=False count=0`. So the band check runs.
4. LC-001 is in the band (gap 0.951 − 0.95 = 0.001 ≤ 0.05) and is corroborated (`corr=True`). But the gap 0.001 is
   larger than 1e-9, so it is not an exact score. And `count=1`: only the `LEAN_HISTORY` tag counts, because
   `TIMING_RETARDED` chemistry gives no lean hint. 1 is less than 2, so LC-001 is not promoted.
5. EL-001 wins with 0.951. Only the base_weight difference decides: EL-001 `"base_weight": 0.851`
   (`exhaust_leak.json:37`) against LC-001 `"base_weight": 0.85` (`lean_condition.json:45`). The two rules have the
   same satisfied rows: `longft1 ge 10.0` and `P0171/P0174`, each SUGGESTIVE at `_TIER_BONUS_SUGGESTIVE = 0.05`
   (`:134`).

Note: after T-AUD-354 (`EL-001 longft1 ge 10.0`), EL-001's satisfiable rows are a subset of LC-001's rows. EL-001's
only discriminating row is chem `EXHAUST_AIR_LEAK` DEFINITIVE, and it is False in all three cases.

## Q3

**Router steps for CASE-012 (Probe A, `FaultAtlasRouter.route` state):**

```
router: symptom='' in_prior=False prior=None prior_w=0.1 ctxmod=False disc_w=0.1 delta_v2=False
router: routing_tags=[<DTCRoutingTag.LEAN_HISTORY: 'LEAN_HISTORY'>] -> disc families={'lean_condition'}
```

- Symptom prior (`fault_atlas_router.py:364-429`): skipped, no lift. The CSV row has `triage_csv_primary_symptom ''`,
  so `csv_symptom_v2 and csv_symptom_v2 in self._prior_table` is False.
- **Routing-tag discriminator** (`fault_atlas_router.py:431-457`, formula at `:445`): this is the step that lifts LC-001. The input is the
  DTC lab routing tag `LEAN_HISTORY`, from the stored `P0171`. The config is `tag_discriminator.yaml:26`
  `discriminator_weight: 0.10` and `:29-30` `LEAN_HISTORY: family: lean_condition`. The code applies
  `boosted = min(old_score + self._discriminator_weight, 1.0)` to every scored rule of family `lean_condition`.
  LC-001: 0.95 + 0.10 = 1.05, clamped to **1.0**, so the net lift is +0.05. LC-003 should go from 0.8 to 0.9 by the
  same formula; I did not print the lifted LC-003 score. EL-001 (exhaust_leak) gets no lift and stays at 0.951.
- Delta engine (`:459-485`): it does not run, because the printed state has `delta_v2=False`. The
  `apply_rank_score` wrapper printed no `delta applied` line.

**`_reported_fault_score`** (`fault_atlas_router.py:106-115`):

```python
def _reported_fault_score(scored_rules: list[dict[str, Any]], verdict: dict[str, Any]) -> float:
    """F-C1-10 (T-COMA-11): the re-ranked score of the rule the verdict names, not of the new top rule.
    ...
    code = verdict.get("fault_code")
    for rule in scored_rules:
        if rule.get("rule_id") == code:
            return float(rule.get("score", 0.0))
    return float(verdict.get("confidence_score", 0.0))
```

**Winner and siblings after the lifts.** After the discriminator re-sort (`:447-457`), the verdict keeps `fault_code`
EL-001, and its confidence is `_reported_fault_score`, which is EL-001's own 0.951. The verdict is not rendered again:
only the delta step calls `_v2_render_ranked_rule`. The siblings come from the lifted, re-sorted `scored_rules`
(`_build_v2_differential_siblings`, `:279-300`, called at `:524-528` under `if is_fault:`). That gives the state
reported in results.json: winner EL-001 0.951, first sibling LC-001 1.0. **A sibling outscores the reported winner.**
This is the designed F-C1-10 behaviour (task Context). It occurs on every case where a lift goes to a family other
than the winner's.

Link (not answered here, out of scope): the discriminator clamp of LC-001 to 1.0 is the same router lift that T-AUD-364
(confidence ceiling) examines.

## Q4

**Engine winner (Probe A):**

```
== CSV-068
  shim winner_rule_id: NF-002
  shim scored_rules top8: [('NF-002', 'no_fault', 0.96), ('EL-001', 'exhaust_leak', 0.901), ('EF-004', 'ecu_fault', 0.9), ('LC-001', 'lean_condition', 0.9), ('MF-002', 'misfire', 0.85), ('LC-003', 'lean_condition', 0.8), ('CF-002', 'catalyst_failure', 0.751), ('VL-002', 'vacuum_leak', 0.75)]
== YAML-CSV68
  shim winner_rule_id: NF-002
  shim scored_rules top8: [('NF-002', 'no_fault', 0.96), ('EL-001', 'exhaust_leak', 0.901), ('EF-004', 'ecu_fault', 0.9), ('LC-001', 'lean_condition', 0.9), ('MF-002', 'misfire', 0.85), ('LC-003', 'lean_condition', 0.8), ('CF-002', 'catalyst_failure', 0.751), ('EF-003', 'ecu_fault', 0.75)]
```

**Why NF-002 wins.** Probe B: `obs chem=TIMING_RETARDED dtcs=['P0171']`; gas `hc 10.0 co 0.08 co2 15.2 o2 0.3 nox 35.0
obd_lambda 1.0`; trims `shrtft1 2.0 longft1 -2.0` (CSV-068) and `0.0 / 0.0` (YAML-CSV68).
1. All seven NF-002 rows are GATING, and all seven are satisfied: `hc le 30 True`, `co le 0.1 True (0.08)`,
   `co2 ge 14.5 True`, `o2 le 0.5 True`, `nox le 50 True`, `obd_lambda in_range (0.97, 1.03) True (1.0)`,
   `dtc any_match ['P0171'] True`. Probe B printed `raw=0.96`, which is `base_weight 0.96` and also
   `confidence_ceiling 0.96`.
2. EL-001 (0.901) and LC-001 (0.9) score lower. Their `longft1 ge 10.0` row fails, so each has only the P0171
   SUGGESTIVE row. LC-002 is pruned on its GATING `LEAN_MIXTURE` row, as in Q1.
3. NF-002 is not corroborated (`corr=False`), so the band check runs. The next score is 0.901, a gap of 0.059, which
   is outside the 0.05 band. No candidate is promoted, and NF-002 stands.
4. Router: NF-002 is a no_fault verdict, so `is_fault` is False. The discriminator still changes the lean scores, but
   the confidence update in `:447-457` and the sibling list at `:524-528` both require a detected fault. That is why
   the run shows `NF-002 0.96 []`, with no sibling.

**Case data against the library (`apps/wired/v7/data/cases_petrol_v7.csv:106` CSV-068 and `:258` YAML-CSV68).** Both
rows carry `library_conclusion Ghost_Lean_DTC_False_Trigger`, and CSV-068 has `viability_note 'Gas perfect; false lean
DTC'`. But both rows have `expected_fault_family lean_condition`, `expected_fault_code LC-002` and
`expected_confidence_min 0.90`. The engine's NF-002 agrees with the library conclusion and the note. The expected code
LC-002 does not: it asks for a lean rule on a case that the case's own conclusion calls a false lean DTC.

**Rules that describe a DTC with no matching chemistry.** Search:
`grep -n '"description"' labs/comlab/registry/rules/*.json`, filtered for false, ghost and lone.
- `no_fault.json:115` NF-002: "Clean combustion with false lean DTC: pristine gas and aligned lambda override a lone
  lean-history code when there is no chemical lean consequence". This is the lean version of the ghost-DTC conclusion.
- `misfire.json:216` MF-004: "Ghost misfire — ECU hallucinates P0300 from electrical noise, loose ground, or flywheel
  play despite pristine combustion chemistry".
- `charging_system.json:36` CS-002: "Charging-induced ghost misfire — ECU reports P0300 random misfire on a vehicle
  with a charging-system DTC and clean combustion chemistry…".
- No lean_condition rule describes a false or ghost lean DTC. LC-002 (`lean_condition.json:65`) reads "Lean condition
  with retarded timing … without DTC confirmation". That is the opposite situation: lean chemistry with no DTC.

**NF-002 as it stands after T-AUD-352** (`labs/comlab/registry/rules/no_fault.json:113-180`). The last change is
`459c03c3 fix(T-AUD-352): NF-002 CO edge 0.05 -> 0.10 (S023 healthy lower edge); pin test`.

| row | operator | value | tier | wiki_ref |
|---|---|---|---|---|
| hc | le | 30.0 ppm | GATING | master_gas_guide §2 |
| co (`:127-131`) | le | 0.1 % | GATING | master_gas_guide §2 |
| co2 | ge | 14.5 % | GATING | master_gas_guide §2 |
| o2 | le | 0.5 % | GATING | master_gas_guide §2 |
| nox | le | 50.0 ppm | GATING | master_gas_guide §8.5 |
| obd_lambda | in_range | 0.97 – 1.03 | GATING | master_gas_guide §2 |
| dtc any_match | `P0171` | | GATING | DTC_VOCABULARY §4 |

The rule also has `chemistry_evidence: []`, `base_weight 0.96`, `competition_group no_fault` and
`confidence_ceiling 0.96`.

**Inputs for Cowork's ruling on CK0544.**
- `apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv:347`:
  `CK0544,labs/comlab/registry/rules/no_fault.json,129,co,≤ 0.1,% vol,"NF-002, GATING",W0185,0.1 – 0.3,,MISMATCH,…
  T-AUD-352: now ≤ 0.1 (operator ruling on the T-AUD-317 DISPUTE: at least the S014 analyser MPE 0.06 %; 0.10 is the
  S023 healthy lower edge).`
- W0185 text, `labs/gaslab/wiki/03_five_gases_reference.md:60`: `| Tailpipe, working cat | 0.1 – 0.3 % (legal idle
  limit 0.3 %, cars first used from 1/9/2002) |`. The triage row
  (`apps/wired/audit_tasks/codeaudit/mismatch_triage.csv:49`) cites it as `wiki/03_five_gases_reference.md:60`. The
  file is under `labs/gaslab/`, not `labs/comlab/`.
- Effect on the two ghost cases: their CO is 0.08 %, which passes the current `≤ 0.1` edge. It would have failed the
  old `≤ 0.05` edge. A row built on the W0185 band (`co in_range 0.1–0.3`) would fail both cases, because 0.08 % is
  below that band. So the CK0544 ruling decides whether NF-002 can win CSV-068 and YAML-CSV68 at all. I derived this
  from the printed `co 0.08` and the row operators; I did not run it.
