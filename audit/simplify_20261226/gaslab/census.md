# GASLab edge-case census at 8f9e66cf (T-AUD-1291)

Probe = case name in `gl_probes.py`; actual output in `probes_base.txt`. Paths are relative to `labs/gaslab/gaslab/`.

## A. Known edge cases (29: 19 proven, 10 not probed here)
| # | Row | Where | Symptom, harm | Probe |
|---|---|---|---|---|
| 1 | 1167 | rule_engine.py:183-187 | decoded car: lambda window +/-.005, healthy lambda 1.007 is TIMING_RETARDED; P0011 gives CT-007 in full mode and no verdict in basic. WRONG | HEALTHY `1167 *` |
| 2 | 1219 | rule_engine.py:192-193 | certificate CO .008 makes CO .05 abnormal. WRONG, UNSTABLE | HEALTHY `1219 *` |
| 3 | 1168 | ontology FLAT_CAMSHAFT | healthy gas with NOx 51-100 is a camshaft state. WRONG label | HEALTHY `1168 *` |
| 4 | 1241 | resolution.py:543-561 | HC rise idle to 2500 names rings, MW-001 .85. WRONG | WEAR `1241 *` |
| 5 | 1245 | resolution.py:569-578 | HC 550 names the turbo, MW-009 1.0. WRONG | WEAR `1245 *` |
| 6 | 1246 | resolution.py:534-542 | HC 300 with a clean 2500 names valve seals, MW-002 .95. WRONG | WEAR `1246 *` |
| 7 | 1248 | resolution.py:562-568, ontology WORN_ENGINE | idle HC 200 names a worn engine, MW-004 .8. WRONG | WEAR `1248 *` |
| 8 | 1160 (done), residue | ontology WORN_ENGINE CO2 max 14.4 | CO2 14.4 worn engine, 14.5 nothing. UNSTABLE | WEAR `1160 *` |
| 9 | 1166 | ontology EGR_STUCK_OPEN, GDI_INTAKE_VALVE_CARBON | equipment flag picks MF-008 (BMW) or MW-010 (Citroen). WRONG | EGREVAP `1166 *` |
| 10 | 1218 | ontology EVAP_CANISTER_SATURATED, EGR_STUCK_OPEN | de-cat: CO .90 nothing, .91 EVAP canister .9. UNSTABLE | EGREVAP `1218 *` |
| 11 | 1163 (= 1272) | rule_engine.py:70-131, 427-438, 544-549; ontology EXHAUST_AIR_LEAK | CO .09/.10, NOx 100/101, 20/40 % air flip LC-001 / EL-001. WRONG | EXCESS `1163 *` |
| 12 | 1170 | validity_gates.py:27; rule_engine.py:103, 122, 431 | 14.00 and 18.00 abort. WRONG | SUM `1170 *` |
| 13 | 1289 | process.py:49; resolution.py:163, 190, 555, 602, 607 | suspect 2500 sample (sum 17.7) confirms valve seals. WRONG | WEAR `1289 *` |
| 14 | 1058 (done), residue | rule_engine.py:475-520 | above HC 1000 the second cam path still names a direction from idle gas. WRONG label | CAM `1058 idle only HC 1100 O2 2.0` |
| 15 | G14 (audit) | ontology requires_dtc boxes; contracts.py reserved enums; resolution.py:281-325 | states no input can give. DEAD | `cap_base.json` line hits; G7 moves 0 |
| 16 | 1159 | COMLab ranking (the GASLab state is right) | block test and misfire gas: MF-001 .95 hides the coolant finding | COOLANT `1159 *` |
| 17 | 1228 | rule_engine.py:706-712; NS-001 text | no crank, probe in air: NS-001 .8 | CRANK `1228 *` |
| 18 | 1233 | NS-001 text | no-spark HC 20000 reads "no fuel" | CRANK `1233 *` |
| 19 | 1235 | integration_shim.py non-starter filter | running gas on "Won't start": NS-NO-RULE, reason not named | CRANK `1235 *` |
| 20-29 | 1162, 1165, 1169, 1209, 1210, 1237, 1244, 1250, 1252, 1257 | composition, COMLab, VINLab, UI, or NEEDS SOURCE | see the ledger row | UNPROVEN here (not re-probed) |

## B. Patch markers in the lab (55 rows, 53 not already in A)
Past fixes with no probe of present harm: UNPROVEN by guardrail 1. `markers_gl.py` lists the ones that leave with a group:
- G2: 157, 557, 558, 635, 637, 989, 994, 1036 (and 1160, in A).
- G3: 534, 982, 988, 1060. G4: 575, 968. G6: 829. G7: 506, 803, 830.
- Left (35, and 1058 in A): 20, 358, 369, 370, 372, 374, 528, 541, 549, 555, 624, 629, 673, 835, 921, 967, 969, 971, 972, 974, 975,
  978, 979, 987, 990, 996, 1043, 1061, 1062, 1063, 1068, 1071, 1121, 1144, 1161.

Total 82 = 29 + 53.
