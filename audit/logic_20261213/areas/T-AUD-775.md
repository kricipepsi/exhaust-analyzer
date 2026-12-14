# Logic Audit Area — T-AUD-775 (COMLab rule schema and rule files A-L)

- **Row:** `T-AUD-775`
- **Tip SHA:** `00648c3c` (`git rev-parse --short=8 HEAD`; the row started on `2837fc68`, and no in-scope file changed between the two)
- **Scope command:** `C:/4DApp/.venv/Scripts/python.exe -X utf8 audit/logic_20261213/check_area.py T-AUD-775 --list`

## Modules read

| module | lines | what it decides | boundaries |
|---|---|---|---|
| `labs/comlab/registry/schema_v2.py` | 324 | Pydantic v2 rule model: vocabulary mirrors (`ChemistryState` 35, `FaultFamily` 16, `DTCRoutingTag` 19), evidence rows (chemistry / OBD operator / DTC strategy, each with a tier), `Rule` bounds (`base_weight`, `confidence_ceiling` in `[0, 1]`) and `RuleSet` checks (duplicate id, solo survivor). | B4, B5, B6 |
| `labs/comlab/registry/rules/cam_timing.json` | 392 | CT-001..CT-010: cam timing on VVT_FAILURE / CAM_TIMING_* / IGNITION_MISFIRE / INCOMPLETE_COMBUSTION / TIMING_RETARDED chemistry and VVT DTC (P0010-P0025) gates. | B4, B5, B6 |
| `labs/comlab/registry/rules/catalyst_failure.json` | 369 | CF-001..CF-007: catalyst failure on CATALYST_OVERWHELMED / NOT_LIGHTING_OFF / NORMAL_OPERATION / TIMING_RETARDED, NOx, CO2, O2, HC, LTFT, perception delta, P0420/P0430. | B4, B5, B6 |
| `labs/comlab/registry/rules/charging_system.json` | 76 | CS-001..CS-002: charging system on P0562/P0563 (GATING), CS-002 with NORMAL_OPERATION and P0300. | B6 |
| `labs/comlab/registry/rules/ecu_fault.json` | 278 | EF-001..EF-005: saturated trims (+/-), frozen trims, ECU internal P0606, SAMPLE_INVALID with ECU DTCs. | B4, B5, B6 |
| `labs/comlab/registry/rules/exhaust_leak.json` | 127 | EL-001..EL-003: pre-cat, post-cat and probe leaks on EXHAUST_AIR_LEAK, LTFT, downstream O2 < 0.45 V, gas O2. | B4, B5, B6 |
| `labs/comlab/registry/rules/ignition_fault.json` | 164 | IF-001..IF-004: coil driver (P0351-P0358 GATING), knock sensor (P0324-P0334 GATING), no-DTC POA_SIGNATURE, TIMING_OVER_ADVANCED. | B4, B6 |
| `labs/comlab/registry/rules/invalid_input.json` | 71 | II-001..II-002: CO2 > 16 %, and O2 > 18 % with CO2 < 5 % (all GATING). | B4 |
| `labs/comlab/registry/rules/lean_condition.json` | 224 | LC-001..LC-005: LEAN_MIXTURE with trims / MAP / MAF-per-litre / P0171 / P0101, EGR_STUCK_CLOSED, HIGH_COMBUSTION_TEMP. | B4, B5, B6 |

## Leads

- **L1:** `CONFIRMED (D1, D2)`. Class 4: `labs/comlab/registry/rules/ecu_fault.json:246` (EF-005) loads but cannot fire. Its only
  GATING row is `SAMPLE_INVALID`, and GASLab emits that state only with `SampleValidity.INVALID`
  (`labs/gaslab/gaslab/rule_engine.py:313,317,450,481`), which the shim blanks (`integration_shim.py:621`) (D1).
  Class 1: `labs/comlab/registry/rules/ecu_fault.json:223` gives EF-004's P0606 row tier `DEFINITIVE`, but the rule's own
  description says "the ECU internal DTC alone gates this rule". A gas-only TIMING_RETARDED session returns `EF-004` /
  `ecu_fault` at 0.9 with no DTC (D2). The other class-1 findings are DTC sets that disagree with their own descriptions
  (D3 EF-003, D4 CT-006, D5 CT-005). Checked and rejected, with reasons:
  - Operators against the wiki: EL-002 `o2_downstream lt 0.45` (`exhaust_leak.json`, EL-002) is the lean side of the 0.45 V
    narrowband centre (`labs/comlab/docs/Vocabulary/OBD_VOCABULARY.md:397`). CF-006 `lambda_perception_delta` ±0.08
    matches §12.5 (`OBD_VOCABULARY.md:435`). EF-001/EF-002 delta signs match OBD λ − gas λ for "ECU perceives lean / rich"
    (`integration_shim.py:311`). LC-003 `maf_per_litre lt 0.3` is below the ~1 g/s per litre curb idle baseline
    (`OBD_VOCABULARY.md:547`). The trim rows `longft1 ge 10.0` (LC-001/002/003, EL-001, CF-002) sit on the edge of the
    healthy LTFT band "-10% to +10%" (`OBD_VOCABULARY.md:349`). Whether 10.0 itself is healthy is a domain value that
    needs a source, so it is not a defect here.
  - Chemistry gates GASLab cannot emit: every chemistry state in the eight files has an ontology box. `TIMING_OVER_ADVANCED`
    (IF-004) and `EGR_STUCK_CLOSED` (LC-004) did not come out of a 243-point in-box sample (HIGH_COMBUSTION_TEMP won). But
    TIMING_OVER_ADVANCED has a high-idle route (`labs/gaslab/gaslab/resolution.py:420-436`), so "no input can fire" is not
    proven. GASLab ranking is T-AUD-673's area.
  - Keys the schema loads but ignores: `precondition` is read only for `gdi_equipped: true` (`integration_shim.py:1365`).
    CT-001's `vvt_equipped: false OR vvt_equipped: unknown` (`cam_timing.json:20`) is never checked, but no VVT field exists
    anywhere in the pipeline, so the value is always "unknown" and the precondition always holds. `perception_flag` is
    documented as unread (`schema_v2.py:252`). CF-001's single SUGGESTIVE `co2 le 14.0` row can fire the rule without a
    DTC. That follows the documented any-row firing predicate (`integration_shim.py:16-21`) and the DTC-as-evidence design
    (`schema_v2.py:197-199`), so it is not a rule defect.
  - The `ChemistryState` mirror equals GASLab `ChemicalSignature` (35 members, same values;
    `labs/gaslab/gaslab/contracts.py:40-74`).

## Defects

| id | class | location | severity | repro | summary |
|---|---|---|---|---|---|
| D1 | 4 | `labs/comlab/registry/rules/ecu_fault.json:246` | HIGH | `audit/logic_20261213/probes/T-AUD-775/D1.py` | EF-005 has one GATING chemistry row, `SAMPLE_INVALID`. GASLab returns `(SAMPLE_INVALID, INVALID)` on every path (`labs/gaslab/gaslab/rule_engine.py:313,317,450,481`), and `_build_observation` sets chemistry to `None` when validity is INVALID (`integration_shim.py:621`). Observed: an 11.1 % triangle sample + P0606 prunes EF-005 on `chemistry`. Expected: EF-005 evaluates on SAMPLE_INVALID chemistry, as its description says ("it only evaluates when GASLab emits SAMPLE_INVALID", `ecu_fault.json:242`). Rule-side twin of T-AUD-672 D6 (shim side); one fix closes both. |
| D2 | 1 | `labs/comlab/registry/rules/ecu_fault.json:223` | HIGH | `audit/logic_20261213/probes/T-AUD-775/D2.py` | EF-004's P0606 row has tier `DEFINITIVE`, and its only other row (TIMING_RETARDED) is SUGGESTIVE, so the rule fires on TIMING_RETARDED chemistry alone at 0.85 + 0.05 = 0.90. Observed: UI gas-only session (HC 50, CO 0.2, CO2 14.2, O2 0.2, NOx 20; no DTC module) gives verdict `EF-004` (`ecu_fault`, 0.9, not abstained). It also outranks CT-006 (0.75) when a VVT DTC such as P0014 is present. Expected: no ecu_fault verdict without P0606. Source: the rule's own description, "No OBD gate — the ECU internal DTC alone gates this rule" (`ecu_fault.json:208`). |
| D3 | 1 | `labs/comlab/registry/rules/ecu_fault.json:164` | MEDIUM | `audit/logic_20261213/probes/T-AUD-775/D3.py` | EF-003's DTC row is `P0113, P0201-P0204, P0606, P0128`. The description also names P0118 (ECT circuit high) and injector drivers P0201-P0206 (`ecu_fault.json:123`). Observed (direct `route_case_with_diagnostics`, frozen trims 0/0): EF-003 scores 0.80 with P0113 but 0.75 with P0118, P0205 or P0206 (the no-DTC score). Expected: 0.80 for every code the description names. |
| D4 | 1 | `labs/comlab/registry/rules/cam_timing.json:196` | MEDIUM | `audit/logic_20261213/probes/T-AUD-775/D4.py` | CT-006's GATING DTC row is `P0011-P0014, P0021-P0024`, but the description says "Gated on VVT_HISTORY DTCs (P0011-P0024)" (`cam_timing.json:181`). Observed (direct call, TIMING_RETARDED chemistry): CT-006 scores on P0014 and P0021 but not on P0015-P0020 (pruned `missing_evidence`). Expected: CT-006 evaluates on every code in the stated range. Whether P0016-P0019 (crank/cam correlation) belong is a domain choice; the fix reconciles the list and the description. |
| D5 | 1 | `labs/comlab/registry/rules/cam_timing.json:159` | LOW | `audit/logic_20261213/probes/T-AUD-775/D5.py` | CT-005's description says "Gated on VVT_HISTORY range DTCs (P0010-P0023)" (`cam_timing.json:120`), and the `DTCRoutingTag.VVT_HISTORY` comment says P0010-P0023 (`schema_v2.py:121`). The GATING row also holds P0024 and P0025, and CT-005 fires on each. The description contradicts the code. |
| D6 | 1 | `labs/comlab/registry/schema_v2.py:303` | MEDIUM | `audit/logic_20261213/probes/T-AUD-775/D6.py` | The docstring (`schema_v2.py:298-301`) says that if a competition group has exactly one rule, that rule MUST carry a `confidence_ceiling`. The check is `len(self.rules) == 1` per file. Observed: a RuleSet with two rules in two different competition groups, neither with a ceiling, validates. Expected: `ValueError`. The first docstring line ("Warn (do not reject)", `schema_v2.py:296`) also contradicts the `raise`. No shipped file has a mixed-group family today, so this is reachable only by a direct call. |
| D7 | 5 | `labs/comlab/registry/schema_v2.py:241` | MEDIUM | `audit/logic_20261213/probes/T-AUD-775/D7.py` | `confidence_ceiling` is described as "Max confidence" (`schema_v2.py:243`), but `Rule` bounds it and `base_weight` independently. Observed: `base_weight=0.85, confidence_ceiling=0.8` validates, and the loaded registry ships `VL-003 (0.85, 0.8)`. Expected: `ValueError` when `base_weight > confidence_ceiling`. Schema side of the T-AUD-672 out-of-scope lead and T-AUD-776 D8 (VL-003 rule side). |
| D8 | 5 | `labs/comlab/registry/schema_v2.py:127` | LOW | `audit/logic_20261213/probes/T-AUD-775/D8.py` | `DTCRoutingTag` is documented as a "Mirror of DTCLab DTCRoutingTag (19 values)" (`schema_v2.py:106`). DTCLab (`labs/dtclab/dtclab/schemas/vocabulary.py`) and COMLab (`labs/comlab/comlab/schemas/vocabulary.py`) have 17. The extras, `GPF_HISTORY` (`:127`) and `UNKNOWN_FORMAT` (`:132`), are never produced; the shim drops unknown tags (`integration_shim.py:647`). The docstring's "CYLINDER_FLUID_MISFIRE ... not yet present in DTCLab source" (`:109-111`) is stale. No verdict effect. |

## Out-of-scope leads

- `labs/gaslab/gaslab/resolution.py:420`: TIMING_OVER_ADVANCED needs a high-idle reading, and EGR_STUCK_CLOSED lost to
  HIGH_COMBUSTION_TEMP on every in-box idle sample tried (identical HC/O2/NOx/λ boxes). If GASLab cannot emit
  EGR_STUCK_CLOSED, LC-004 (`lean_condition.json`) is dead. Owning row `T-AUD-673`.
- `labs/gaslab/gaslab/rule_engine.py:232`: `POA_SIGNATURE`, `CATALYST_OVERWHELMED` and running-engine `INCOMPLETE_COMBUSTION`
  were not emitted on 243 in-box samples each, which limits IF-002/IF-003 (POA), CF-001/CF-003/CF-006 (OVERWHELMED) and
  CT-007/CT-008. Reachability of these states needs a GASLab-side proof. Owning row `T-AUD-673`.
- `labs/comlab/docs/Vocabulary/OBD_VOCABULARY.md:328`: the rules cite `OBD_VOCABULARY §10.3` for trim thresholds (EF-001..003,
  CT-003, CT-005), but §10 is "Severity levels" and has no §10.3. The citations point nowhere. Owning row: the COMLab docs
  register (Cowork to assign).
