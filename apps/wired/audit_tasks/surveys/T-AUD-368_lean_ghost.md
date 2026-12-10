# T-AUD-368 survey: how a ghost lean DTC is diagnosed

Read-only survey, branch `audit-T-AUD-368`, HEAD `190ad92a`. All paths are from `C:/4DApp/repo`. Survey only:
this file reports and does not rule.

**How the probe works.** `C:/4DApp/recheck/T-AUD-368/probe.py` (outside the clone) builds each case the way
`apps/wired/v7/run_suite.py` does. It calls `v7.load_corpus.row_to_raw_inputs(row)` (`apps/wired/v7/load_corpus.py:104`)
and then `wired.composition.diagnose(raw_inputs, enable_fatal_gates=(tag == "invalid"))` (`run_suite.py:284`). It
wraps `registry.integration_shim.route_case_with_diagnostics`, which COMLab calls at
`labs/comlab/comlab/core/fault_atlas_router.py:316`, to capture the sanitized payload and the scored list. For each
rule it then prints `_build_observation(payload)`, every evidence row, `_gating_passes`, `_strict_support`,
`_score_rule_raw` and `_score_rule`. Command form:
`cd C:/4DApp/repo && PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python C:/4DApp/recheck/T-AUD-368/probe.py <cases> <rule_ids>`.

**Base run.** `cd apps/wired && C:/4DApp/.venv/Scripts/python v7/run_suite.py` gave run `20261210_100938`:
`Accuracy Cases: 94/294`, 0 crashes. `compare.py 20261210_100148 20261210_100938` gave `moved: 0 of 314`, so the base
equals Cowork's P0/P1 run.

## Q1

**Ghost misfire path: CSV-066 and CSV-107.** Command: `probe.py CSV-066,CSV-107 MF-001,MF-004`, then
`probe.py CSV-066 MF-002,MF-003`.

What the registry sees (printed):
- CSV-066: `chemistry_state=NORMAL_OPERATION dtcs=['P0300']`, hc 5.0, o2 0.1, shrtft1 0.0, longft1 0.0.
  C3/C4/C5/C6/C9 states all `None`.
- CSV-107: `chemistry_state=NORMAL_OPERATION dtcs=['P0300']`, hc 8.0, o2 0.15, longft1 1.0. Override states all
  `None`.

Evidence rows (the same for both cases):

| rule | row | tier | satisfied |
|---|---|---|---|
| MF-001 (`misfire.json:6`, base 0.851 `:56`, no ceiling) | chem `IGNITION_MISFIRE` (`:11-12`) | DEFINITIVE | False |
| | obd hc ge 200 | SUGGESTIVE | False (5.0 / 8.0) |
| | obd o2 ge 1.5 | SUGGESTIVE | False |
| | dtc any_match P0300-P0312 (`:51-52`) | SUGGESTIVE | **True** |
| MF-004 (`misfire.json:214`, base 0.6 `:256`, ceiling 0.7 `:258`) | chem `NORMAL_OPERATION` (`:219-220`) | DEFINITIVE | True |
| | obd hc le 35 (`:227-229`) | SUGGESTIVE | True |
| | dtc any_match P0300-P0312 (`:252`) | SUGGESTIVE | True |

`_strict_support` on NORMAL_OPERATION chemistry (`labs/comlab/registry/integration_shim.py:994-1019`): the check runs
only on that state (`:1003` `if obs.chemistry_state is not ChemistryState.NORMAL_OPERATION:` returns True). A
satisfied positive DTC row is enough (`:1013`
`if any(t == EvidenceTier.DEFINITIVE or st in ("any_match", "all_match") for t, _s, st in sat):`). Both rules pass it
on their P0300 row. Printed: `MF-001 ... gating=True strict_support=True raw=0.901 score=0.901` and
`MF-004 ... gating=True strict_support=True raw=0.7 score=0.7`.

Why MF-001 wins: MF-001 = 0.851 + 0.05 (DTC SUGGESTIVE) = 0.901. MF-004 = 0.6 + 0.10 + 0.05 + 0.05 = 0.80, clamped
to its 0.70 ceiling. Its NORMAL_OPERATION DEFINITIVE row adds score but is not support (`:1005` "the healthy reading
is a row, never evidence of a fault"). Competitors, printed from the shim diagnostics (deep-copied at capture):
`scored: [('MF-001', 0.901), ('MF-002', 0.85), ('MF-003', 0.85), ('MF-004', 0.7)]`, `winner: MF-001`. MF-002 and
MF-003 also fire on the P0300 row alone (0.8 + 0.05). No no_fault rule scores: NF-001 lists P0300 in its GATING
`none_present` row (`no_fault.json:84-85`), and NF-002 gates on P0171 only. After the shim, COMLab's symptom prior
lifts the misfire family (log: `symptom_prior v2: boosted MF-001 score 0.901 → 1.000`, symptom `running_rough`,
`fault_atlas_router.py:399`). The suite records `MF-001 1.0` for both cases (CSV-066 fails only on
`perception_gap`; CSV-107 PASS).

Note: MF-004's `passes_cases` names CSV-066 and CSV-107 (`misfire.json:261-262`), but MF-004 cannot win them on
score. This links to T-AUD-364 (router confidence lifts); not ruled here.

## Q2

**Lean path: CSV-068 and YAML-CSV68.** Command:
`probe.py CSV-068,YAML-CSV68 LC-001,LC-002,LC-003,LC-004,LC-005,NF-001,NF-002`.

What the registry sees (printed): `chemistry_state=NORMAL_OPERATION dtcs=['P0171']`, hc 10.0, o2 0.3, co 0.08,
co2 15.2, nox 35.0, obd_lambda 1.0, map_kpa 30.0, maf 2.0. Trims: shrtft1 2.0 / longft1 -2.0 (CSV-068), 0.0 / 0.0
(YAML-CSV68). Override states C3/C4/C5/C6/C9 all `None`.

| rule | rows (tier: satisfied) | gating | strict_support | score | failing edge |
|---|---|---|---|---|---|
| LC-001 (`lean_condition.json:6`, base 0.85 `:45`) | chem LEAN_MIXTURE DEFINITIVE: F; longft1 ge 10 SUGG: F; shrtft1 ge 10 SUGG: F; dtc any_match P0171,P0174 SUGG (`:37-41`): **T** | True | True | **0.90** | fires on P0171 alone |
| LC-002 (`:63`, base 0.91 `:96`) | chem LEAN_MIXTURE **GATING** (`:69`): F; chem TIMING_RETARDED SUGG: F; longft1 ge 10: F; map_kpa gt 50: F (30.0) | **False** | False | None | `prune=('chemistry', 'gas_lab_state')` |
| LC-003 (`:109`, base 0.75) | chem LEAN_MIXTURE DEF: F; maf lt 3.5 SUGG: **T** (2.0); longft1 ge 10: F; dtc P0101,P0102: F | True | **False** | None | `prune=('missing_evidence', 'weak_support_only')`: one SUGGESTIVE row, no DTC (`:1019`) |
| LC-004 (`:162`) | chem EGR_STUCK_CLOSED GATING (`:168`): F | False | True | None | `('chemistry', 'gas_lab_state')` |
| LC-005 (`:185`) | chem HIGH_COMBUSTION_TEMP GATING (`:191`): F | False | True | None | `('chemistry', 'gas_lab_state')` |
| NF-001 (`no_fault.json:6`, 0.93) | 6 gas/lambda GATING rows: all T; dtc none_present incl. P0171 GATING (`:67`, `:84-85`): **F** | False | True | None | `('missing_evidence', 'dtc:none_present')` |
| NF-002 (`no_fault.json:113`, base/ceiling 0.96 `:178`, `:180`) | hc le 30, co le 0.1, co2 ge 14.5, o2 le 0.5, nox le 50, obd_lambda 0.97-1.03: all T; dtc any_match P0171 GATING (`:171-174`): T | True | True (all rows GATING) | **0.96** | wins |

The same row results hold for both cases. Printed:
`scored: [('NF-002', 0.96), ('EL-001', 0.901), ('LC-001', 0.9), ('MF-002', 0.85)]`, `winner: NF-002`, verdict
`no_fault / NF-002 / 0.96 / is_fault_detected False`. EL-001 (exhaust_leak, base 0.851) also fires on its P0171 DTC
row at 0.901.

So the lean family already has the MF-001-shaped route: LC-001 fires on P0171 alone at 0.90, as MF-001 does on
P0300 at 0.901. The difference is the competitor. NF-002 is a no_fault rule gated *on* P0171. Its description is
`"Clean combustion with false lean DTC: pristine gas and aligned lambda override a lone lean-history code when there
is no chemical lean consequence"` (`no_fault.json:115`). The misfire family has no such rule for P0300. The
oracle's code LC-002 cannot fire without LEAN_MIXTURE chemistry by design (`lean_condition.json:65`: "LEAN_MIXTURE is
GATING (T-COMA-28, F-C1-2): without lean chemistry the rule does not fire on normal idle vacuum alone").

## Q3

Method for each option: apply the edit with `C:/4DApp/recheck/T-AUD-368/variant.py <a1|a2|b|c>`, then run
`cd apps/wired && C:/4DApp/.venv/Scripts/python v7/run_suite.py`. Then run
`compare.py 20261210_100938 <run>` (per case: outcome, fault_code, confidence) and restore with
`git checkout -- <file>`. After every restore, `git status --porcelain` showed only this task's untracked files.

| option | smallest change | run | accuracy | moved | the two lean cases | engine confidence on them |
|---|---|---|---|---|---|---|
| base | none | `20261210_100938` | 94/294 | 0 | FAIL (NF-002 0.96) | 0.96 |
| (a1) LC-002 made to fire on P0171 | `lean_condition.json` LC-002: LEAN_MIXTURE `GATING`→`DEFINITIVE`, add dtc row any_match P0171,P0174 SUGGESTIVE | `20261210_101110` | **75/294** | **50** | PASS (LC-002) | shim 0.9600000000000001 (beats NF-002 0.96 by float noise); verdict 1.0 |
| (a2) LC-001 as is, NF-002 removed | `no_fault.json`: delete NF-002 | `20261210_101148` | 94/294 | 2 | FAIL (EL-001 0.901, `abstained: True`) | LC-001 0.90 loses to EL-001 0.901 |
| (b) LC-006 mirrors MF-004 | `lean_condition.json`: add LC-006 = chem NORMAL_OPERATION DEF, hc le 35 SUGG, dtc any_match P0171,P0174 SUGG, base 0.6, ceiling 0.7, `perception_only`, group lean_condition | `20261210_101309` | 94/294 | **0** | FAIL (NF-002) | LC-006 0.70 (last: `('LC-006', 0.7)`) |
| (c) oracles → no_fault | `cases_petrol_v7.csv` CSV-068 and YAML-CSV68: family `no_fault`, code `NF-002`, state `insufficient_evidence`; confidence 0.90-1.00 kept | `20261210_101345` | **96/294** | 2 | PASS (NF-002) | 0.96 |

Moved cases:
- (a1), 50 cases. A Counter over the two results.json files printed
  `{('FAIL', 'FAIL'): 25, ('PASS', 'FAIL'): 22, ('FAIL', 'PASS'): 3}`. The 22 PASS→FAIL cases fail on `fault_code`
  alone (LC-001 → LC-002): era1_005, era1_007, era1_018, era2_014, era3_016, CASE-011, CASE-017, CASE-019, CASE-027,
  CSV-109, CSV-110, CSV-111, CSV-112, EXP-N001, EXP-N009, EXT-201, EXT-202, EXT-214, EXT-215, EXT-218, MECH-003,
  case_019. The 3 FAIL→PASS cases are CASE-034 (CF-001 → LC-002), CSV-068 and YAML-CSV68. The 25 FAIL→FAIL cases
  (era1_016, era2_010, era3_002, era3_013, era3_019, CASE-010, CASE-012, CASE-029, CASE-036, CASE-041, CSV-016,
  CSV-095, CSV-122, EXP-N008, EXP-N021, EXP-N030, EXT-204, EXT-205, EXT-213, TC-011, YAML-CSV16, YAML-PDF_4G_05,
  YAML-PDF_HI_007, YAML-TC11, case_018) get the new winner LC-002 (from LC-001, CF-001, EL-001, RM-001, SF-002,
  EF-004 or MF-001). Net 3 − 22 = −19.
- (a2): CSV-068 and YAML-CSV68 only, NF-002 → EL-001, both still FAIL (`fault_family`, `fault_code`).
- (b): none.
- (c): CSV-068 and YAML-CSV68 only, FAIL → PASS, `fails_after=[]`.

The lean rule that P0171 alone makes fire on healthy gas, as MF-001 does on P0300, is **LC-001**. It needs no row
change, because its P0171/P0174 row is SUGGESTIVE `any_match` (`lean_condition.json:37-41`), the same shape as MF-001's
P0300 row. It fires at 0.90 but cannot win while NF-002 (0.96) exists. Without NF-002, EL-001 (0.901) beats it by
0.001 of base weight (0.851 against 0.85). The row change that makes the oracle's LC-002 fire is (a1), and it costs
19 accuracy cases.

Probe error, not a measurement: my first (b) run `20261210_101227` had `passes_cases: []`. The rule-set schema
rejects that (`rules.5.passes_cases  List should have at least 1 item`), so all 294 cases crashed. I restored the file,
set `passes_cases` to the two target cases, and the rerun is the `20261210_101309` row above.

OPEN: (a3) LC-001 winning against both NF-002 and EL-001 (for example, NF-002 removed plus an LC-001 base above
0.851) was not measured. Settle with variant a2 plus an LC-001 `base_weight` edit, then the same run, compare and
restore. OPEN: whether the `LEAN_HISTORY` routing tag (`integration_shim.py:243`) would promote LC-001 in the
evidence tie-break band against EL-001 was not printed. Settle by printing `obs.dtc_routing_tags` and
`_rank_with_evidence_tiebreak(scored, obs)` in the probe under variant a2.

## Q4

Basis for each option, as written in the sources. Claim ids are from
`apps/wired/audit_tasks/labaudit/comlab_wiki_claims.csv`, which covers `labs/comlab/wiki/` only.

- **Healthy gas definition (all options).** `labs/comlab/wiki/05_fault_taxonomy.md:126`: "**NORMAL_OPERATION** —
  λ 0.97–1.03, HC 0–35 ppm, CO 0.1–0.3 %, CO₂ 14.5–16.0 %". Claims CW0243 (lambda), CW0244 (HC 0-35 ppm), CW0245 (CO),
  CW0246 (CO₂). Both lean cases are inside these bounds (hc 10, co 0.08, co2 15.2), except CO 0.08, which is below
  the 0.1 floor. The engine still gives NORMAL_OPERATION (Q2). GASLab vocabulary: `labs/gaslab/docs/GAS_VOCABULARY.md:142`
  `| NORMAL_OPERATION | none | 7.1 |` (no claim id; not a comlab wiki file).
- **(a) P0171 is a lean-condition DTC.** `labs/comlab/wiki/05_fault_taxonomy.md:92` (header `:83`: "Gas chemical
  state | Trim direction | DTC pattern"): `| ERR-LC-001 | vacuum_leak_post_maf | lean_condition | ALL | LEAN_MIXTURE |
  positive | P0171, P0174 |`. Claim CW0215, class `NON_DOMAIN`. Note that the wiki pairs P0171 with `LEAN_MIXTURE`
  chemistry and positive trim. The two ghost cases have neither. DTC routing:
  `labs/comlab/docs/Vocabulary/DTC_VOCABULARY.md:511` `| P0171 | Fuel system lean — Bank 1 | LEAN_HISTORY | B |`
  (not a wiki file, no claim id). The LC-001 DTC row cites `"wiki_ref": "DTC_VOCABULARY §4"`
  (`lean_condition.json:42`). Misfire comparison: `grep -n -i "P0300\|P030X" labs/comlab/wiki/*.md` prints only
  taxonomy rows that pair P0300/P030X with a misfire chemistry, for example `05_fault_taxonomy.md:99`
  `| ERR-MF-001 | coil_on_plug_insulation_arc | misfire | ADAPTIVE/MODERN | IGNITION_MISFIRE | variable (+) |
  P0300, P030X |` (CW0222) and `:100` ERR-MF-002 (CW0223), both class `NON_DOMAIN`. No wiki line states the
  MF-001-on-P0300-with-healthy-gas convention: the engine behaviour in Q1 comes from rule rows, not from a wiki line.
  Ghost basis: `grep -n "ghost" labs/comlab/wiki/*.md labs/comlab/docs/Vocabulary/DTC_VOCABULARY.md
  labs/gaslab/docs/GAS_VOCABULARY.md` printed nothing.
- **(b) Ghost rule mirroring MF-004.** No wiki line names a ghost DTC (the grep above). The only source is the
  MF-004 rule text (`misfire.json:216`), and MF-004 cites only `GAS_VOCABULARY §3` and `DTC_VOCABULARY §4`: "Ghost misfire — ECU hallucinates P0300 from electrical noise, loose ground,
  or flywheel play despite pristine combustion chemistry". No claim id.
- **(c) No fault on a lone P0171 with clean gas.** NF-002's own text (`no_fault.json:115`): "Clean combustion with
  false lean DTC: pristine gas and aligned lambda override a lone lean-history code when there is no chemical lean
  consequence". Its `source_wiki_refs` are `master_gas_guide §2`, `master_gas_guide §8.5` and `DTC_VOCABULARY §4`.
  `find /c/4DApp -iname "*master_gas_guide*" -not -path "*/.venv/*"` printed nothing, so that cited source is not
  in the workspace (OPEN: where `master_gas_guide` lives; settle with the operator's source list or the comlab
  `14_sources_appendices.md` register). Wiki: `labs/comlab/wiki/05_fault_taxonomy.md:72` `| no_fault | 2 |
  NF-001..NF-002 |`; `:114` `| OPTIMAL_HEALTH | optimal_health | no_fault | ALL | NORMAL_OPERATION | within ±5 % |
  none |` (claim CW0237, "fuel trim within authority band ±5 %"; the cases' trims 2.0/-2.0 and 0/0 are within it,
  but its DTC pattern column is "none"). `labs/comlab/wiki/09_calibration_confidence.md:79`: "The engine certifies
  health only when NF-001/NF-002 fires." (claim CW0382, class `INTERNAL_PARAMETER`). A tension, not ruled:
  `labs/comlab/wiki/06_fault_atlas_families.md:111-112` describes no_fault as "`OPTIMAL_HEALTH` sentinel; the verdict
  when no row scores above zero", while NF-002 is a scoring rule at 0.96. The v7 corpus has 18 no_fault oracles, all
  `OPTIMAL_HEALTH` / `insufficient_evidence` / 0.0-0.35. None uses NF-002, so option (c) adds a new oracle form.
- **Link, not ruled:** ERR-MF-008 (P0, oracle 1 case, engine NF-001) and the symptom-prior lifts on misfire (Q1)
  belong to T-AUD-364.
