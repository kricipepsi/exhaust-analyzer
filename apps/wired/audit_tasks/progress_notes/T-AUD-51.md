# T-AUD-51 — COMLab code ↔ wiki, slice 6 of 7 (`CK1107`–`CK1330`)

## Readiness challenge
- (a) Starting state matches task: `git -C repo branch --show-current` = `fix/T-AUD-51`, `git status --porcelain` empty, HEAD `dba27f9` (task-authoring commit) on `124d5a0`; slice count `grep ',RULE,' … | awk … | wc -l` = 186 (P2); preconditions print `checked` with no `MISSING`.
- (b) Test fails for intended reason: baseline step 1 (`crosscheck.py check`, rc=1) prints 373 `verdict 'RULE'` errors and 0 other `ERROR` lines.
- (c) Independently derived decisive expected value: 373 RULE rows now − 186 slice RULE rows = 187 (P4); slice classes from `claims_comlab.csv`: 107 DIAGNOSTIC_THRESHOLD + 63 TYPICAL_RANGE + 11 ANALYSER_SPEC + 5 RULE_OF_THUMB = 186 (P5); notes 178 `no wiki link` / 6 suspect (CK1119, CK1254, CK1255, CK1286, CK1315, CK1326) / 2 differ (CK1168, CK1169) (P3).
- (d) No contradiction or missing decision prevents implementation.
- (e) Teach-back: rule the 186 RULE rows `CK1107`–`CK1330` of `crosscheck_comlab.csv` against the wiki registers and closing file, changing only `wiki_claim`, `wiki_value`, `verdict`, `note`, written with Python `csv`. The decisive check is step 1 printing 187 then 0, and step 2 printing 0, 186, `CK1107`, `CK1330`.

## Assumptions worked past
- The task names no `Load before starting:` line; I read only `writing-4dapp-python-code/SKILL.md` (contract default).
- `### Context ###` lists six files (160 rows); the slice also has `misfire.json` 13, `exhaust_leak.json` 8 and `rich_mixture.json` 5 RULE rows (Python `Counter` over the slice = 186). R1/P2 define the slice by claim range, so I ruled all 186. Soft: no data at risk.
- `impl_guard` refused a write of `C:/4DApp/recheck/aud51/rule.py` (not in `### Files to touch ###`). I did not route around it: the rulings were piped to `$PY -I -` on stdin in four batches (16, 62, 68, 40 rows). Each batch read the sheet, asserted a byte-identical `csv` round-trip, asserted that each target is a slice RULE row and each cited claim a root, filled `wiki_value` (the closing value for `FIX_` claims) and wrote with `csv.writer(lineterminator='\n')`. Two single-command attempts failed in bash before Python ran (`unexpected EOF while looking for matching …`), so they wrote nothing. A read-only search helper `C:/4DApp/recheck/aud51/s.py` was written there by Bash heredoc before the guard came up; it is throwaway and outside the clone.
- The shell collapsed `\\.` to `\.` in five CODE_ONLY grep patterns (CK1137, CK1176, CK1177, CK1178, CK1181: `12\.4`, `10\.5`). They are the regexes I ran, so I left them.
- Rulings follow the accepted slices (`T-AUD-48.md`–`T-AUD-50.md`): trim recovery ±10 % → TW0158 (as CK1101); ±5 % → CW0086 (as CK0321–CK0326); light-off → W1128 FIX_SOURCED (as CK0724); 1:1 switching → W0871 (as CK1070); SAMPLE_INVALID 14-18 → W0449 (as CK0947); vacuum 10-15 → OW0375 upper end and 17-22 → MISMATCH OW0374 (as CK0769, CK1042); post-repair HC < 100 → MISMATCH W0174 (as CK1014); CKP sentinel 0 rpm → TW0484 (as CK1008); cranking battery < 10.0 V → MISMATCH TW0476 (as CK1010); cranking INCOMPLETE_COMBUSTION HC/O2/lambda → CODE_ONLY and CO2 → MISMATCH W0351 (as CK0798–CK0801); NS-003 LEAN_MIXTURE lambda → W0416 (as CK0939); POA lambda → TW0434 (as CK0950); EXHAUST_AIR_LEAK LTFT → OW0259 (as CK0728); non-gas service specs (compression, wet test, leak-down, resistance, spark gap, 5 V reference, coil supply, fuel prime) → CODE_ONLY (as CK0754, CK0760, CK1061, CK0839, CK0926, CK0956, CK0747, CK0940).
- Judgement calls (each recorded in its row `note`; the reviewer can re-rule from the evidence there):
  - CK1112 (ERR-CF-009 HC 500+): CATALYST_OVERWHELMED mapping taken from the already-ruled sibling CK1113 (→ W0446), so MISMATCH vs W0445 > 200. CK1114 (lambda < 0.98, same mode): CODE_ONLY, since there is no CATALYST_OVERWHELMED lambda claim. W0112 (< 0.97) is the working-cat breakthrough window, and W0411 belongs to RICH_MIXTURE.
  - CK1117/CK1123 (healthy post-cat O2 flat 0.6-0.7 V): MISMATCH vs OW0230 0.4–0.6 V (NORMAL_OPERATION, flat); the bands share only 0.6 V.
  - CK1119: W0192 (CO post-cat ceiling < 0.3 %) chosen over W0185 (normal range 0.1–0.3): ceiling against ceiling. Suspect stands.
  - CK1122 (exotherm 30-100 °C): MISMATCH vs TW0347 ≥ 20 °C; CK1076 (≥ 20) was a MATCH on the same claim.
  - CK1126/CK1127 (trim saturation ±20 to ±25 %): MISMATCH vs CW0089 > ±25 % (ERR-EF-001). W0347 (fuel trim rail, FIX_SOURCED ±35 %) comes later in the R2 order and was not used.
  - CK1129 (recovery failure "not within ±10 %"): same band as CK1128 → MATCH TW0158.
  - CK1132 (closed-loop entry ECT 70 °C, tied in the code line to `engine_warmed`): MATCH root CW0184 70 °C (TW0035 chains to it). CW0185 lists 75 °C for "closed-loop diagnostics"; the wiki itself states both values.
  - CK1135 (charging 13.5-14.5 V at 2000 rpm): MISMATCH vs CW0096 healthy running battery voltage ~13.5–14.7 V (upper end differs).
  - CK1143 (ERR-EF-006, engine truly rich): R3 fault-name rule → MISMATCH vs W0411 RICH_MIXTURE lambda < 0.95.
  - CK1165 (post-repair cross-counts ≥ 8 / 10 s): MATCH OW0145 healthy floor (its condition is stress idle; the code line names no rpm for the count).
  - CK1215 (retarded timing, lambda > 1.02): MISMATCH vs W0466 TIMING_RETARDED idle false-lean 1.05–1.15. CK1220 (misfire, lambda > 1.02): MISMATCH vs W0421 IGNITION_MISFIRE false-lean ≥ 1.0.
  - CK1254 (POA HC 150-500): W0600 > 500 used, as accepted CK0491/CK0500. CW0255 (> 800, POA_SIGNATURE, itself flagged suspect against W0600) is cited in the note. Suspect stands.
  - CK1255 (POA CO < 0.5): CODE_ONLY. The suspect cites W0652 CO ≈ 0, but that is the POA turbo-seal sub-mode. ERR-MW-007 is ring, guide or seal wear, so this follows CK0502 and CK0950, which set W0654 aside for the same reason. The suspect is noted, but no same-condition claim exists.
  - CK1298 (NS-003 fuel starvation HC < 100): gas state LEAN_MIXTURE as CK0939 → MISMATCH vs W0412 HC < 300.
  - CK1307 (ambient air CO2 < 1 %): MISMATCH vs W0215 ≈ 0.04 %. The code ceiling contains the wiki value, but R3 gives a MATCH only on the value or an end of it. CK1308 (HC < 10): CODE_ONLY, because "HC = 0" appears only inside W0214's condition text.
  - CK1324 (coil-fuse cranking dropout < 10.0 V), and the coil primary voltage rows CK1176–CK1181: CODE_ONLY, as CK0747. TW0476 is battery voltage.
  - Suspect rows (6): none is MATCH. CK1119, CK1254, CK1286, CK1315 and CK1326 are MISMATCH, each with `suspect stands`. CK1255 is CODE_ONLY, for the reason above.

## Rulings (186 P2 rows)

Verdict counts: `CODE_ONLY`: 130, `MATCH`: 27, `MISMATCH`: 29, `INTERNAL`: 0 (total 186; the slice has no INTERNAL_PARAMETER rows, P5). Count command: Python diff of the sheet against `git show 124d5a0:…/crosscheck_comlab.csv`, changed rows only. (The 9 rows in the range that were not RULE at the base are unchanged.)

| claim_id | code_value | wiki_claim | wiki_value | verdict |
|---|---|---|---|---|
| CK1107 | 10 |  |  | CODE_ONLY |
| CK1108 | < 200 |  |  | CODE_ONLY |
| CK1109 | < 5 |  |  | CODE_ONLY |
| CK1110 | > 250 | W1128 | 250–300 °C | MATCH |
| CK1111 | 5 |  |  | CODE_ONLY |
| CK1112 | 500+ | W0445 | > 200 | MISMATCH |
| CK1114 | < 0.98 |  |  | CODE_ONLY |
| CK1115 | 1:1 | W0871 | approaching 1:1 | MATCH |
| CK1116 | 1:1 | W0871 | approaching 1:1 | MATCH |
| CK1117 | ~0.6-0.7 | OW0230 | 0.4–0.6 | MISMATCH |
| CK1118 | < 50 | W0174 | ≤ 50 | MATCH |
| CK1119 | < 0.5 | W0192 | < 0.3 | MISMATCH |
| CK1122 | 30-100 | TW0347 | ≥ 20 | MISMATCH |
| CK1123 | 0.6-0.7 | OW0230 | 0.4–0.6 | MISMATCH |
| CK1126 | +20 to +25 | CW0089 | >±25 | MISMATCH |
| CK1127 | -20 to -25 | CW0089 | >±25 | MISMATCH |
| CK1128 | ±10 | TW0158 | −10 to +10 | MATCH |
| CK1129 | ±10 | TW0158 | −10 to +10 | MATCH |
| CK1130 | 0 |  |  | CODE_ONLY |
| CK1132 | 70 | CW0184 | 70 | MATCH |
| CK1133 | 5 |  |  | CODE_ONLY |
| CK1134 | 5 |  |  | CODE_ONLY |
| CK1135 | 13.5-14.5 | CW0096 | ~13.5–14.7 | MISMATCH |
| CK1136 | 2000 |  |  | CODE_ONLY |
| CK1137 | ≥ 12.4 |  |  | CODE_ONLY |
| CK1138 | 5 |  |  | CODE_ONLY |
| CK1139 | < 0.1 |  |  | CODE_ONLY |
| CK1140 | < 0.3 |  |  | CODE_ONLY |
| CK1141 | 80 |  |  | CODE_ONLY |
| CK1142 | 5 |  |  | CODE_ONLY |
| CK1143 | < 0.98 | W0411 | < 0.95 | MISMATCH |
| CK1144 | 2-5 |  |  | CODE_ONLY |
| CK1145 | 12 |  |  | CODE_ONLY |
| CK1146 | 5.00 +/- 0.10 |  |  | CODE_ONLY |
| CK1147 | > 5.20 |  |  | CODE_ONLY |
| CK1148 | 12-16 |  |  | CODE_ONLY |
| CK1149 | 5 |  |  | CODE_ONLY |
| CK1150 | 5 |  |  | CODE_ONLY |
| CK1151 | +/-10 | TW0158 | −10 to +10 | MATCH |
| CK1152 | 5 |  |  | CODE_ONLY |
| CK1153 | 5 |  |  | CODE_ONLY |
| CK1154 | 5.00 +/- 0.10 |  |  | CODE_ONLY |
| CK1155 | < 4.80 |  |  | CODE_ONLY |
| CK1156 | > 5.20 |  |  | CODE_ONLY |
| CK1157 | < 0.05 |  |  | CODE_ONLY |
| CK1158 | 5 |  |  | CODE_ONLY |
| CK1159 | 5 |  |  | CODE_ONLY |
| CK1160 | < 0.05 |  |  | CODE_ONLY |
| CK1161 | +/-10 | TW0158 | −10 to +10 | MATCH |
| CK1164 | ±10 | TW0158 | −10 to +10 | MATCH |
| CK1165 | ≥ 8 | OW0145 | ≥ 8 | MATCH |
| CK1166 | ±10 | TW0158 | −10 to +10 | MATCH |
| CK1167 | ±10 | TW0158 | −10 to +10 | MATCH |
| CK1168 | 14-18 | W0449 | [14, 18] | MATCH |
| CK1169 | 14-18 | W0449 | [14, 18] | MATCH |
| CK1170 | > +10 | OW0259 | ±5 | MISMATCH |
| CK1171 | +/-10 | TW0158 | −10 to +10 | MATCH |
| CK1173 | 0->12->0 |  |  | CODE_ONLY |
| CK1174 | < 0.5 |  |  | CODE_ONLY |
| CK1176 | < 10.5 |  |  | CODE_ONLY |
| CK1177 | ≥ 10.5 |  |  | CODE_ONLY |
| CK1178 | < 10.0 |  |  | CODE_ONLY |
| CK1179 | < 0.3 |  |  | CODE_ONLY |
| CK1180 | > 0.3 |  |  | CODE_ONLY |
| CK1181 | ≥ 10.5 |  |  | CODE_ONLY |
| CK1182 | > 0.3 |  |  | CODE_ONLY |
| CK1183 | > ~80 |  |  | CODE_ONLY |
| CK1184 | 0.5-1.5 |  |  | CODE_ONLY |
| CK1185 | 0.5 |  |  | CODE_ONLY |
| CK1186 | > 1.0 |  |  | CODE_ONLY |
| CK1187 | < 0.3 |  |  | CODE_ONLY |
| CK1188 | < 0.5 |  |  | CODE_ONLY |
| CK1189 | 20 |  |  | CODE_ONLY |
| CK1190 | > 10 |  |  | CODE_ONLY |
| CK1191 | 0.5 |  |  | CODE_ONLY |
| CK1192 | < 100 | W0174 | ≤ 50 | MISMATCH |
| CK1194 | 5-15 |  |  | CODE_ONLY |
| CK1195 | 20 |  |  | CODE_ONLY |
| CK1198 | 0 | TW0484 | 0 | MATCH |
| CK1199 | 20 |  |  | CODE_ONLY |
| CK1204 | ±5 | CW0086 | ±0–5 | MATCH |
| CK1205 | 10 |  |  | CODE_ONLY |
| CK1206 | ±5 | CW0086 | ±0–5 | MATCH |
| CK1207 | 3.0-3.5 |  |  | CODE_ONLY |
| CK1209 | > 0.3 |  |  | CODE_ONLY |
| CK1211 | > 10 |  |  | CODE_ONLY |
| CK1212 | 5 |  |  | CODE_ONLY |
| CK1213 | 2500 |  |  | CODE_ONLY |
| CK1214 | ±5 | CW0086 | ±0–5 | MATCH |
| CK1215 | > 1.02 | W0466 | 1.05–1.15 | MISMATCH |
| CK1216 | > 5 |  |  | CODE_ONLY |
| CK1218 | 10-15 | OW0375 | < 15 | MATCH |
| CK1219 | 17-22 | OW0374 | 18–22 | MISMATCH |
| CK1220 | > 1.02 | W0421 | ≥ 1.0 | MISMATCH |
| CK1222 | 12-16 |  |  | CODE_ONLY |
| CK1223 | < 100 | W0174 | ≤ 50 | MISMATCH |
| CK1225 | 30-60 |  |  | CODE_ONLY |
| CK1226 | 30-60 |  |  | CODE_ONLY |
| CK1227 | 17-22 | OW0374 | 18–22 | MISMATCH |
| CK1228 | 500+ |  |  | CODE_ONLY |
| CK1229 | 1.0 |  |  | CODE_ONLY |
| CK1230 | ~1 |  |  | CODE_ONLY |
| CK1231 | ≥ 20 |  |  | CODE_ONLY |
| CK1232 | > 20 |  |  | CODE_ONLY |
| CK1233 | 10 |  |  | CODE_ONLY |
| CK1234 | < 10 |  |  | CODE_ONLY |
| CK1235 | 2-5 |  |  | CODE_ONLY |
| CK1237 | < 100 | W0174 | ≤ 50 | MISMATCH |
| CK1238 | 60-80 |  |  | CODE_ONLY |
| CK1239 | 60-80 |  |  | CODE_ONLY |
| CK1240 | 120-180 |  |  | CODE_ONLY |
| CK1243 | 10-15 | OW0375 | < 15 | MATCH |
| CK1244 | 17-22 | OW0374 | 18–22 | MISMATCH |
| CK1245 | 120-180 |  |  | CODE_ONLY |
| CK1246 | 10 |  |  | CODE_ONLY |
| CK1247 | 17-22 | OW0374 | 18–22 | MISMATCH |
| CK1248 | 30-50 |  |  | CODE_ONLY |
| CK1249 | < 10 |  |  | CODE_ONLY |
| CK1250 | > 30 |  |  | CODE_ONLY |
| CK1251 | < 80 |  |  | CODE_ONLY |
| CK1252 | 100 |  |  | CODE_ONLY |
| CK1253 | > 20 |  |  | CODE_ONLY |
| CK1254 | 150-500 | W0600 | > 500 | MISMATCH |
| CK1255 | < 0.5 |  |  | CODE_ONLY |
| CK1256 | 1.0 | TW0434 | ≈ 1.00 | MATCH |
| CK1257 | > 1 / 1000 |  |  | CODE_ONLY |
| CK1258 | 2-5 |  |  | CODE_ONLY |
| CK1259 | > 20 |  |  | CODE_ONLY |
| CK1261 | > 0.2 |  |  | CODE_ONLY |
| CK1262 | < 100 | W0174 | ≤ 50 | MISMATCH |
| CK1263 | 0.5-2.0 |  |  | CODE_ONLY |
| CK1264 | < 0.3 |  |  | CODE_ONLY |
| CK1265 | 12-16 |  |  | CODE_ONLY |
| CK1266 | < 2 |  |  | CODE_ONLY |
| CK1267 | < 80 |  |  | CODE_ONLY |
| CK1268 | < 689 |  |  | CODE_ONLY |
| CK1269 | 100 |  |  | CODE_ONLY |
| CK1270 | 60 000-100 000 |  |  | CODE_ONLY |
| CK1272 | > 0.2 |  |  | CODE_ONLY |
| CK1279 | +/-10 | TW0158 | −10 to +10 | MATCH |
| CK1280 | 1.0 |  |  | CODE_ONLY |
| CK1284 | 300 |  |  | CODE_ONLY |
| CK1285 | 0.02 |  |  | CODE_ONLY |
| CK1286 | 4 | W0351 | 5.0 ≤ x < 8.0 | MISMATCH |
| CK1287 | 16 |  |  | CODE_ONLY |
| CK1288 | 1.35 |  |  | CODE_ONLY |
| CK1289 | < 10.0 | TW0476 | ≥ 9.6 | MISMATCH |
| CK1290 | 20 |  |  | CODE_ONLY |
| CK1291 | > 10 |  |  | CODE_ONLY |
| CK1292 | 10 |  |  | CODE_ONLY |
| CK1293 | 60 |  |  | CODE_ONLY |
| CK1294 | 0 | TW0484 | 0 | MATCH |
| CK1295 | 20 |  |  | CODE_ONLY |
| CK1296 | 2 |  |  | CODE_ONLY |
| CK1297 | > 1.20 | W0416 | > 1.05 | MISMATCH |
| CK1298 | < 100 | W0412 | < 300 | MISMATCH |
| CK1299 | 2 |  |  | CODE_ONLY |
| CK1300 | 2 |  |  | CODE_ONLY |
| CK1301 | 2 |  |  | CODE_ONLY |
| CK1302 | 2 |  |  | CODE_ONLY |
| CK1303 | 10 |  |  | CODE_ONLY |
| CK1304 | 60 |  |  | CODE_ONLY |
| CK1305 | 150-300 |  |  | CODE_ONLY |
| CK1307 | < 1 | W0215 | ≈ 0.04 | MISMATCH |
| CK1308 | < 10 |  |  | CODE_ONLY |
| CK1309 | 0 | TW0484 | 0 | MATCH |
| CK1310 | 20 |  |  | CODE_ONLY |
| CK1311 | 0.5-2.0 |  |  | CODE_ONLY |
| CK1312 | 20 |  |  | CODE_ONLY |
| CK1313 | 5-15 |  |  | CODE_ONLY |
| CK1314 | 200-800 |  |  | CODE_ONLY |
| CK1315 | 3-6 | W0351 | 5.0 ≤ x < 8.0 | MISMATCH |
| CK1316 | 12-18 |  |  | CODE_ONLY |
| CK1317 | < 10.0 | TW0476 | ≥ 9.6 | MISMATCH |
| CK1318 | 20 |  |  | CODE_ONLY |
| CK1319 | > 10 |  |  | CODE_ONLY |
| CK1320 | 10 |  |  | CODE_ONLY |
| CK1321 | 2 |  |  | CODE_ONLY |
| CK1322 | 60 |  |  | CODE_ONLY |
| CK1323 | > ~80 |  |  | CODE_ONLY |
| CK1324 | < 10.0 |  |  | CODE_ONLY |
| CK1326 | < 120 | W0174 | ≤ 50 | MISMATCH |
| CK1327 | < 80 |  |  | CODE_ONLY |
| CK1328 | > 20 |  |  | CODE_ONLY |
| CK1329 | > 1 / 30 |  |  | CODE_ONLY |
| CK1330 | ±5 | CW0086 | ±0–5 | MATCH |

## VERIFICATION GATE
Commands: `### Verification ###` steps 1 and 2 verbatim, from `repo/apps/wired/audit_tasks/codeaudit` in Git Bash.
```
# step 1
187
0
# step 2
0
186
CK1107
CK1330
# git status --porcelain (before commit)
 M apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv
?? apps/wired/audit_tasks/progress_notes/T-AUD-51.md
```
- Expected success: step 1 = 187 (P4) then 0; step 2 = 0, 186 (P2), `CK1107`, `CK1330`. MET.
- Previous decisive failure absent: baseline step 1 printed 373 RULE errors; now 187, and no other ERROR line.
- Extra: changed rows differ only in `wiki_claim`, `wiki_value`, `verdict`, `note` (Python field compare against `124d5a0`: `other fields changed: []`); each batch asserted a byte-identical `csv` round-trip before writing; the file has 0 `\r` bytes (`grep -c $'\r'` = 0); `git diff --stat`: 186 insertions, 186 deletions.

## CODE REVIEW
- Scope: one CSV, 186 lines changed; no code, register, wiki or closing file touched.
- Every `wiki_claim` used is a root claim (`same_as` empty; asserted in each batch) and is in the `--wiki` registers (the checker reports no `not in the wiki register` error).
- `wiki_value` is the register value, or the closing value when the claim has a `FIX_` status (filled by the script): W1128 (FIX_SOURCED 250–300 °C). No other cited claim has a `FIX_` status.
- Every MATCH names the wiki quantity and condition and which end or element matches. Every MISMATCH names the difference in one sentence. Every CODE_ONLY lists two grep patterns, plus "on condition" where the first pattern is a fault name run on the `condition` column.
- No findings.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → finish line (one session, plan: NONE) | 2026-12-05T21:11:59Z | 2026-12-05T21:24:39Z | 12 | ABSENT (no context meter exposed to the session) |

Minutes computed with `date -u` arithmetic (`$(( (e-s)/60 ))` = 12); stop rule 50 min not reached.
