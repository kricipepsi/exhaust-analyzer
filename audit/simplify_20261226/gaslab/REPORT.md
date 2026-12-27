# GASLab root-cause simplification at 8f9e66cf

**Census:** 82 edge cases (19 proven, 63 unproven: 10 open rows not probed here, 53 past patch markers with no present harm). **Dissolved:** 15 by 7 groups; 18 patch markers go with them.
**Net lines:** -920 as the sum of seven single-group diffs (labs +55 -928, wired +2 -49). The groups overlap, so the combined figure is smaller; it was not measured.
**New false-healthy:** 0 on v7 in every group (293 cases, basic and full mode).

Baseline: 2360 lines of lab Python, 35 ontology boxes, radon hot spots `apply_differentiators` F (160) and `_definitive_match` F (64), radon sum 532.
v7 right family: 238 basic, 235 full mode, of 293. Census: `census.md`.

**Read first**
- **Stage 4 (self-check in a fresh process) was not run**, by operator instruction of 2026-12-26.
- **No combination of the groups was run.** Each group is proven alone, from the baseline. Measure again after each one is applied.
- **Apply G2 before G1.** G1 alone lets HC 80 -> 35 ppm fall through to worn valve seals (MW-002 .85); base gives no verdict. G2 removes that part.
- **G3 breaks an accepted test** (T-AUD-1144); see "Notes on the proof".
- G4 overlaps COMLab group G11 (`../simp_comlab_20261226/REPORT.md`). Author them as one row, T-AUD-1272.
- `g7.json` comes from a half-copied tree and is void; the valid file is `g7_final.json`. This session did not make `tw_simp_gaslab/work` or `runw.sh`, and used neither. Another instance probably wrote in this folder at the same time.

## Rulings (largest harm first)
1. **G2, gas names no worn-engine part.** Rings, valve seals, worn engine and turbo go, with the whole idle-to-2500 wear block. Cost: MW-001, MW-002, MW-004, MW-008 and MW-009 get no gas state; HC 300 now reads "match no known fault or healthy pattern"; one wrong RM-002 and one abstained IF-003 are lost. Lost alternative: move the bands (rows 1246, 1248); the rows found no source for a band.
2. **G4, excess air is one answer.** The leak box and its three helper rules go; LC-001 names intake leak, too little fuel, exhaust leak and probe. Cost: right family -4 / -4, all exhaust_leak labels; a 40 % diluted sample with trims 0 was refused and now gets that answer. Not acceptable without the new LC-001 text: alone it says "unmetered air" at .95. Lost alternative: keep the leak box and split on trims; a missing trim still leaves two names for one gas.
3. **G3, an equipment flag plus idle gas names no part.** EGR valve and intake-valve carbon go; EVAP needs the trim fade that its source describes. Cost: era3_005 loses its correct RM-005 (it has a stored P0456 and no 2500 trim). Lost alternative: gate each box on one more reading.
4. **G1, a decoded car has the same healthy window as any car.** Certificate lambda and CO windows go, with TIMING_RETARDED and FLAT_CAMSHAFT, whose boxes are the healthy box made wider. Cost: P0011 on healthy gas goes from CT-007 .9 to no verdict in full mode, as in basic; the text still names the stored code. With NOx 60 the same P0011 goes from no verdict to CT-007 .9. Lost alternative: a +/-.03 window round the target.
5. **G5, sample validity has one owner.** One rounded gas sum; `process()` alone decides if a 2500 sample counts, and only VALID counts. Cost: a suspect 2500 sample (sum 17.5-18) is dropped and withholds the healthy verdict. Lost alternative: add a check to each reader.
6. **G6, cam timing is decided once.** The second copy in `_definitive_match` goes; the boxes and the 2500 gate stay. Cost: some 2500-confirmed cam readings outside the boxes' limits lose the cam state (0 in v7). Lost alternative: keep both copies aligned by hand, as T-AUD-829 and 978 did.
7. **G7, what no input reaches is deleted.** Cost: 0 verdicts moved. Lost alternative: keep the "reserved" enums for a future caller.

## Groups
Probes: `gl_probes.py <tree>`; full output `probes_g<N>.txt`, change against base `pdiff_g<N>.txt`. Corpus: `g<N>.json` (G7: `g7_final.json`) against `base.json`.
Patch scripts: `patches/g<N>.py`. "v7 moved" is basic / full mode. Pytest is failed + collection errors in the GASLab suite; before is 0 + 0 (734 passed).

| Group | Class | Cause (file:line) | Members (row IDs) | Removal (rung) | Probes pass | v7 moved / new FH | pytest before -> after | Net lines | Diff |
|---|---|---|---|---|---|---|---|---|---|
| G1 ACCEPT | INDISTINGUISHABLE, UNSOURCED-EDGE | `rule_engine.py:160-195`; ontology TIMING_RETARDED, FLAT_CAMSHAFT | 1167, 1168, 1219 | delete the windows, both boxes, 4 DNA fields and their wiring | yes: base car NORMAL in basic, Citroen and BMW; P0011 and P0016 equal in all three | 0 / 2 (VL-002 abstained -> no pattern, both no_fault; right family +2 full) / 0 | 0 + 0 -> 14 + 2 | -81 labs, -31 wired | `g1.diff` |
| G2 ACCEPT | INDISTINGUISHABLE | `resolution.py:528-608`; ontology WORN_*, POA_SIGNATURE | 1241, 1245, 1246, 1248, 1160 residue | delete the block, 4 boxes, the unused rpm route, `_resolve_candidates` | yes: no MW-001, 002, 004 or 009 on any member; on the BMW some members still give MF-008 until G3 | 3 / 3 (right family +1 / +1) / 0 | 0 + 0 -> 64 + 2 | -236 | `g2.diff` |
| G3 ACCEPT | INDISTINGUISHABLE | ontology EGR_STUCK_OPEN, GDI_INTAKE_VALVE_CARBON; `rule_engine.py:609-656`; `resolution.py:142-218` | 1166, 1218 | delete 2 boxes and 4 helpers; the EVAP trim fade becomes required | yes: 1166 gives one answer in basic, Citroen and BMW; 1218 CO .90/.91 and NOx 100/101 name no EVAP or EGR part; the EVAP control keeps its state | 1 / 2 (right family -1 / 0) / 0 | 0 + 0 -> 49 + 3 | -161 labs, -16 wired | `g3.diff` |
| G4 ACCEPT (revision 1) | INDISTINGUISHABLE | `rule_engine.py:70-131, 427-438, 544-549`; ontology EXHAUST_AIR_LEAK | 1163 (= 1272) | delete the box, 3 helpers, 2 arms; reword LC-001 | yes: both edge pairs and both dilutions give LC-001 .95 | 5 / 5 (right family -4 / -4) / 0 | 0 + 0 -> 43 + 0 | -109 | `g4.diff` |
| G5 ACCEPT | DUPLICATE-OWNER | gas sum in 4 places; 2500 validity in 7 | 1170, 1289 | reuse one helper; delete 6 repeated checks | yes: 14.00 VALID, 18.00 EXTERNAL_O2_SUSPECT, 13.99 and 18.01 refused; 1289 no longer names seals | 0 / 0 / 0 | 0 + 0 -> 4 + 0 | +1 | `g5.diff` |
| G6 ACCEPT | DUPLICATE-OWNER | `rule_engine.py:470-520, 564-586` against `resolution.py:427-505` | 1058 residue | delete the second copy and `cam_timing_rule` | yes: idle HC 1100 names no direction (verdict MF-001, as before); the 978, 983 and 990 controls are unchanged | 0 / 0 / 0 | 0 + 0 -> 9 + 0 | -89 | `g6.diff` |
| G7 ACCEPT | DEAD | ontology `requires_dtc`, SAMPLE_INVALID and COOLANT boxes; `resolution.py:281-325, 402-406, 688`; 3 enums in `contracts.py` | G14 | delete | yes: no probe changed | 0 / 0 / 0 | 0 + 0 -> 7 + 5 | -198 | `g7.diff` |

Notes on the proof
- G5 adds one net line: the shared sum needs a function, and it replaces four sums.
- Radon sum of the lab, G1 to G7, one at a time: 526, 463, 493, 507, 527, 494, 511. `_definitive_match` falls from F (64) to D (26) in G6; `apply_differentiators` falls from F (160) to F (108) in G2.
- The failing GASLab tests are listed in `ptf_g<N>_gaslab.txt`. By name they sit with the removed boxes, helpers and fields. I did not read each assertion. Some failures can come from the copy: the group trees leave out `audit/` and `Vault/`.
- **T-AUD-1144 and G3:** 3 cases of `test_t_aud_1144_decat_needs_closed_loop.py` fail. A de-cat car with an unproven loop gave a part (RM-005 or MF-008); it now abstains with the info banner and family `no_fault` (`decat_gl.py`). It is not green, and the text says that the readings match no healthy pattern. The row must either move that assertion to the banner or change the family of an abstained answer in COMLab.
- G5: the sum-18.00 probe aborted before and now gives SF-001 .95. The probe enters analyser lambda 1.0 on lean gas, so this looks like the T-AUD-1169 path.
- COMLab pytest: 1725 passed in all seven groups. Wired pytest ran on G1 (393 passed) and G3 (7 failed: 4 from T-AUD-1059, 3 from T-AUD-1144), the two that touch `composition.py`. An early G2 tree (POA box still in) gave 4 failed, 389 passed (`pt_g2_wired.txt`). UI pytest was not run.

## Edge cases with no group
| Row | Why no shared cause | Keep as row or close |
|---|---|---|
| 1159 | GASLab emits the coolant state; COMLab ranks MF-001 over it | keep, COMLab |
| 1228, 1233 | the NS-001 text says "no fuel"; the cranking state is only its trigger | keep as one wording row, COMLab |
| 1235 | the shim removes every non-starter alternative; GASLab already refuses the sample | keep, COMLab |

## Ledger lines
Suggested order: G7, G5, G6, G2, G3, G1, then G4 with T-AUD-1272. All share `rule_engine.py`, `resolution.py` or the ontology, so they do not run in parallel. Common pass line: v7 0 new false-healthy, and only the moves listed above.
1. **G7 Delete GASLab states, helpers and enums that no input reaches.** Closes audit item G14. `g7.diff`. Pass: 0 v7 moves, no probe changes.
2. **G5 One gas sum and one 2500 validity decision.** Closes 1170, 1289. `g5.diff`. Pass: 14.00 VALID, 18.00 suspect, a suspect 2500 sample confirms nothing.
3. **G6 One owner for cam timing.** Closes no open row. `g6.diff`. Pass: idle HC 1100, O2 2.0 names no direction; the 978, 983 and 990 probes are unchanged.
4. **G2 Gas names no worn-engine part.** Closes 1241, 1245, 1246, 1248 on the GASLab side; the COMLab MW rule texts stay in those rows. `g2.diff`. Pass: no WEAR probe gives MW-001, MW-002, MW-004 or MW-009.
5. **G3 No part from idle gas and an equipment flag.** Closes 1166 and 1218 on the GASLab side. `g3.diff`. Pass: the 1166 probes give one answer in basic, Citroen and BMW; no 1218 probe names EVAP or EGR; the 1144 test is settled. That a stored P0400-P0408 or P0456 points to its system stays open.
6. **G1 One healthy window for every car.** Closes 1167, 1168, 1219. After G2. `g1.diff`. Pass: base car NORMAL in all modes; P0011 and P0016 equal in basic and full mode. Follow-up: the FLAT_CAMSHAFT exception in `integration_shim.py:1572` is then dead.
7. **G4 One excess-air answer.** Closes 1163 with 1272. `g4.diff`. Pass: CO .09/.10, NOx 100/101 and 20/40 % air give one answer that names all four causes.

## Not covered
- Stage 4 self-check, and any run of several groups together.
- Ten open rows that were not probed here: 1162, 1165, 1169, 1209, 1210, 1237, 1244, 1250, 1252, 1257. Their owner is composition, COMLab, VINLab or the UI, or they need a source.
- 35 patch markers that no group touches. They have no probe of present harm.
- Vacuum regulator against GDI pump (RM-006, RM-004): one box, and the fuel type picks the part, as in G3. No probe of harm, so UNPROVEN.
- Docs, vocabulary, wiki, claim registers and test updates for the removed states.
- **NEEDS SOURCE:** the healthy idle NOx limit (50 in the box, 100 in GAS_VOCABULARY 10.5); the 2500 rpm cam bands kept in G6, which cite only our own wiki; the 14 % floor.

Sources: G2 rests on the rulings in rows 1241, 1245, 1246 and 1248 (answers 64 and 64.followup, which I did not open again) and on `external_research/answers/01.answer.md:187` (low compression raises HC most at low rpm). G4 rests on physics: air added after combustion and air left over from it give the same dry gas.
No new `DISPUTE:` line.

## Count
census 82 = grouped 15 + ungrouped 4 + unproven 63; groups 7 = accept 7 + rejected 0

SIMPLIFY: DONE
