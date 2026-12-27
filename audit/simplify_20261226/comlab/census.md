# COMLab edge-case census (T-AUD-1290, sha 8f9e66cf)

Sources: open rows of `repo/apps/wired/audit_tasks/PROGRESS.md` whose wrong value is decided in `labs/comlab`, `LAB_AUDIT_MAP.md`,
`comlab_20261224/REPORT.md` and the per-lab `*_compare/COMPARE.md` reports. Probe column: a row id is a case in `members_simp.py`
(base output `m_base.txt`). Out of the count: rows decided in another lab, the form or the harness (for example 1159, 1161, 1162, 1166,
1167, 1170-1173, 1177, 1183, 1185, 1188, 1194, 1198, 1203-1219, 1225-1232, 1248, 1249, 1251, 1265, 1273-1275, 1283), and rows already fixed.

| # | Row | Decided at (base) | Symptom / harm | Probe |
|---|---|---|---|---|
| 1 | 1270 | shim `_score_rule` C6/C4 bias -> `_override_boost` | slow O2 test names "falsely rich" SF-001 .95 / WRONG | 1270 |
| 2 | 1271 | shim C5 -> `_override_boost` | healthy gas + load trim +1 -> LC-002 1.00 / WRONG | 1271 |
| 3 | 1276 | shim C2 TRUE_RICH -> `_override_boost` | healthy gas -> RM-001 1.0 / WRONG | 1276 |
| 4 | 1224 | shim C6 MAF_UNDERREAD -> `_override_boost` | MAF under-read -> SF-001 .95 / WRONG | 1224 |
| 5 | 1223 | same line, MAP-only car | SF-001 .95 / WRONG | 1223 |
| 6 | 1187 | shim `_health_contradicted` (Mode 06 rows not projected) | 4 failed monitors -> NF-001 green / FALSE-HEALTHY | 1187 |
| 7 | 1181 | shim `_health_contradicted` (cleared flag not read) | cleared memory -> NF-001 green / FALSE-HEALTHY | 1181 |
| 8 | 1238 | shim `_trims_contradict_health` returns a bool, no words | blocked trims never named / SILENT | 1238 |
| 9 | 1189 | `non_starter.json` NS-004/005 rpm row SUGGESTIVE | "Will not start" at 800 rpm / WRONG | 1189 |
| 10 | 1190 | `ignition_fault.json` IF-002, code is the only gate | knock sensor code -> "weak spark" .86 / WRONG | 1190 |
| 11 | 1193 | `rich_mixture.json` RM-004, code alone fires | P0087 on clean gas -> pump leaking .85 / WRONG | 1193 |
| 12 | 1200 | `ecu_fault.json` EF-003 code list | P0128 -> "closed loop off" / WRONG | 1200 |
| 13 | 1267 | same list | P0201, P0113 -> the same / WRONG | 1267 |
| 14 | 1191 | tag hints (shim) + tag lift (router) | an unrelated code changes the family / WRONG | 1191, `tagprobe_simp.py` |
| 15 | 1196 | same | P0112 (IAT) lifts lean / CONTRACT | `tagprobe_simp.py` |
| 16 | 1222 | `ingestion.py` VehicleDNA | the contract refuses each DNALab payload / DEAD | `dnapath_simp.py` |
| 17 | 1146/1147 | `_apply_competition` | 13 rules can never win (surveys) / DEAD | surveys + corpus 0 moved |
| 18 | 1220 | `power_loss_analytics.py` `_CO_BASELINE_*`, `_HC_BASELINE_PPM` | index 74.9 % with no pre-cat sample / WRONG label | 1220 |
| 19 | 1221 | `power_loss_analytics.py` `estimate_kinetic_loss` | power loss 24 % with no cylinder count / WRONG label | 1221 |
| 20 | 1169 | `perception_contradiction.select_perception_lambda` | analyser lambda -> SF-001/SF-002 .95 / WRONG | 1169 |
| 21 | 1174 | `detect`, zone test inside the era test | normal narrowband on a 1990 car -> SF-001 / WRONG | 1174 |
| 22 | 1175 | `no_fault.json` obd_lambda gate reads a zone value | healthy car loses NF-001 / UNSTABLE | 1175 |
| 23 | 1176 | `composition.py` forwards a clamped channel fault | 0.0 V -> green / FALSE-HEALTHY | 1176 |
| 24 | 1195 | shim `_resolve_single_source` "ff" | overrun frame MAP -> SF-005 / WRONG | 1195 |
| 25 | 1199 | same | cleared frame trims +22 -> LC-001 1.0 / WRONG | 1199 |
| 26 | 1179 | `lean_condition.json`, `rich_mixture.json` trim rows | bank 2 gives another answer than bank 1 / WRONG | 1179 |
| 27 | 1180 | same rows | STFT/LTFT split chooses the family / WRONG | 1180 |
| 28 | 1266 | `catalyst_failure.json` CF-002 | clean gas + LTFT +12 -> catalyst verdict .8 / WRONG | 1266 |
| 29 | 1163 | EL-001 / LC-001 split on the gas state | CO .09/.10 and NOx 100/101 flip the family / WRONG | 1163 |
| 30 | 1272 | same | 20 % air = lean, 40 % air = exhaust leak / WRONG | 1272 |
| 31 | 1182 | shim `_resolve_derived` (frame MAF only) | live MAF 0 g/s -> green / SILENT | 1182 |
| 32 | 1184 | live rpm not mapped into the payload | running with 0 rpm -> green / SILENT | 1184 |
| 33 | 1192 | `routing_tag_map.yaml`, DTC rows | P2187 is not read as P0171 / WRONG | 1192 |
| 34 | 1201 | `misfire.json` MF-001 display name | P0301 on clean gas -> "failed coil, plug or lead" 1.0 / WRONG text | 1201 |
| 35 | 1178 | aggregator ECT floor | ECT -40; the green banner does NOT reproduce at this sha | 1178 passes |
| 36 | 1284 | `_unknown_text` | block-test sign cut; the probed input does NOT reproduce it | 1284 passes |
| 37 | 1197 | tag map | misfire/ECU tags; the probed inputs do NOT reproduce it | 1197 passes |
| 38-55 | 1165, 1168, 1202, 1233, 1234, 1235, 1236, 1237, 1241, 1244, 1246, 1250, 1252, 1257, 1268, 1269, 1277, 1278 | see the row | see the row | UNPROVEN here (no probe run in this session) |

Count: 55 = 34 proven + 3 not reproduced + 18 not probed (the last two groups are "unproven", 21).

`T-AUD-` markers in non-test code: 232 lines (integration_shim.py 135, ingestion.py 28, fault_atlas_router.py 14, schema_v2.py 12,
perception_contradiction.py 11, vocabulary.py 10, delta_engine.py 7, power_loss_analytics.py 6, build_corpus.py 4,
lab_pipeline_aggregator.py 3, horizon_context_injector.py 1, render_case_library.py 1). Read in place; not traced row by row.
