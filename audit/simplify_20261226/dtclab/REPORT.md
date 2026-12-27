# DTCLab root-cause simplification at 8f9e66cf
**Census:** 29 edge cases (28 proven, 1 unproven; `d11844/census.md`). **Dissolved:** 12 by 2 groups, and 1 more (T-AUD-1191) that no longer reproduces.
**Net lines:** -742 (G1 -719, G3 -23; tests not counted). **New false-healthy:** 0.

"Proven" means that a probe reproduced the case in this run or in the audit T-AUD-1154, or, for the 9 patch markers, that the branch is in the code. Only the members of G1 and G3 were re-run here.
Stage 4 (self-check) was skipped on the operator's instruction of 2026-12-26. Each result below was measured once in its final form.
All paths are under `C:/4DApp/recheck/scratch/simp_dtclab_20261226/` unless they are written in full.

## Rulings (largest harm first)
1. **G3, a stored code opens only a rule whose fault its SAE J2012 title names; ACCEPT.** A running car no longer gets "Will not start",
   P0087 no longer names a leaking GDI pump, and P0128 no longer names disabled fuel control. Cost: four corpus cases per mode (all P0113, IAT circuit
   high, with trims 0 and loop status CL) lose EF-003 and give an abstain. Lost alternative: "no rule fires on a code alone" for every rule
   (`g3u`): it cost 8 right families in basic mode, because P0300 and P0420 do name their own fault.
2. **G1, one table of code titles replaces the routing-tag channel; ACCEPT.** The table feeds the same +0.10 lift. Cost: CASE-010 in full mode moves
   from an abstained SF-008 to a confident EL-001 (corpus family sensor_fault, code P0101), because P0101 no longer lifts the lean family.
   Lost alternative: delete the lift too (`g1b`): right family -4 per mode, four verdicts became a tie, three wrong verdicts became confident.

## Groups
| Group | Class | Cause (file:line) | Members (row IDs) | Removal (rung) | Probes pass | v7 moved / new FH | pytest before -> after | Net lines | Diff |
|---|---|---|---|---|---|---|---|---|---|
| G1 | DUPLICATE-OWNER | What a code means is written five times: `routing_tag_map.yaml`, three `DTCRoutingTag` enums, `tag_discriminator.yaml`, `_DTC_ROUTING_TAG_FAMILY_HINTS` (`integration_shim.py:300`) and the rule rows | T-AUD-1192, 1196, 1197, 1191 (tag part); patches T-AUD-1115, 848, 694/762, 675-D3 | delete the mapper, both YAML files, the enums, the DTCLab DNA view, the coolant tags and MONITOR_ABORTED; one title table in the shim | 1192 yes; 1196 and 1197 by construction (see below) | basic 0, full 1 of 293 / 0 | see "Tests" | +52 -771 | `d11844/g1.diff` |
| G3 | INDISTINGUISHABLE | A rule row accepts a code whose title names another part: `ignition_fault.json` IF-002, `rich_mixture.json` RM-004, `ecu_fault.json` EF-003; `misfire.json:9` names a part; the no-start gate has one direction (`integration_shim.py`, T-COMA-1) | T-AUD-1189, 1190, 1193, 1200, 1201 | delete 13 codes and one DTC row; reword MF-001; `and ... is not` becomes `!=` in the gate | 5 of 5 | basic 4, full 4 of 293 / 0 | see "Tests" | +6 -29 | `d11844/g3.diff` |

### Member probes (`d11844/member_probe.py <tree>`, through the form, basic and Citroen 2010; `m_base.txt`, `m_g1.txt`, `m_g3.txt`)
| Row | Input | Before | After |
|---|---|---|---|
| 1192 | P2188 | abstain | RM-001 1.0, as P0172 |
| 1192 | P0421 | abstain | CF-001 1.0, as P0420 |
| 1192 | P0314 | abstain | MF-001 1.0, as P0300 |
| 1192 | P2187 on diluted gas | abstain, no fault named | VL-002 .75 abstained, as P0171 |
| 1192 | P2181 (cooling system) | abstain | abstain, correctly not a mixture code |
| 1189 | P0335, P0230 at 800 rpm (full mode); P0190 with HC 120 (both modes) | NS-005 or NS-004 .80 "Will not start" | abstain that names the code |
| 1190 | P0327 (full mode); P0332 with HC 120 (both modes) | IF-002 .86 "Weak spark or pre-ignition" | abstain that names the code |
| 1193 | P0087 on clean gas | RM-004 .85 "high-pressure pump leaking fuel into the oil" | abstain that names the code |
| 1200 | P0128, loop status CL | EF-003 .80 "Closed-loop fuel control off" | abstain that names the code |
| 1201 | P0301 on clean gas | MF-001 1.0 "failed coil, plug or lead" | MF-001 1.0 "Misfire: check spark, fuel and compression" |
| control | healthy car | NF-001 .93 green | NF-001 .93 green |

- T-AUD-1191 does not reproduce at this commit: diluted gas with P0141 gives an abstain, not SF-001 1.0. Its P0327 half was IF-002, which G3 removes.
- T-AUD-1196 and 1197 showed no wrong verdict in these probes (lean gas with P0101 or P0115, misfire gas with P0335: same answer with and without
  the code). They are contract defects. G1 dissolves them because the wrong tags no longer exist.

### Tests
Baseline: dtclab 573, comlab 1725 (5 skipped), wired 330, ui 210, all passed.
- **G3:** dtclab 573 passed, ui 210 passed, comlab 7 failed, wired 1 failed. Six of the eight pin the removed code rows (EF-003 code list,
  RM-004 without P0087). Two pin the list of prune reasons (`test_integration_shim.py:981`, `test_router_spans.py:250`): a running session now
  records `family_gate` for the no-start rules. The recorded key still reads `will_not_start`, so the row must give it a neutral name.
- **G1, decision part only** (new table in use, old symbols still importable): dtclab 573 passed, ui 210 passed, comlab 23 failed, wired 4 failed.
  The failures use the deleted discriminator table, mock a payload with only `routing_tags`, set tags on the observation, or name the
  deleted loader (EP-COM-06).
- **G1, complete:** ui 210 passed; corpus result identical to the decision part. The dtclab suite does not load (its `conftest.py` imports `dna_view`),
  and 14 comlab and 3 wired files do not import. Three of those 14 failed only because the throwaway tree had no `harness/` folder. **The complete G1 has therefore
  no full pytest result**; the row must migrate those tests first.

### Domain basis
- Code titles: `C:/4DApp/library/standards/SAE.md` (SAE J2012): P0087 :1208, P0128 :1342, P0171-P0175 :1429-1433, P0314 and P0316 :1798-1800, P0325 :1815,
  P0420-P0422 :1991-1993, P2177-P2180 :4408-4417, P2187-P2194 :4424-4437. P2181-P2186 are not mixture codes.
- The +0.10 lift is unsourced (T-FX-REG-3, tuned on the corpus). G1 keeps the number: **NEEDS SOURCE**, or a later removal.
- IF-002 still fires on P0324. Its claim of pre-ignition from that code is **NEEDS SOURCE**.

## Edge cases with no group
| Row | Why no shared cause | Keep as row or close |
|---|---|---|
| T-AUD-1177 | the cause is OBDLab's list of blocking O2 codes, not DTCLab | keep (OBDLab) |
| T-AUD-1124 | which cam code names which rule; COMLab rule data | keep (COMLab) |

## Ledger lines
- **DTCLab: one title table replaces the routing-tag channel.** Closes T-AUD-1191, 1192, 1196, 1197. Diff `d11844/g1.diff`. Pass line: P2188, P0421 and P0314
  answer as P0172, P0420 and P0300; v7 moves only CASE-010 (full); 0 new false-healthy; all four suites green after the test migration.
- **Rule rows accept only codes whose title names the fault.** Closes T-AUD-1189, 1190, 1193, 1200, 1201. Diff `d11844/g3.diff`. Pass line: the five member
  probes above; v7 moves only the four P0113 cases per mode; 0 new false-healthy; suites green after the eight pins are updated.

## Not covered
Three groups were designed and scripted, but not proven. No claim is made for them.
- **Freeze frame** (UNKNOWN-AS-VALUE, DEAD): make every frame value optional, delete the three lists of 12 mandatory fields, the seven `ff_*` flags and the
  historical-context classifier. Members: T-AUD-1181, 1194, 1199, 1202; patches 675-D4, 601, 92 (two). Lead for 1199: a clear erases the
  frame (`library/research/answers/snapon.md:517`, "Freeze Frame data is erased whenever codes are cleared"), so a frame that is present may be newer
  than the clear, and the "invalidated" flag may rest on a wrong premise. 98/69/EC 6.5.1.1 supports 1194 ("if available").
- **Idle frame** (PATCH-BRANCH): the idle window that guards the frame MAF also guards the frame MAP. Member: T-AUD-1195.
- **Typed evidence** (DUPLICATE-OWNER): Mode 06 rows feed the one existing margin check; brackets, repeated rows and incomplete rows are read or refused.
  Members: T-AUD-1187, 1188, 1198; patch 675-D5.
- The interaction of G1 and G3 in one tree, and any second-model review.
- Unproven: T17 (is a Mode 06 margin of exactly 0 a pass or a fail?), NEEDS SOURCE (SAE J1979).
- Eleven freeze-frame inputs have no reader in COMLab (load, speed, IAT, throttle, ignition and the extended fields except the B1S1 voltage). Their removal from the form was not measured.
- Two other sessions worked on this row at the same time (`simp-dtclab` [199572] and an earlier process of this one). They may hold results for the three
  unproven groups. The G1 clean-up script was edited by one of them; the two diffs here were built and measured in this session's own trees (`tw_simp_dtclab/r3_*`).

## Count
census 29 = grouped 13 + ungrouped 2 + unproven 1 + grouped but not proven 13; groups 5 = accept 2 + rejected 0 + not covered 3

SIMPLIFY: DONE
