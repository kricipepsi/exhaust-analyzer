# T-AUD-377 — no_fault confidence survey

Read-only survey on branch `audit-T-AUD-377`, HEAD `6de5f1d17ff8c0812dc3327413403691215a5e67`. Nothing was edited. The one
suite run wrote `apps/wired/v7/runs/20261210_102901/results.json` (gitignored, `.gitignore:58: apps/wired/v7/runs/`).

Short answer: the engine gives NO `OPTIMAL_HEALTH` on any of the 20 no_fault oracles. It gives `NF-001` (17), `NF-002`
(2) or `SF-002` (1), at confidence 0.93-1.0. All 20 cases fail both fault_code and confidence. The oracle rows pin a
low-confidence sentinel (`OPTIMAL_HEALTH`, max 0.35/0.3). The wiki says the engine certifies health only when
NF-001/NF-002 fires.

## Q1

**Engine output on the 20 no_fault oracles.**

Command (from `apps/wired/v7`):
```
PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python run_suite.py
```
Summary output (excerpt):
```
Total Cases Run: 314
Accuracy Cases: 94/294 passed (31.97%)
  no_fault                 : 0/20 passed (0.00%)
Written results to untracked results file: C:\4DApp\repo\apps\wired\v7\runs\20261210_102901\results.json
```

Extraction (from the repo root): read `results.json` and keep the rows whose CSV `expected_fault_family=='no_fault'`.
```
C:/4DApp/.venv/Scripts/python -I -c "import json,csv,collections; d=json.load(open('apps/wired/v7/runs/20261210_102901/results.json',encoding='utf-8')); nf={r['case_id']:r for r in csv.DictReader(open('apps/wired/v7/data/cases_petrol_v7.csv',encoding='utf-8')) if r['expected_fault_family']=='no_fault'}; ..."
```
Columns: family, fault_code, is_fault_detected, confidence, outcome, then the dimensions fault_family / fault_code /
state / confidence / perception_gap / demotion_note_contains, then oracle max. All 20 rows are `tag=viable`,
`accuracy_excluded=False`. Every oracle expects `OPTIMAL_HEALTH`, `insufficient_evidence`, min 0.0.

| case_id | family | code | fault? | conf | outcome | fam | code | state | conf | pgap | demot | oracle max |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| era3_014 | no_fault | NF-001 | False | 1.0 | FAIL | PASS | FAIL | PASS | FAIL | PASS | NA | 0.35 |
| CASE-009 | no_fault | NF-001 | False | 0.93 | FAIL | PASS | FAIL | PASS | FAIL | PASS | NA | 0.35 |
| CSV-001 | no_fault | NF-001 | False | 0.93 | FAIL | PASS | FAIL | PASS | FAIL | PASS | NA | 0.35 |
| CSV-005 | no_fault | NF-001 | False | 0.93 | FAIL | PASS | FAIL | PASS | FAIL | PASS | NA | 0.35 |
| CSV-068 | no_fault | NF-002 | False | 0.96 | FAIL | PASS | FAIL | PASS | FAIL | PASS | NA | 0.35 |
| CSV-127 | no_fault | NF-001 | False | 1.0 | FAIL | PASS | FAIL | PASS | FAIL | PASS | NA | 0.35 |
| CSV-128 | no_fault | NF-001 | False | 1.0 | FAIL | PASS | FAIL | PASS | FAIL | PASS | NA | 0.35 |
| EXT-216 | sensor_fault | SF-002 | True | 0.95 | FAIL | FAIL | FAIL | FAIL | FAIL | PASS | NA | 0.35 |
| EXT-220 | no_fault | NF-001 | False | 0.93 | FAIL | PASS | FAIL | PASS | FAIL | PASS | NA | 0.35 |
| EXT-231 | no_fault | NF-001 | False | 0.93 | FAIL | PASS | FAIL | PASS | FAIL | PASS | NA | 0.35 |
| PDF-HI-005 | no_fault | NF-001 | False | 1.0 | FAIL | PASS | FAIL | PASS | FAIL | FAIL | NA | 0.35 |
| PDF-HI-010 | no_fault | NF-001 | False | 1.0 | FAIL | PASS | FAIL | PASS | FAIL | FAIL | NA | 0.35 |
| YAML-CSV1 | no_fault | NF-001 | False | 0.93 | FAIL | PASS | FAIL | PASS | FAIL | PASS | NA | 0.35 |
| YAML-CSV5 | no_fault | NF-001 | False | 0.93 | FAIL | PASS | FAIL | PASS | FAIL | PASS | NA | 0.35 |
| YAML-CSV68 | no_fault | NF-002 | False | 0.96 | FAIL | PASS | FAIL | PASS | FAIL | PASS | NA | 0.35 |
| YAML-PDF_HI_005 | no_fault | NF-001 | False | 1.0 | FAIL | PASS | FAIL | PASS | FAIL | PASS | NA | 0.35 |
| YAML-PDF_HI_010 | no_fault | NF-001 | False | 1.0 | FAIL | PASS | FAIL | PASS | FAIL | PASS | NA | 0.35 |
| YAML-TC1 | no_fault | NF-001 | False | 1.0 | FAIL | PASS | FAIL | PASS | FAIL | PASS | NA | 0.35 |
| case_014 | no_fault | NF-001 | False | 1.0 | FAIL | PASS | FAIL | PASS | FAIL | NA | NA | 0.3 |
| case_028 | no_fault | NF-001 | False | 0.93 | FAIL | PASS | FAIL | PASS | FAIL | NA | NA | 0.3 |

**Count by engine fault_code** (same command, printed Counter): `Counter({'NF-001': 17, 'NF-002': 2, 'other:SF-002': 1})`
over 20 rows.

| engine fault_code | count | confidences printed |
|---|---|---|
| NF-001 | 17 | 0.93 (8), 1.0 (9) |
| NF-002 | 2 | 0.96 (CSV-068, YAML-CSV68) |
| OPTIMAL_HEALTH | 0 | — |
| other | 1 | SF-002 at 0.95 (EXT-216) |

P1 is confirmed: CSV-068 and YAML-CSV68 give `NF-002` at 0.96, with fault_family and state PASS and confidence FAIL.
The same rows also fail fault_code (`NF-002` is not `OPTIMAL_HEALTH`). P1 does not list that dimension.

## Q2

**Confidence path for one NF-001 case, one NF-002 case and the OPTIMAL_HEALTH branch.**

Probe (read-only, in-process wrappers, no file written), run from `apps/wired/v7`. It wraps
`registry.integration_shim._score_rule_raw`, `_override_boost` and `_health_confirmation_state`, then calls
`run_suite.diagnose(run_suite.row_to_raw_inputs(row))`:
```
CSV-001 NF-001 0.93 False False HIGH_ASSURANCE
    [('_health_confirmation_state', 'None'), ('_score_rule_raw', 'NF-001', 0.93), ('_score_rule_raw', 'NF-002', None)]
case_014 NF-001 1.0 False False HIGH_ASSURANCE
    [('_health_confirmation_state', 'SYSTEM_HEALTH_CONFIRMED'), ('_score_rule_raw', 'NF-001', None), ('_override_boost', 'NF-001', 1.0), ('_override_boost', 'NF-002', None)]
CSV-068 NF-002 0.96 False False HIGH_ASSURANCE
    [('_health_confirmation_state', 'None'), ('_score_rule_raw', 'NF-001', None), ('_score_rule_raw', 'NF-002', 0.96)]
```
(Columns: case, fault_code, confidence_score, is_fault_detected, abstained, processing_confidence_rating.)

### Step by step

1. **Rule weights.** `labs/comlab/registry/rules/no_fault.json:89` `"base_weight": 0.93,` and `:91`
   `"confidence_ceiling": 0.93,` (NF-001). `:178` `"base_weight": 0.96,` and `:180` `"confidence_ceiling": 0.96,` (NF-002).
2. **Override dispatch.** `labs/comlab/registry/integration_shim.py:880` `def _score_rule(...)`. Health override at
   `:959-964`:
   `if c9_state == HealthConfirmationState.SYSTEM_HEALTH_CONFIRMED:` / `if rule.rule_id in ["NF-001", "NF-002"]:` /
   `... return _override_boost(rule, obs)`. C6 prune at `:951-956`: `if rule.rule_id in ["NF-001", "NF-002"]: return None`.
   Otherwise the fallthrough is `:991` `return _score_rule_raw(rule, obs)`.
3. **Raw score and ceiling.** `integration_shim.py:1040` `score = rule.base_weight`. NF rows are GATING, and GATING
   adds no bonus (`:1034-1035`). Clamp at `:1080-1081`:
   `ceiling = rule.confidence_ceiling if rule.confidence_ceiling is not None else _CONFIDENCE_HARD_CAP` /
   `return min(score, ceiling)`.
   - **CSV-001 (NF-001 0.93):** C9 state `None`, so the score is raw: base_weight 0.93 clamped at 0.93.
   - **CSV-068 (NF-002 0.96):** C9 state `None`, so the score is raw: base_weight 0.96 clamped at 0.96.
4. **C9 lift above the ceiling.** `integration_shim.py:876-877`:
   `score_to_boost = raw_score if raw_score is not None else rule.base_weight` / `return min(score_to_boost + 0.10, 1.0)`.
   This path does not apply the rule's `confidence_ceiling`.
   - **case_014 (NF-001 1.0):** C9 `SYSTEM_HEALTH_CONFIRMED`, raw score `None`, so the boost starts at base_weight
     0.93: 0.93 + 0.10 = 1.03, clamped to 1.0. That is above NF-001's 0.93 ceiling. The engine gives 1.0 on 9 of the
     17 NF-001 cases (Q1). The same probe on the other eight (era3_014, CSV-127, CSV-128, PDF-HI-005, PDF-HI-010,
     YAML-PDF_HI_005, YAML-PDF_HI_010, YAML-TC1) printed `('_health_confirmation_state', 'SYSTEM_HEALTH_CONFIRMED'),
     ('_override_boost', 'NF-001', 1.0)` for each one. So all 9 cases at 1.0 come from the C9 lift, and all 8 cases at 0.93
     are the raw ceiling. The probe on CASE-009, CSV-005, EXT-220, EXT-231, YAML-CSV1, YAML-CSV5 and case_028 printed
     `('_health_confirmation_state', 'None'), ('_score_rule_raw', 'NF-001', 0.93)` for each one. The lift above a rule's ceiling is row T-AUD-364 (out of scope
     here).
5. **Verdict build.** `integration_shim.py:1376-1378`:
   `no_fault_winner = rule.fault_family == FaultFamily.NO_FAULT` / `"is_fault_detected": not no_fault_winner,`.
   `:1379` `"fault_code": rule.rule_id,`. `:1383` `"confidence_score": clamped_score,`.
   `:1389` `confidence_rating = "HIGH_ASSURANCE" if clamped_score >= 0.80 else "DEGRADED_ASSURANCE"`.
6. **Router lifts (comlab).** `labs/comlab/comlab/core/fault_atlas_router.py:316` calls
   `_v2_route_case_with_diagnostics(sanitized)`. The symptom prior (`:408-415`) and the discriminator (`:452-456`)
   write `confidence_score` only under `if scored_rules and v2_output.get("diagnostic_verdict", {}).get("is_fault_detected"):`.
   An NF winner has `is_fault_detected=False`, so neither lift changes its confidence. Delta v2 (`:462-485`) re-renders
   only when `self._enable_delta_v2` is set and `DeltaEngine.apply_rank_score` promotes the matching target family.
   The probe shows no change (shim value == final value on all three cases).
7. **Abstain.** `fault_atlas_router.py:513-519`: the floor and margin checks run only `elif is_fault:`, so NF winners
   never abstain (probe: `abstained False`).
8. **Calibration step.** None exists in code. `grep -rln "calibrat" labs/comlab/comlab labs/comlab/registry apps/wired/wired --include=*.py`
   prints only `fault_atlas_router.py`. There the word appears only in the comments at `:39-41` (the wiki citation for
   `ABSTAIN_FLOOR`/`ABSTAIN_MARGIN`). No code rescales the score.
9. **Aggregator and composition.** `apps/wired/wired/composition.py:247-248`
   `with span("comlab.process"):` / `return LabPipelineAggregator(enable_fatal_gates=enable_fatal_gates).process(request)`.
   Composition does not read or write confidence (`grep -n "confidence_score\|calibrat" apps/wired/wired/composition.py`
   prints nothing). `labs/comlab/comlab/core/lab_pipeline_aggregator.py:486` `router_output = self._router.route(sanitized)`.
   `:165-169` maps the score to the tier band only (probe: `HIGH_ASSURANCE`).

### OPTIMAL_HEALTH

No Q1 case produced `OPTIMAL_HEALTH` (Q1 count 0), so the task's "one OPTIMAL_HEALTH case of Q1" does not exist.
The code path is quoted below. A live example from outside the no_fault population: the same run's `results.json`
has 1 `OPTIMAL_HEALTH` verdict in 314 cases, printed as `1 [('CASE-043', 0.0, True, 'no_rule')]` (case, confidence,
abstained, reason). The CSV oracle for CASE-043 is `invalid_input`, empty code, `tag=invalid`. Command:
`python -I -c "...[r for r in d['results'] if r['verdict'] and r['verdict'].get('fault_code')=='OPTIMAL_HEALTH']..."`.
- Sentinel, `integration_shim.py:147` `_NO_FAULT_FAULT_CODE: str = "OPTIMAL_HEALTH"`. It is emitted only on
  `elif winner is None:` (`:1350`), with `:1357` `"confidence_score": 0.0,` and `:1362` `confidence_rating = "HIGH_ASSURANCE"`.
- `fault_atlas_router.py:508-512`: `elif not scored_rules:` / `# T-COMA-6 (F-C1-1): no rule fired, not even
  NF-001/NF-002, so the evidence does not certify a healthy car: keep the no-fault verdict and abstain.` /
  `abstained = True` / `abstain_reason = "no_rule"`. The aggregator then gives `LOW_CERTAINTY`
  (`lab_pipeline_aggregator.py:163-164`).

## Q3

**How `apps/wired/v7/run_suite.py` scores a no_fault oracle.**

- fault_code, `run_suite.py:157-158`:
  `if expected_code and expected_code.lower() != "null":` /
  `outcomes["fault_code"] = "PASS" if actual_code.lower() == expected_code.lower() else "FAIL"`.
  This is a case-insensitive exact match. `OPTIMAL_HEALTH` does **not** accept `NF-001` or `NF-002`. There is no
  family alias or prefix rule.
- confidence, `run_suite.py:171-178`:
  `c_min = float(expected_conf_min_str)` / `c_max = float(expected_conf_max_str)` /
  `outcomes["confidence"] = "PASS" if c_min <= actual_confidence <= c_max else "FAIL"`, with
  `actual_confidence = verdict.get("confidence_score", 0.0)` (`:150`). The no_fault oracles have a band of 0.0-0.35 or
  0.0-0.3, so 0.93/0.96/1.0 fail.
- state, `run_suite.py:161-163`: `if not actual_is_fault:` / `actual_state = "insufficient_evidence"`. Any NF winner
  (`is_fault_detected=False`) passes `insufficient_evidence`. The scorer has no separate "healthy" state.
- outcome, `run_suite.py:309`: `outcome = "PASS" if all(val != "FAIL" for val in outcomes.values()) else "FAIL"`,
  so one FAIL dimension fails the case.

**Which Q1 failures are code and which are confidence** (from the Q1 table):
- 19 of 20 (all NF-001/NF-002 cases) fail **both** fault_code (NF-00x ≠ OPTIMAL_HEALTH) and confidence
  (0.93-1.0 > max). They pass fault_family and state. If either dimension alone were changed, the case would still fail.
- PDF-HI-005 and PDF-HI-010 (2 of the 19) also fail **perception_gap**, which is unrelated to code or confidence.
- EXT-216 (1 of 20) is a real misclassification: `sensor_fault`/`SF-002`/`is_fault_detected=True` at 0.95. It fails
  fault_family, fault_code, state and confidence. A code or confidence ruling does not fix it.

## Q4

**Each statement of what code or confidence a healthy verdict carries.** Claim ids are looked up by `(file, line)` in
`apps/wired/audit_tasks/labaudit/comlab_wiki_claims.csv` and `comlab_docs_claims.csv` with
`PYTHONIOENCODING=utf-8 C:/4DApp/.venv/Scripts/python -I -c "import csv; ..."`. The command matched on the exact
lines below plus any row with `OPTIMAL`/`NF-0`/`no_fault` in quantity, value or condition. It printed only `CW0237`
(05:114, "fuel trim within authority band ±5 % | OPTIMAL_HEALTH") and `CW0382` (09:79, "abstain floor inert count |
0 count | 297 V3 cases"). Neither register row records the code/confidence claim itself. "none" below means no
claim row for that statement.

| # | source | quote | claims | claim id |
|---|---|---|---|---|
| W1 | `labs/comlab/wiki/06_fault_atlas_families.md:111-112` | "**no_fault** {#CONCEPT_FAM_NOFAULT} — `OPTIMAL_HEALTH` sentinel; the verdict when no row scores above zero. KG: `no_fault.json`." | code `OPTIMAL_HEALTH`, emitted on no-fire | none |
| W2 | `labs/comlab/wiki/06_fault_atlas_families.md:156` | "**CONCEPT_FAM_NOFAULT** — Optimal health sentinel diagnostic family. Consumer: `registry/rules/no_fault.json` (v2; the v1 KG file is deleted)." | family is a sentinel; consumer is the NF rule file | none |
| W3 | `labs/comlab/wiki/09_calibration_confidence.md:78-79` | "A run where no rule fires at all keeps the no-fault verdict and abstains with reason `no_rule` (T-COMA-6, F-C1-1). The engine certifies health only when NF-001/NF-002 fires." | certified health = code NF-001/NF-002 (rule-scored, so 0.93/0.96 by `no_fault.json:89-91,178-180`); no-fire = OPTIMAL_HEALTH + abstain | none for this claim (CW0382 is the same line, other quantity) |
| W4 | `labs/comlab/wiki/07_pipeline_stages.md:121` | "If no row scores above zero → `OPTIMAL_HEALTH`." | code `OPTIMAL_HEALTH` on no-fire | none |
| W5 | `labs/comlab/wiki/05_fault_taxonomy.md:72` | "\| `no_fault` \| 2 \| NF-001..NF-002 \|" | the family's codes are NF-001, NF-002 | none |
| W6 | `labs/comlab/wiki/05_fault_taxonomy.md:114` | "\| OPTIMAL_HEALTH \| optimal_health \| no_fault \| ALL \| NORMAL_OPERATION \| within ±5 % \| none \|" | v1 code `OPTIMAL_HEALTH` (table of v1 ERR- ids) | CW0237 (trim band, not the code) |
| W7 | `labs/comlab/wiki/05_fault_taxonomy.md:141` | "\| NORMAL_OPERATION \| OPTIMAL_HEALTH \|" (section header `:136` "RETIRED (v1 ids, kept as history)") | retired v1 routing | none |
| D1 | `labs/comlab/registry/docs/REGISTRY_AUDIT.md:46` | "\| `no_fault` \| `no_fault.json` \| OPTIMAL_HEALTH \| 1 \|" | registry maps no_fault.json to OPTIMAL_HEALTH (1 rule) | none |
| D2 | `labs/comlab/registry/docs/REGISTRY_AUDIT.md:165` | "\| OPTIMAL_HEALTH \| no_fault \| Handled as sentinel in router, not via registry \|" | OPTIMAL_HEALTH is not a registry rule | none |
| C1 | `labs/comlab/registry/integration_shim.py:58-59` (docstring) | "On no-fire, return the v1 no-fault sentinel: ``fault_code = "OPTIMAL_HEALTH"``, ``fault_family = "no_fault"``" | no-fire = OPTIMAL_HEALTH, confidence 0.0 (`:1356`) | n/a (code) |
| O1 | `apps/wired/v7/tests/test_oracle_repin.py:9` | "5. ERR-ABORT-* rows (if any) and OPTIMAL_HEALTH / no_fault rows are protected" | v7 oracle rows for no_fault are frozen | n/a (test) |
| O2 | `apps/wired/v7/tests/test_oracle_repin.py:159-163` | "if code == 'OPTIMAL_HEALTH' or family == 'no_fault': ... assert conf_max <= 0.5" | v7 oracle confidence for any no_fault row must be ≤ 0.5 (low sentinel) | n/a (test) |
| O3 | `apps/wired/v7/tests/test_oracle_repin.py:36` | "# T-AUD-376: CSV-068 and YAML-CSV68 left this set; their oracle is no_fault (false lean DTC, T-AUD-368 ruling)." | CSV-068 pair is a no_fault oracle | n/a (test) |

The v7 oracle doc `apps/wired/v7/ORACLE_TRIAGE_2026-06-30.md` states no healthy code or confidence:
`grep -n -i "0\.35\|sentinel\|OPTIMAL\|insufficient_evidence" apps/wired/v7/ORACLE_TRIAGE_2026-06-30.md` prints
nothing. `OPEN:` the origin of the 0.35/0.3 bands. `labs/comlab/registry/tools/build_corpus.py` sets no no_fault band
(`grep -n "confidence_max" labs/comlab/registry/tools/build_corpus.py` shows only `:362` `"0.90"`, and that line is not
no_fault). `git log -S"0.35" --oneline -- apps/wired/v7/data/cases_petrol_v7.csv` (from `C:/4DApp/repo`) prints
`c4ed3920 T-AUD-376: ghost-lean oracles CSV-068, YAML-CSV68 -> no_fault/OPTIMAL_HEALTH ...` and
`8463d217 4DLabV2 — published build (2026-07-19, theme pin)`. The band has been in the corpus since the initial import,
and no commit gives its rationale. It stays `OPEN:`: no command in this clone settles it. It is settled only in the
pre-import 4DLab history (`git log -S"0.35" -- <v7 corpus path>` in that repo), which is not available here.

### Contradictions (reported, not ruled)

1. **W3 vs W1/W4/C1 (what a healthy verdict is).** W3 says certified health is NF-001/NF-002 firing. W1 and W4 call
   the no_fault family the `OPTIMAL_HEALTH` sentinel on no-fire. Code follows both: NF winner = certified health at
   0.93-1.0, `HIGH_ASSURANCE`. No-fire = `OPTIMAL_HEALTH` at 0.0, abstained `no_rule`, `LOW_CERTAINTY`.
2. **v7 oracles (O2 + CSV) vs W3 and the engine.** All 20 oracles pin `OPTIMAL_HEALTH` at max 0.35/0.3, and O2 locks
   conf_max ≤ 0.5. That is the abstained no-fire sentinel. The engine certifies health on 19 of 20 through NF-00x at
   ≥ 0.93. No band in (0, 0.5] matches a fired NF rule. Its floor is base_weight 0.93 (`no_fault.json:89`).
3. **D1 vs `no_fault.json` and W5.** D1 maps `no_fault.json` to `OPTIMAL_HEALTH` with 1 rule. The file holds 2 rules,
   `NF-001` and `NF-002` (`no_fault.json:6,113`), which matches W5. D1 and D2 describe the v1 era.
4. **NF-001 ceiling vs C9 lift.** `no_fault.json:91` caps NF-001 at 0.93. `_override_boost` (`integration_shim.py:877`)
   returns 1.0 on C9-confirmed cases (case_014 probe; 9 of 17 NF-001 cases print 1.0). This is row T-AUD-364.
5. **Scorer vs both code vocabularies.** `run_suite.py:157` requires an exact code, so neither the registry's NF-00x
   nor the oracle's `OPTIMAL_HEALTH` can satisfy the other side. The scorer has no no_fault alias.
