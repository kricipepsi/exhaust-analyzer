# OBDLab root-cause simplification at 8f9e66cf

Row T-AUD-1292, 2026-12-26, branch `audit-T-AUD-fixes-20261211`.

**Census:** 46 edge cases (`census.md`; 41 proven, 5 unproven). **Dissolved:** 25 by 4 groups (2 of them in part). **Net lines:** -1167,
the sum of four groups that were measured one at a time, production code only. **New false-healthy:** 0 in each group.

The proof has gaps. Pytest did not run on G2, G4 and G5, the G1 tests are not migrated, the four groups were never combined, and the
Stage 4 self-check was skipped on the operator's instruction. See "Not covered" before you dispatch a row.

"Proven" means a harm probe for the 17 ledger topics. For the 12 dead-code markers it means a reachability check (no sender or no reader).
The other 12 markers were read in the code only. Nine of these are correct input checks or contract notes that stay.

## Rulings (largest harm first)

1. **G2: a narrowband voltage is not a lambda.** OBDLab gives lambda `None` for it. A voltage outside 0.1-0.9 V withholds the healthy verdict
   and the text names the sensor. A dead sensor (0.0 V) is no longer green, and a normal swing no longer names a sensor fault on a legacy car.
   - Cost: the right-family count falls by 2 in each mode (238 to 236 basic, 235 to 233 full). 9 basic and 3 full cases go to no verdict.
   - Cost: NF-001 gets one new GATING row, `longft1` within +/-10 %. Without it, `absent_ok` on `obd_lambda` lets NF-001 fire with no OBD data.
   - Lost alternative: G2b, the zone guard before the era test. It keeps 238 and 235, but it only corrects the comparison: OBDLab
     still emits 1.05 and 0.95 as lambda, and the NF-001 gate still rejects them (T-AUD-1175 and T-AUD-1176 stay open).
2. **G4: OBDLab is the only owner of its input checks.** `diagnose()` turns `PIDValidationError` into the normal refusal. The copied checks in
   `composition.py` go, and so does Physics_Gate_2. The `OPEN_LOOP` trim gate already carries the warm open-loop state.
   - Cost: a refusal names the first bad OBDLab value only, not all of them.
   - Lost alternative: keep Physics_Gate_2 as a structured refusal. The mechanic then gets no result for a real state.
3. **G5: only front-sensor codes block the trims.** A rear-sensor code no longer cancels the trims without a notice.
   - Cost: with a stored or permanent rear code the answer is SF-008 0.88, abstained, not LC-001. T-AUD-1177 is met in part only.
   - Lost alternative: delete the P0335/P0340 gate too. No source was found: NEEDS SOURCE.
4. **G1: delete the inputs that nobody sends and the outputs that nobody reads.** This is the largest cut and it has no verdict cost.
   - Cost: the OBDLab test suite must be migrated in the same row, because many tests pin the deleted code.
   - Lost alternative: wire the volumetric-efficiency engine to the form. That is new work, and no ledger row asks for it.
5. **G3 is rejected: one total trim per car in place of the trim halves.** Every variant loses 6 or 7 right families, and none meets the pass
   line of T-AUD-1179 and T-AUD-1180. Lost alternative: accept it for basic PART only, where all the splits agree.

**DISPUTE:** CF-002 reads a high long-term trim on clean gas as "Catalytic converter hiding an engine fault" (0.80;
`labs/comlab/registry/rules/catalyst_failure.json`, `longft1 ge 10`). A trim of +10 % or more says that the ECU adds fuel. It does not measure
the catalyst. The rule file and the corpus labels do not prove the claim. T-AUD-1123 already holds this question.

## Groups

Every group was measured on its own copy of the baseline. "v7" is `v7_impact.py` and `v7_diff.py` over 293 cases in each mode.
Paths: `O/` = `labs/obdlab/obdlab/`, `C/` = `labs/comlab/`, `W` = `apps/wired/wired/composition.py`. Diffs and outputs are in `s20/`.

| Group | Class | Cause (file:line) | Members | Removal (rung) | Probes pass | v7 moved basic / full, new FH | Pytest before -> after | Net lines | Diff |
|---|---|---|---|---|---|---|---|---|---|
| **G1 ACCEPT** | DEAD | `O/core/ve_engine.py`, `O/core/maf_linearity.py`, `O/core/pid_ingestion_validator.py` (unit conversions, misfire counts, trim cells), Physics gates 1 and 4, trim gates 5-8, 17 payload fields | T-AUD-1185; markers 17, 96, 610, 692, 707, 838, 840, 846, 112, 113, 674, 706 | delete | 56 of 56 outputs identical to the baseline | 0 / 0, FH 0 | see "G1 pytest" | +62 -1054 = **-992** | `s20/g1.diff` |
| **G2 ACCEPT** | UNKNOWN-AS-VALUE | `O/core/o2_normalizer.py:133-147` (voltage to 1.05 / 1.00 / 0.95); `C/comlab/core/perception_contradiction.py:217,233`; `C/registry/rules/no_fault.json` row `obd_lambda` | T-AUD-1174, 1175, 1176; marker 104 | delete, one flag replaced | O6a-O6d, O8a-O8i, X2 | 22 / 7, FH 0 | NOT RUN | +34 -134 = **-100** | `s20/g2.diff` |
| **G4 ACCEPT** | DUPLICATE-OWNER | `W:237` (no handler), `W:469-493` (copied checks), `O/core/semantic_consistency_checker.py:104` | T-AUD-1172, 1173, 1183 (exception only); census 21, 22; marker 812 | delete, one handler | O4a, O4b, O4d, X4a, X4c-X4f | 0 / 0, FH 0 | NOT RUN | +18 -88 = **-70** | `s20/g4.diff` |
| **G5 ACCEPT in part** | DATA in a copied list (PATCH-BRANCH) | `O/core/analytics_preconditions.py:17-28` | T-AUD-1177; marker 689 | delete codes | O1b, O1c: LC-001. O1d, O2a, O2b: trims used, SF-008 abstained | 0 / 0, FH 0 | NOT RUN | +4 -9 = **-5** | `s20/g5.diff` |
| **G3 REJECTED** | DUPLICATE-OWNER | `C/registry/rules/lean_condition.json`, `rich_mixture.json`: separate rows for each trim half and bank | T-AUD-1179, 1180 | restructure | PART yes, FULL no | best variant 15 / 17, FH 0 | NOT RUN | A -18, B -50, C -66 | `s20/g3a.diff`, `g3b.diff`, `g3c.diff` |

Cyclomatic complexity, summed over OBDLab, `W`, `perception_contradiction.py` and the shim: baseline 1212; G1 1011 (-201); G2 1195 (-17);
G4 1201 (-11); G5 1212 (0); G3 variant C 1222 (+10). OBDLab is 2202 lines of Python at the baseline.

### Measured outputs

Probe scripts: `s20/ob_selfcheck.py <tree> <case>` (O cases) and `s20/ob_extra.py <tree>` (X cases). Outputs: `s20/sc_*.txt`, `s20/x_*.txt`.
"~" means abstained.

| Group | Probe | Baseline | After | Correct |
|---|---|---|---|---|
| G2 | 0.0 V, healthy gas (O6a) | green abstain "no fault detected" | info; text names the O2 voltage outside 0.1-0.9 V | not green, sensor named |
| G2 | 0.95 V, healthy gas (O6c) | SF-001 0.95 | the same info answer | one answer on both sides of the range |
| G2 | 0.2 V / 0.8 V, healthy gas (O8a, O8c) | green abstain | NF-001 0.93 | the same as at 0.45 V |
| G2 | 1990 Jeep, 0.65 V and 0.8 V (O8f, O8g) | SF-001 0.95 | NF-001 0.93 | no sensor fault |
| G2 | 0.05 V with +12/+13 % | LC-001 0.95 | LC-001 0.95 | the lean fault stays |
| G4 | warm open loop, trims 0 or +25 % (O4a, X4e, X4f) | exception | info abstain, gate `OPEN_LOOP` | a result, not green |
| G4 | 8000 rpm, full mode (O4d) | exception | `OBD_INPUT_OUT_OF_RANGE` | refusal |
| G4 | typed CL_FAULT (X4a); coolant 200 C (X4d) | exception | `OBD_INPUT_OUT_OF_RANGE` | no exception |
| G4 | narrowband car with a leftover wideband value (X4c) | refused | NF-001 0.93 | the unread value is ignored |
| G5 | +25 % with pending P0141 (O1b, O1c) | info abstain, trims dropped | LC-001 0.95 | lean |
| G5 | +25 % with permanent or stored P0141/P0161 (O1d, O2a, O2b) | info abstain, trims dropped | SF-008 0.88~ warning | LC-001, as with P0455: **not met** |
| G3 | total +25 % in 5 splits, PART | LC-001, CF-002 or none | LC-001 0.95 in all 5 | one answer: met |
| G3 | total -25 % as 0/-25, FULL (O9e) | none | none | RM-001: **not met** |

### Evidence for each group

- **G1.** The form and `load_corpus.py` were searched for senders, and `apps/`, COMLab, DTCLab, GASLab and DNALab for readers. The v7
  columns for intake air temperature, throttle, drive cycles, misfire counts and trim cells are empty in all 293 cases. Manifold pressure is
  filled in 3 cases, but no OBDLab result that uses it has a reader. One offline tool also reads a deleted field:
  `apps/wired/fl_tasks/capture_upstream_evidence.py:149` (`o2_failure_mode`).
- **G2.** DENSO: "The voltage should fluctuate constantly between 0.1 and 0.9 volts" (`library/research/answers/T-AUD-237_20261208.perplexity.md`,
  OW0078). One reading inside that swing says rich or lean of 1.00 at that moment. It does not give a lambda value.
  - 22 basic verdicts move. Some leave a wrong SF-001 for the family that the corpus expects (PDF-HI-005 and PDF-HI-010 to
    NF-001, PDF-4G-01 to CF-001). Others lose a sensor-fault verdict that rested on the zone lambda (for example EXP-N006, EXP-N015, case_009).
  - The corpus is weak here in both directions: 114 of 293 cases carry 1.0 V, which is a placeholder and no swing value, and
    `load_corpus.py` remaps some voltages (T-AUD-1274).
  - O8h (0.2 V, O2 0.05, CO 0.15, trims 0) goes from SF-002 to NF-001 green. The gas is inside NF-001's own limits, so this is accepted.
    The corpus false-healthy count does not see this case.
- **G4.** Trims carry no O2 feedback in open loop: "A jump to open-loop ... will cause fuel trim to go to zero"
  (`library/topics/05_fuel_mixture_trims/trade/fuel-trim.md:76-80`). The 80 C limit of the deleted gate had no document.
- **G5.** Ford: "The front sensors (HO2S11/HO2S21) are the primary fuel control sensors" (`library/topics/06_air_intake_maf_egr/trade/REVISION
  DATE NOVEMBER 9, 2015.md`, section "Rear HO2S Monitor"). On some cars the rear sensor gives a slow secondary correction. That is not a
  reason to discard the front trims.
- **G3.** Variant A changes LC-001 and RM-001 only; B changes all mixture rules; C adds SF-008.
  - Right family, basic / full: A 231 / 228, B 231 / 229, C 231 / 228, against 238 / 235.
  - 6 catalyst cases move in each mode, 5 of them from CF-002 to LC-001. CF-002 is disputed above, so part of this loss may be a label fault.
  - In FULL, O9e, O10b and O10e still give no diagnosis. Swapping opposite banks still changes the answer in variant C.

### G1 pytest

- Baseline, all suites: OBDLab 675 passed; COMLab 538; registry 1187 (5 skipped); wired 330; UI 210.
- G1, tests unchanged: COMLab 538, registry 1187 and UI 210 pass. OBDLab does not collect, and wired gives 7 errors. Both import deleted names.
- G1 with stand-ins for the deleted names (`s20/ob_compat.py`): OBDLab 307 passed, 339 failed, 29 errors; wired 328 passed, 2 failed.
- The error messages and test names that were read point to deleted fields, enum values, unit conversions and return shapes. The
  failures were not checked one by one. The 2 wired failures are the supercharged and turbocharged projection tests.

## Edge cases with no group

| Row | Why no shared cause | Keep as row or close |
|---|---|---|
| T-AUD-1178 (coolant -40 C) | Already not green since T-AUD-1171. Only the text is missing. | Keep; do it with T-AUD-1238 |
| T-AUD-1238 (why the trims were not used) | A text addition, not a removal | Keep |
| T-AUD-1181 (cleared flag dropped) | The form drops the DTC block (`apps/ui/ui_payload.py:1384`); no OBDLab line decides it | Keep |
| T-AUD-1182 (live MAF unread) | A missing input in the COMLab shim | Keep |
| T-AUD-1183 (CL_FAULT state) | G4 removes the exception only. The form still has no such state. | Keep, smaller |
| T-AUD-1184 (rpm 0 on a running engine) | Only the composition knows the engine state | Keep |
| Markers 24a, 107, 109, 114, 569/912, 770, 836, 841, 845 (9 lines) | Correct input checks, unknown states or notes | No row; keep the code |

Unproven, so they justify no removal:

| Item | Why |
|---|---|
| Frozen total trim is 0.0 (O17) | No reader on the default path |
| Total trim +14 % gives NF-001 (O18) | The correct limit is NEEDS SOURCE |
| P0335/P0340 block the trims (O19) | NEEDS SOURCE; three library searches gave no direct statement |
| 800 rpm is `OFF_TEST_POINT` on HIGH cars (O24) | The only reader is DeltaEngine, which is off by default |
| T-AUD-1274 | A corpus defect, not a car input; keep the row |

## Ledger lines

Common condition: the row runs every suite, migrates the tests that pin the removed code, and measures v7 again with 0 new false-healthy.
The patches touch the same files, so the rows run in this order and not in parallel.

1. **OBDLab: delete inputs with no sender and outputs with no reader (G1).** Closes T-AUD-1185. Diff `s20/g1.diff`, script `s20/patch_g1.py`.
   Pass: 0 of 586 v7 verdicts move, the 56 probes are identical, and OBDLab and wired pass after the test migration.
2. **OBDLab is the one owner of its input checks (G4).** Closes T-AUD-1172 and T-AUD-1173; narrows T-AUD-1183. Diff `s20/g4.diff`.
   Pass: O4a, O4b, O4d, X4a and X4d raise no exception, warm open loop is not green, and 0 v7 verdicts move.
3. **A narrowband voltage is no lambda (G2).** Closes T-AUD-1174, T-AUD-1175 and T-AUD-1176. Diff `s20/g2.diff`.
   Pass: 0.1 to 0.9 V all give NF-001 on healthy gas, a voltage outside names the sensor and is not green, wideband results are unchanged,
   and a session without OBD data does not get NF-001.
4. **Rear O2 codes do not block the trims (G5).** Narrows T-AUD-1177. Diff `s20/g5.diff`.
   Pass: +25 % with P0141 or P0161 uses the trims, and P0131 still blocks them. The SF-008 answer for a stored rear code stays open. Check it
   with T-AUD-1191, where a rear `O2_HISTORY` tag also lifts sensor rules; the link is not proven.

T-AUD-1179 and T-AUD-1180 stay open. Settle CF-002 (T-AUD-1123) first, then measure G3 again.

## Not covered

- **Pytest for G2, G4 and G5** (and for the rejected G3) did not run. By search, `labs/comlab/tests/unit/test_t_aud_1083_zone_reading_detect.py` and
  `labs/comlab/registry/tests/test_t_aud_1264_nf002_retired.py` name the field that G2 removes, so expect failures there.
- **The G1 tests** are not migrated, and the failures with stand-ins were not checked one by one.
- **The combined tree** of G1, G2, G4 and G5 was not proved. The net total of -1167 is a sum, not a measurement. The patches overlap in
  `o2_normalizer.py`, `semantic_consistency_checker.py`, `sensor_signal_translator.py` and `composition.py`.
- **Stage 4 self-check** was skipped (operator 2026-12-26). No second model has seen the groups.
- **Mixed sessions.** Three sessions wrote to this folder between about 13:46 and 14:06, and some outputs were produced again in that time.
  This affects G3 most. The G1, G2, G4 and G5 headline numbers match what this session read at 12:36 (G1) and 13:45 (the others).
- **G2 wideband controls and no-OBD sessions.** The wideband X2w cases did not change. A session with no OBD data was not probed; the new
  `longft1` row is meant to cover it, but a freeze frame can also supply `longft1`.
- **G6** (`patch_g6.py`: text for blocked trims and for -40 C, T-AUD-1178 and T-AUD-1238) has a patch and no proof. It adds lines.
- **`state_bucketing.py`** (154 lines) and its rule file stay, because COMLab requires `rpm_state_bucket`. Its only reader is DeltaEngine, off by
  default. If COMLab deletes DeltaEngine, both can go.
- **The Lambda Perception Delta metric in the UI** shows 0.000 when no lambda exists (`apps/ui/app.py:1107`). With G2 this applies to every
  narrowband car. It is an unknown shown as a value and should become "N/A" in the G2 row.

## Count

census 46 = grouped 27 + ungrouped 14 + unproven 5; groups 5 = accept 4 + rejected 1

Grouped 27 = G1 13 + G2 4 + G4 6 + G5 2 + G3 2. The accepted groups hold 25 members; T-AUD-1177 and T-AUD-1183 are dissolved in part.
The 14 ungrouped are 5 topics (T-AUD-1178, 1181, 1182, 1184, 1238) and 9 marker lines. T-AUD-1183 is counted in G4.

SIMPLIFY: DONE
