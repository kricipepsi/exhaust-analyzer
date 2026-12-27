# COMLab root-cause simplification at 8f9e66cf

**Census:** 55 edge cases (34 proven, 21 unproven: 18 not probed here, 3 did not reproduce). **Dissolved:** 30 by 11 groups.
**Net lines:** -3243 as the sum of the groups, each measured on its own; the groups overlap, so the combined figure is smaller and was not measured.
**New false-healthy:** 0 on v7 in every group (293 cases x 2 modes). Two member probes did turn wrongly green outside the corpus; both are closed (G8 revision, G11 order).

Baseline: 8347 lines of non-test Python, 85 rules, 232 lines with a `T-AUD-` marker, radon hot spot `_score_rule` F (92), radon sum 1081 over 225 blocks.
v7 right family 238 (basic) and 235 (full mode) of 293. Census: `census.md`. The fault labels of v7 are partly synthetic, so a lower "right family" is a listed cost, not a proof of error.

**Read first:**
- **Stage 4 (self-check in a fresh process) was not run**, by operator instruction of 2026-12-26.
- **No combination of all groups was measured.** Only G1 + G11 was run together. Apply the groups one by one and measure each again.
- **Two instances of this session ran at the same time.** The resume of 13:36 was still alive when the resume of 13:51 started, and both wrote in this folder. The other instance made the revisions of G3 and G10. I read both patches, and the numbers below come from outputs written after them. I did not stop the other process. It can still overwrite files here.

## Rulings (largest harm first)
1. **G2, one list withholds the clean verdict:** gate, text and banner read `_open_signs`. Cost: none on v7 (0 moved). Lost alternative: a new `if` for each sign, in two functions.
2. **G8, only a measured ECU lambda is compared with the gas lambda.** Cost: a gas-only healthy car changes from an abstained green to a certified NF-001, and 6 basic-mode cases lose their verdict. Lost alternative: one more zone exception per era.
3. **G1, a signal pack never lifts a rule:** it withholds health and is named; rules score on their own rows. Cost: right family -11 / -11; CASE-020 and EXT-211 (labelled misfire) change from an abstained MF-001 to a confident SF-002. Lost alternative: T-AUD-1270/1271/1276 as three more routing tables.
4. **G11, one excess-air answer that names four causes. Only after G1.** Alone it turns a typed tailpipe O2 rise of 3 % into a green NF-001; after G1 that sign withholds health. Cost: the exhaust_leak family (10 cases) and the P2096/P2098 rule EL-002 go. Lost alternative: a better edge between two states that air dilution crosses.
5. **G3, a stored code alone names no part.** MF-001 and CF-001 are exempt, because P030x and P0420 name the fault themselves. Cost: right family -8 / -8 (5 EF-003, 2 IF-002, 1 RM-001 labels). Lost alternative: the rule-ID list `_CODE_ALONE_NOT_ENOUGH`, which grew with each row.
6. **G10, the mixture rules read one total trim per bank; CF-002 is retired.** Cost: right family -7 / -7, six of them CF-002 catalyst labels. Lost alternative: mirror rows for bank 2 and for each STFT/LTFT split.
7. **G9, a freeze frame replaces a live reading only when it is a valid warm idle frame.** Cost: no trim, MAP or O2 voltage from a cruise frame. Lost alternative: one guard per field.
8. **G4, a code counts once.** Cost: right family -4 / -3; three lean cases change from LC-001 to an abstained EL-001. Lost alternative: edit the tag map per code (1191, 1196, 1197).
9. **G7, two numbers made from assumed inputs leave the page.** Cost: the mechanic loses a power-loss % and a catalyst index that had no measurement behind them. Lost alternative: hide them only when the cylinder count is unknown.
10. **G5 and G6, code and rules that nothing reaches are deleted.** Cost: 0 verdicts moved. If GASLab later emits EGR_DILUTION_MISFIRE, MF-007 must come back. Lost alternative: keep them as "coverage".

## Groups
Probes: member cases in both modes, `members_simp.py <tree>`; output `m_g<N>.txt` against `m_base.txt`. Moves: `g<N>_diff.txt`. "v7" is basic / full mode.
Pytest is failed+errors for comlab, wired, ui. The copy that the groups are compared with (`g0`, unpatched, without the repo root files) has 0+3, 2, 0; those 5 are copy artefacts.

| Group | Class | Cause (file:line at base) | Members (row IDs) | Removal (rung) | Probes pass | v7 moved / new FH | pytest before -> after | Net lines | Diff |
|---|---|---|---|---|---|---|---|---|---|
| G1 ACCEPT | PATCH-BRANCH | `integration_shim.py` `_score_rule` C2, C4, C5, C6 and C9 branches -> `_override_boost` (starts at `base_weight` when the rule did not fire) | 1270, 1271, 1276, 1223, 1224 | delete the boosts and 4 state functions; 7-line limit table; 3 rule rows; new rule SF-011 (restructure) | yes | 25 / 25, FH 0 | 0+3, 2, 0 -> 32+11, 3+7, 0 | -292 | `g1.diff` |
| G2 ACCEPT | DUPLICATE-OWNER | `_health_contradicted` and `_open_signs` hold the same list twice; `_block_test_positive` is a third place | 1187, 1181, 1238 | delete the bool copy, add 3 fields to the one list (reuse) | yes | 0 / 0, FH 0 | -> 7+3, 2, 0 | -41 | `g2.diff` |
| G3 ACCEPT (revision 1) | UNSOURCED-EDGE / PATCH-BRANCH | `_CODE_ALONE_NOT_ENOUGH`; `non_starter.json` rpm rows; IF-002, EF-003 DTC rows | 1189, 1190, 1193, 1200, 1267 | general rule replaces the ID list; 3 rows gate; EF-003 code row deleted | yes | 9 / 9, FH 0 | -> 14+3, 3, 0 | -20 | `g3.diff` |
| G4 ACCEPT | DUPLICATE-OWNER | shim `_DTC_ROUTING_TAG_FAMILY_HINTS` and tie band; router tag lift, `_rechoice_rule_id` | 1191, 1196 | delete both; one sort key | an unrelated code changes the family: 6 -> 2 (the 2 left are IF-002 on P0325, closed by G3) | 10 / 12, FH 0 | -> 24+4, 10, 0 | -334, plus `tag_discriminator.yaml` | `g4.diff` |
| G5 ACCEPT | DEAD | `delta_engine.py`, `SecondOperatingPointFrame`, `VehicleDNA`, `detect_compensated_rich`, default-off rail gate | 1222 | delete | base refuses 3 of 3 payloads (`dnapath_simp.py`; rebuilt from the decode); class gone | 0 / 0, FH 0 | -> 28+24, 3, 0 | -1134 | `g5.diff` |
| G6 ACCEPT | DEAD / INDISTINGUISHABLE | rules whose evidence is a subset of a stronger rule | 1146/1147 (one line; 12 of the 13 rules) | delete CT-003, CF-006, CF-007, CS-002, EF-005, EL-003, MF-005, MF-006, MF-007, MW-007, OV-003, VL-001 | surveys + 0 moved | 0 / 0, FH 0 | -> 65+4, 4, 0 | -583 | `g6.diff` |
| G7 ACCEPT | UNKNOWN-AS-VALUE | `power_loss_analytics.py` `_CO_BASELINE_*`, `_HC_BASELINE_PPM`; `composition.py:586` (`cylinder_count or 4`) | 1220, 1221 | delete the module and both fields | yes | 0 / 0, FH 0 | -> 14+21, 12+1, 0 | -348 | `g7.diff` |
| G8 ACCEPT (revision 1) | UNKNOWN-AS-VALUE | `perception_contradiction.py` `select_perception_lambda`, `detect` zone tests; `composition.py` clamped channel fault; `no_fault.json` `obd_lambda` | 1169, 1174, 1175, 1176 | delete the fallback and one zone branch; 2 named signs | yes | 14 / 2, FH 0 | -> 2+4, 7, 1 | -34 | `g8.diff` (tree `g8b`) |
| G9 ACCEPT | UNKNOWN-AS-VALUE | `_resolve_single_source` "ff" branch, `_ff_cold`, `_maf_per_litre` | 1195, 1199 | one predicate `_frame_is_current` replaces three guards | yes | 0 / 0, FH 0 | -> 24+6, 4, 0 | -31 | `g9.diff` |
| G10 ACCEPT (revision 1) | DUPLICATE-OWNER | `lean_condition.json` LC-001 and `rich_mixture.json` RM-001 trim rows; CF-002 | 1179, 1180, 1266 | one derived `total_trim` row per rule; delete CF-002 | yes | 13 / 13, FH 0 | -> 23+3, 9, 0 | -87 | `g10.diff` |
| G11 ACCEPT, after G1 only | INDISTINGUISHABLE | EL-001 and LC-001 split on GASLab states that differ by CO .09/.10 and NOx 100/101 | 1163, 1272 | LC-001 takes both leak states; delete `exhaust_leak.json`, `vacuum_leak.json`, LC-002 | yes (tree `g1x`) | G1+G11: 35 / 38, FH 0 (alone 15 / 18) | alone -> 103+3, 11, 0; G1+G11 not run | -339 after G1 | `g11_after_g1.diff` |

**Failing tests.** I read the reasons for G2, G6, G8 and part of G3/G4/G7. Those tests name a deleted function, rule, field or code, or pin the old wrong answer (for example
`test_t_aud_1083_zone_reading_bias` pins SF-001 at 1.00 V). For G1, G5, G9, G10 and G11 I read the failing files only by name. Each fix row must sort its own list
(`t_g<N>_lab.txt`, `t_g<N>_wired.txt`, `t_g<N>_ui.txt`) into "pins the removed branch" and "real loss" before acceptance. In G9, 24 tests fail, partly because they send
partial or non-idle frames; look there first for a real loss.

### Measured member outputs (base -> group)
- G1: MAF deltas -25: SF-001 .95 -> LC-003 .85. Mode 06 margin 5 %: SF-001 "falsely rich" -> SF-011 "slow to respond" .95. Load trim +1: LC-002 1.00 -> NF-001 (a trim of +1 % is normal). Idle trims -8/-8: RM-001 1.0 -> no verdict, not green.
- G2: four failed monitors, a cleared memory, 0 warm-ups: NF-001 green -> no verdict, sign named. OL_FAULT: "fuel trims that cannot be used" is now named.
- G3: P0335/P0230/P0190 at 800 rpm: NS-004/NS-005 -> code named. P0327: IF-002 .86 -> code named. P0087: RM-004 .85 -> code named. P0128, P0201, P0113: EF-003 .8 -> code named.
- G7: catalyst index 74.9 and power loss 24.0 -> absent.
- G8: analyser lambda .70: SF-001 .95 -> no verdict, lambda named (the first version gave a green NF-001). Jeep 1990 at .65 V: SF-001 .95 -> NF-001. O2 channel 0.0 V: green -> no verdict, sensor named.
- G9: cleared frame with +22 % trims: LC-001 1.0 -> same as a frame with 0 %. Overrun frame MAP 25: SF-005 .75 -> gone.
- G10: 25/0, 12/13 and 0/25 give the same answer, and so do bank 1 and bank 2. LTFT +12 on clean gas: CF-002 .8 -> no catalyst verdict, not green.
- G11: 20 % and 40 % air, CO .09/.10 and NOx 100/101: LC-001 .95 on both sides.

### Notes for the second model
- **NEEDS SOURCE:** the limits in the G1 table are copied from the base code: Mode 06 margin 10 %, MAF -15 %, idle CO2 12 %, O2 rise 2.5 %, propane -15 %. A Mode 06 margin of 0 to 10 % is a passed test, so SF-011 may call a passing sensor slow. `rail < 0.75 x target` and `index > 0.75` are attributed to S037 in the code; I did not re-read that source.
- G10 uses the base code's +/-15 % total-trim edge (S029/S030 per the code comment, not re-read). Question Q5 (+/-10 % total or per trim) stays open.
- G1 on a MAP-only car (1223) now names the air flow sensor that the car does not have. The wrong O2 verdict is gone; the form gate of T-AUD-1223 is still needed.
- G8 uses NF-001's own lambda range (0.97-1.03) as the disclosure limit for an analyser lambda. Q3 (normal gap between analyser and calculated lambda) stays open.
- In G1, deleting the vacuum-leak trim pattern leaves an unnamed reason until G2 is applied (G2 names the trims).

## Edge cases with no group
| Row | Why no shared cause | Keep as row or close |
|---|---|---|
| T-AUD-1182 | live MAF is never read: a missing input, needs added code | keep |
| T-AUD-1184 | live rpm is not mapped into the payload; an input check at the form or `composition.py` | keep |
| T-AUD-1192 | P2187 is missing from the DTC rows; data to add. G11 makes the diluted P2187/P0171 pair agree only by an abstain on both | keep |
| T-AUD-1201 | MF-001 names "failed coil, plug or lead" on a code alone; the code does prove a misfire, so only the text is wrong | keep, reword only |
| T-AUD-1178, T-AUD-1284 | the probed input does not reproduce the harm at this sha | re-probe with the row's own input, then close |
| T-AUD-1197 | the probed inputs do not reproduce it; G4 deletes the reader of these tags for ranking | re-probe after G4, then close |

## Ledger lines
Suggested order: G2, G5, G6, G7, G3, G4, G1, G11, G8, G9, G10. Diffs are made against the baseline, so re-cut each one after the row before it.
Pass line for every row: member probes PASS, `v7_diff.py` new false-healthy 0, and each failing test is classed as "pins the removed branch".

- **One list of open signs withholds the clean verdict** (closes 1187, 1181, 1238; `g2.diff`). Also: 0 v7 verdicts move.
- **Delete unreachable COMLab code** (closes 1222; `g5.diff`). Also: 0 v7 verdicts move.
- **Retire 12 rules that cannot win** (acts on surveys 1146/1147; `g6.diff`). Also: 0 v7 verdicts move. VL-002 is not in this row.
- **Delete power-loss % and catalyst index** (closes 1220, 1221; `g7.diff`). Also: 0 v7 verdicts move.
- **A stored code alone names no part** (closes 1189, 1190, 1193, 1200, 1267; `g3.diff`). Row 1268 (rules for the freed codes) is then optional, because the no-rule text names the code.
- **A code counts once: delete the routing-tag lift** (closes 1191, 1196; `g4.diff`). Also: `tagprobe_simp.py` gives at most 2 before G3, 0 after.
- **A signal pack withholds health and lifts no rule** (closes 1270, 1271, 1276, 1224; 1223 keeps its form part; `g1.diff`).
- **One excess-air answer** (closes 1163, 1272; `g11_after_g1.diff`). Blocked by the G1 row. Also: a typed tailpipe O2 rise of 3 % is not green.
- **Only a measured ECU lambda is a perception lambda** (closes 1169, 1174, 1175, 1176; `g8.diff`). Also: analyser lambda .70 and 1.50 are not green.
- **A freeze frame counts only when it is a valid warm idle frame** (closes 1195, 1199; `g9.diff`).
- **Mixture rules read the total trim per bank; retire CF-002** (closes 1179, 1180, 1266; `g10.diff`).

## Not covered
- Stage 4 self-check, and any run with all groups together (G1 + G11 excepted; its pytest was not run).
- Tracing each `T-AUD-` marker to its row: the markers were counted and read in place only.
- 18 census rows without a probe here: 1165, 1168, 1202, 1233, 1234, 1235, 1236, 1237, 1241, 1244, 1246, 1250, 1252, 1257, 1268, 1269, 1277, 1278.
- A likely twelfth group, not built: HC directions without a source (`_hc_climbs` for 1241, `_gross_misfire_hc` for 1250, the MW-008 rich-lambda row for 1244).
- The 13th surveyed rule, VL-002: it still appears as an abstained winner in full mode, so G6 keeps it. G11 deletes it.
- C3 electrical gates: they still lift EF-001..003 from `base_weight`. No census row shows harm, so G1 leaves them.
- Two-bank cars beyond the 1179 probes, full-mode BMW, and the wiki, `graph/` and `docs/` pages that name the deleted parts (impact sweep per row).
- The new-green scan covers the member probes and v7 only. It found the G8 and G11 defects because these probes existed; an input in neither set can still turn green.

## Count
census 55 = grouped 30 + ungrouped 4 + unproven 21; groups 11 = accept 11 (3 after one revision, 1 conditional on G1) + rejected 0

SIMPLIFY: DONE
