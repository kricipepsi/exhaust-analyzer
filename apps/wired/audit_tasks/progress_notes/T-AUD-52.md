# T-AUD-52 — COMLab code ↔ wiki, slice 7 of 7 (`CK1331`–`CK1615`)

## Readiness challenge
- (a) Starting state matches task: `git -C repo branch --show-current` = `fix/T-AUD-52`, `git status --porcelain` empty, HEAD `e454ab7` (task-authoring commit) on `86f9256`; preconditions print `checked` with no `MISSING`. The slice count is 187, not the 186 printed in `### First action ###`; 187 is P2. Soft finding 1 in `T-AUD-52.blocker.json`.
- (b) Test fails for intended reason: baseline step 1 (`crosscheck.py check`, rc=1) prints 187 `verdict 'RULE'` errors and 0 other `ERROR` lines.
- (c) Independently derived decisive expected value: 187 RULE rows now − 187 slice RULE rows = 0 (P4); slice classes from `claims_comlab.csv`: 106 TYPICAL_RANGE + 32 RULE_OF_THUMB + 27 INTERNAL_PARAMETER + 19 DIAGNOSTIC_THRESHOLD + 2 ANALYSER_SPEC + 1 PHYSICAL_CONSTANT = 187 (P5); 16 rows carry a suspect (P3).
- (d) No contradiction or missing decision prevents implementation (two soft findings, recorded).
- (e) Teach-back: rule the 187 RULE rows `CK1331`–`CK1615` of `crosscheck_comlab.csv` against the wiki registers and the closing file, changing only `wiki_claim`, `wiki_value`, `verdict` and `note`, and write with Python `csv`. The decisive check is step 1 printing 0, 0 and `CROSSCHECK OK crosscheck_comlab.csv rows 1338`, and step 2 printing 0, 187, `CK1331`, `CK1615`.

## Assumptions worked past
- The task names no `Load before starting:` line; I read only `writing-4dapp-python-code/SKILL.md` (contract default) and the blocker skill.
- `### Context ###` lists six files (186 rows); the slice also has `tag_discriminator.yaml` 1 (CK1615). R1/P2 define the slice by claim range, so I ruled all 187. Soft finding 2 in `T-AUD-52.blocker.json`.
- Method: the rulings live in a throwaway script outside the clone (`C:/Users/Petra/AppData/Local/Temp/rule52.py`, Git Bash `/tmp`), written with the Write tool because a Bash heredoc of it failed in bash before Python ran (`unexpected EOF while looking for matching`). The script asserts that the sheet does a byte-identical `csv` round-trip, that every target is a slice RULE row, and that every cited claim is a root (`same_as` empty). It fills `wiki_value` from the register, or from the closing value for a `FIX_` claim, and writes with `csv.writer(lineterminator='\n')`. A dry run (`grep` mode) re-ran both grep patterns of every CODE_ONLY and INTERNAL row on the root claims of all seven registers (pattern 1 on the `condition` column where the note says "on condition"). Every co-hit was read and named in its note (TW0498/TW0499, the VACUUM_REGULATOR claims, W0117, VW0192), and none states the same quantity under the same condition.
- Rulings follow the accepted slices: trim recovery ±5 % → CW0086 (as CK1204); ±10 % → TW0158 (as CK1101, CK1071); upstream O2 switching > 0.5 Hz / < 0.25 Hz → MISMATCH OW0146 / OW0147 (as CK1021, CK1022); stuck rich > 0.7 V → MISMATCH OW0079 (as CK0859); stuck lean < 0.2 V → OW0078 (as CK0860); MAF ~1 g/s/L → TW0238 (as CK0643); ECT −40 °C sentinel → CW0106 (as CK1006); catalyst-monitor ECT precondition → CW0184 (as CK1072); leaking-injector LTFT → MISMATCH OW0167 (as CK0820); post-repair HC < 100 → MISMATCH W0174 (as CK1326); symptom-prior cap 0.65 → CW0388 (as CK0089); HC > 1000 misfire → W0417 (as CK0970); rail pressure 3.0-3.5 bar, 5 V reference, O2 start delay, closed-loop entry time, baro → CODE_ONLY (as CK1207, CK1142, CK1026, CK1133, CK0082, CK0238). Delta rows → CODE_ONLY when the wiki states only levels for the fault (as CK0626).
- Judgement calls (each recorded in its row `note`; the reviewer can re-rule from the evidence there):
  - CK1336 (ERR-RM-006 actual coolant > 80 °C, warm engine before the gas test): MATCH W0933, closing FIX_SOURCED ≥ 80 °C (warm-engine precondition before any gas interpretation). CW0184 70 °C is the trim-analytics threshold. CK1368 (catalyst efficiency test ECT > 80 °C) is a catalyst-monitor gate, so it follows CK1072: MISMATCH CW0184 70 °C, and the suspect stands.
  - CK1360 (ERR-SF-003: MAF low at idle with trim > +15 %): MISMATCH CW0434 (MAF under-report idle STFT 0 … +8 % at low idle). OW0126 > +15 % is at stress idle, another condition.
  - CK1364 (MAP 30-50 kPa warm NA idle): MISMATCH TW0511 ≈ 30 – 40 kPa (curb idle). TW precedes OW in the R2 order; OW0095 (25–35 kPa) is named in the note.
  - CK1371 (MAF 2 g/s for a 2.0 L engine): MATCH TW0238. The same source line states "about 1 g/s per litre", which is the TW0238 rate; 2 g/s is that rate × 2.0 L. The suspect is RESOLVED. CK1372 (the 2.0 L example displacement) is CODE_ONLY.
  - CK1331 (trims "recover toward 0 %" after the EVAP purge is isolated): CODE_ONLY, because the code states a direction, not a band. Ruling it MATCH on the 0 end of CW0086 ±0–5 would stretch "one end of that wiki value".
  - CK1386/CK1391/CK1396 (era lambda tolerances): MATCH CW0153/CW0154/CW0155. The register's era-sensitivity-mask claims (CW0178/CW0180/CW0182) chain to these roots. Each suspect compares the tolerance with the UK MOT legal band W1112, another quantity and condition (R3), so it is wrong as a defect. The note says why.
  - CK1416 (65 % cap via the load_state context modifier): MATCH CW0364. CK1419 (65 % ceiling): MATCH CW0116. CK1615 (`discriminator_weight` 0.10, the DTC routing_tags rank weight): MATCH CW0323 (DTC routing tag weight 0.10, additive ranker).
  - CK1538/CK1543 (O2 sensor 0.1 V lean bias / 0.9 V rich bias): MATCH the lower end of OW0296 (O2_SENSOR_BIASED_LOW 0.1–0.3 V) and the upper end of OW0300 (O2_SENSOR_BIASED_HIGH 0.7–0.9 V).
  - CK1486 (ignition-coil breakdown HC > 1000 ppm pre-TWC): MATCH W0417, which states no sampling point (as CK0970). CK1493 (vacuum leak lambda > 1.05): MATCH W0416 LEAN_MIXTURE.
  - CK1492 (vacuum-leak NOx > +1500 ppm engine-out): CODE_ONLY. W0227 (> 1500 ppm) is the under-load EGR, cooling or timing fault band, and W1492 is an idle-baseline envelope.
  - The symptom_prior.yaml regime multipliers (CK1595–CK1614, INTERNAL_PARAMETER): INTERNAL. The symptom-family prior bands CK1447–CK1476 are RULE_OF_THUMB, so they are CODE_ONLY, not INTERNAL.
  - Suspect rows (16): none is MATCH on a live suspect. CK1349, CK1350, CK1351, CK1353, CK1355 and CK1368 are MISMATCH with `suspect stands`. CK1517 and CK1545 are CODE_ONLY with `suspect stands`: CK1545's cited W1564 is an absolute CO level, not a delta. CK1359, CK1371 and CK1374 are MATCH; their suspect is RESOLVED (T-AUD-24d). CK1376 and CK1378 are CODE_ONLY with RESOLVED suspects. CK1386, CK1391 and CK1396 are MATCH, with the suspect shown wrong as above.

## Rulings (187 P2 rows)

Verdict counts: `CODE_ONLY`: 128, `MATCH`: 29, `MISMATCH`: 10, `INTERNAL`: 20 (total 187). Count command: the ruling script `table` mode (`collections.Counter` over the 187 written verdicts); cross-checked by a field diff against `git show 86f9256:…/crosscheck_comlab.csv` (187 changed rows).

| claim_id | code_value | wiki_claim | wiki_value | verdict |
|---|---|---|---|---|
| CK1331 | 0 |  |  | CODE_ONLY |
| CK1332 | ±5 | CW0086 | ±0–5 | MATCH |
| CK1333 | 500 |  |  | CODE_ONLY |
| CK1334 | ±5 | CW0086 | ±0–5 | MATCH |
| CK1335 | < 60 |  |  | CODE_ONLY |
| CK1336 | > 80 | W0933 | ≥ 80 °C | MATCH |
| CK1337 | 3 |  |  | CODE_ONLY |
| CK1338 | ±5 | CW0086 | ±0–5 | MATCH |
| CK1339 | 3.0-3.5 |  |  | CODE_ONLY |
| CK1340 | ±5 | CW0086 | ±0–5 | MATCH |
| CK1341 | ~0.3 |  |  | CODE_ONLY |
| CK1342 | 10 |  |  | CODE_ONLY |
| CK1343 | < -15 | OW0167 | < −10 | MISMATCH |
| CK1344 | +/-10 | TW0158 | −10 to +10 | MATCH |
| CK1347 | < 100 | W0174 | ≤ 50 | MISMATCH |
| CK1349 | > 0.5 | OW0146 | 2–5 | MISMATCH |
| CK1350 | 1-2 | OW0146 | 2–5 | MISMATCH |
| CK1351 | < 0.25 | OW0147 | < 0.5 | MISMATCH |
| CK1353 | > 0.5 | OW0146 | 2–5 | MISMATCH |
| CK1354 | ±5 | CW0086 | ±0–5 | MATCH |
| CK1355 | > 0.7 | OW0079 | > 0.85 | MISMATCH |
| CK1356 | < 0.2 | OW0078 | < 0.2 | MATCH |
| CK1357 | > 300 |  |  | CODE_ONLY |
| CK1358 | 30 |  |  | CODE_ONLY |
| CK1359 | 1 | TW0238 | ≈ 1 | MATCH |
| CK1360 | > +15 | CW0434 | 0 … +8 | MISMATCH |
| CK1361 | ±5 | CW0086 | ±0–5 | MATCH |
| CK1362 | 100-103 |  |  | CODE_ONLY |
| CK1363 | > 3 |  |  | CODE_ONLY |
| CK1364 | 30-50 | TW0511 | ≈ 30 – 40 | MISMATCH |
| CK1365 | > 15 |  |  | CODE_ONLY |
| CK1366 | 5 |  |  | CODE_ONLY |
| CK1367 | 5 |  |  | CODE_ONLY |
| CK1368 | > 80 | CW0184 | 70 | MISMATCH |
| CK1369 | ±10 | TW0158 | −10 to +10 | MATCH |
| CK1370 | < 0.5 |  |  | CODE_ONLY |
| CK1371 | 2 | TW0238 | ≈ 1 | MATCH |
| CK1372 | 2.0 |  |  | CODE_ONLY |
| CK1373 | +/-10 | TW0158 | −10 to +10 | MATCH |
| CK1374 | -40 | CW0106 | ≤ −40 | MATCH |
| CK1375 | 5 |  |  | CODE_ONLY |
| CK1376 | 0.2-0.3 |  |  | CODE_ONLY |
| CK1377 | 90 |  |  | CODE_ONLY |
| CK1378 | 2-3 |  |  | CODE_ONLY |
| CK1379 | 20 |  |  | CODE_ONLY |
| CK1380 | +/-10 | TW0158 | −10 to +10 | MATCH |
| CK1386 | 0.10 | CW0153 | 0.10 | MATCH |
| CK1391 | 0.05 | CW0154 | 0.05 | MATCH |
| CK1396 | 0.02 | CW0155 | 0.02 | MATCH |
| CK1416 | 65 | CW0364 | 65 | MATCH |
| CK1417 | 0.65 | CW0388 | 0.65 | MATCH |
| CK1418 | ~35 |  |  | CODE_ONLY |
| CK1419 | 65 | CW0116 | 65 | MATCH |
| CK1433 | 0.65 | CW0388 | 0.65 | MATCH |
| CK1436 | 64 |  |  | CODE_ONLY |
| CK1437 | 21 |  |  | CODE_ONLY |
| CK1438 | 15 |  |  | CODE_ONLY |
| CK1440 | 6.26 |  |  | CODE_ONLY |
| CK1441 | 6.16 |  |  | CODE_ONLY |
| CK1442 | 5.23 |  |  | CODE_ONLY |
| CK1443 | 5.01 |  |  | CODE_ONLY |
| CK1444 | 4.43 |  |  | CODE_ONLY |
| CK1447 | 50 |  |  | CODE_ONLY |
| CK1448 | 70 |  |  | CODE_ONLY |
| CK1449 | 20 |  |  | CODE_ONLY |
| CK1450 | 30 |  |  | CODE_ONLY |
| CK1451 | < 10 |  |  | CODE_ONLY |
| CK1452 | 50 |  |  | CODE_ONLY |
| CK1453 | 70 |  |  | CODE_ONLY |
| CK1454 | 20 |  |  | CODE_ONLY |
| CK1455 | 30 |  |  | CODE_ONLY |
| CK1456 | < 10 |  |  | CODE_ONLY |
| CK1457 | 50 |  |  | CODE_ONLY |
| CK1458 | 70 |  |  | CODE_ONLY |
| CK1459 | 20 |  |  | CODE_ONLY |
| CK1460 | 30 |  |  | CODE_ONLY |
| CK1461 | < 10 |  |  | CODE_ONLY |
| CK1462 | 50 |  |  | CODE_ONLY |
| CK1463 | 70 |  |  | CODE_ONLY |
| CK1464 | 20 |  |  | CODE_ONLY |
| CK1465 | 30 |  |  | CODE_ONLY |
| CK1466 | < 10 |  |  | CODE_ONLY |
| CK1467 | 50 |  |  | CODE_ONLY |
| CK1468 | 70 |  |  | CODE_ONLY |
| CK1469 | 20 |  |  | CODE_ONLY |
| CK1470 | 30 |  |  | CODE_ONLY |
| CK1471 | < 10 |  |  | CODE_ONLY |
| CK1472 | 50 |  |  | CODE_ONLY |
| CK1473 | 70 |  |  | CODE_ONLY |
| CK1474 | 20 |  |  | CODE_ONLY |
| CK1475 | 30 |  |  | CODE_ONLY |
| CK1476 | < 10 |  |  | CODE_ONLY |
| CK1480 | ~0.15 |  |  | CODE_ONLY |
| CK1481 | 0.61 |  |  | CODE_ONLY |
| CK1482 | 0.26 |  |  | CODE_ONLY |
| CK1483 | 11.01 |  |  | CODE_ONLY |
| CK1485 | 0 |  |  | CODE_ONLY |
| CK1486 | > 1000 | W0417 | > 1000 | MATCH |
| CK1487 | +60 |  |  | CODE_ONLY |
| CK1488 | -40 |  |  | CODE_ONLY |
| CK1489 | +6 |  |  | CODE_ONLY |
| CK1490 | +150 |  |  | CODE_ONLY |
| CK1491 | -0.3 |  |  | CODE_ONLY |
| CK1492 | >+1500 |  |  | CODE_ONLY |
| CK1493 | > 1.05 | W0416 | > 1.05 | MATCH |
| CK1494 | +297 |  |  | CODE_ONLY |
| CK1495 | +211 |  |  | CODE_ONLY |
| CK1496 | +378 |  |  | CODE_ONLY |
| CK1497 | +7 |  |  | CODE_ONLY |
| CK1498 | +168 |  |  | CODE_ONLY |
| CK1499 | +782 |  |  | CODE_ONLY |
| CK1500 | -86 |  |  | CODE_ONLY |
| CK1501 | +3 |  |  | CODE_ONLY |
| CK1502 | +200 |  |  | CODE_ONLY |
| CK1503 | +1.5 |  |  | CODE_ONLY |
| CK1504 | -15 |  |  | CODE_ONLY |
| CK1505 | < -10 |  |  | CODE_ONLY |
| CK1506 | +5 to +15 |  |  | CODE_ONLY |
| CK1507 | -100 |  |  | CODE_ONLY |
| CK1508 | -100 |  |  | CODE_ONLY |
| CK1509 | -100 |  |  | CODE_ONLY |
| CK1510 | +300 |  |  | CODE_ONLY |
| CK1511 | +1.5 |  |  | CODE_ONLY |
| CK1512 | -20 |  |  | CODE_ONLY |
| CK1513 | +150 |  |  | CODE_ONLY |
| CK1514 | -0.2 |  |  | CODE_ONLY |
| CK1515 | -50 |  |  | CODE_ONLY |
| CK1516 | +49 |  |  | CODE_ONLY |
| CK1517 | -5 |  |  | CODE_ONLY |
| CK1518 | +352 |  |  | CODE_ONLY |
| CK1519 | +15 to +30 |  |  | CODE_ONLY |
| CK1520 | +1284.6 |  |  | CODE_ONLY |
| CK1521 | +3175 |  |  | CODE_ONLY |
| CK1522 | 8.49 |  |  | CODE_ONLY |
| CK1523 | +201.2 |  |  | CODE_ONLY |
| CK1524 | 0.77 |  |  | CODE_ONLY |
| CK1526 | +31 |  |  | CODE_ONLY |
| CK1527 | +218 |  |  | CODE_ONLY |
| CK1528 | -40 |  |  | CODE_ONLY |
| CK1529 | +16 |  |  | CODE_ONLY |
| CK1530 | -28 |  |  | CODE_ONLY |
| CK1531 | -51 |  |  | CODE_ONLY |
| CK1532 | +151 |  |  | CODE_ONLY |
| CK1533 | +11 |  |  | CODE_ONLY |
| CK1534 | 0 |  |  | CODE_ONLY |
| CK1535 | +60 |  |  | CODE_ONLY |
| CK1536 | -40 |  |  | CODE_ONLY |
| CK1537 | +6 |  |  | CODE_ONLY |
| CK1538 | 0.1 | OW0296 | 0.1–0.3 | MATCH |
| CK1539 | +249 |  |  | CODE_ONLY |
| CK1540 | +150 |  |  | CODE_ONLY |
| CK1541 | +33 |  |  | CODE_ONLY |
| CK1542 | +11 |  |  | CODE_ONLY |
| CK1543 | 0.9 | OW0300 | 0.7–0.9 | MATCH |
| CK1544 | +317 |  |  | CODE_ONLY |
| CK1545 | +410 |  |  | CODE_ONLY |
| CK1546 | +61 |  |  | CODE_ONLY |
| CK1547 | +9 |  |  | CODE_ONLY |
| CK1548 | +169 |  |  | CODE_ONLY |
| CK1549 | +34 |  |  | CODE_ONLY |
| CK1550 | +3 |  |  | CODE_ONLY |
| CK1551 | +11 |  |  | CODE_ONLY |
| CK1589 | 5 |  |  | CODE_ONLY |
| CK1591 | 5 |  |  | CODE_ONLY |
| CK1593 | 0.10 | CW0403 | 0.10 | MATCH |
| CK1594 | 0.65 | CW0388 | 0.65 | MATCH |
| CK1595 | 1.0 |  |  | INTERNAL |
| CK1596 | 1.0 |  |  | INTERNAL |
| CK1597 | 1.5 |  |  | INTERNAL |
| CK1598 | 0.8 |  |  | INTERNAL |
| CK1599 | 1.0 |  |  | INTERNAL |
| CK1600 | 0.5 |  |  | INTERNAL |
| CK1601 | 0.5 |  |  | INTERNAL |
| CK1602 | 0.5 |  |  | INTERNAL |
| CK1603 | 1.0 |  |  | INTERNAL |
| CK1604 | 1.0 |  |  | INTERNAL |
| CK1605 | 1.0 |  |  | INTERNAL |
| CK1606 | 1.0 |  |  | INTERNAL |
| CK1607 | 0.5 |  |  | INTERNAL |
| CK1608 | 1.0 |  |  | INTERNAL |
| CK1609 | 2.0 |  |  | INTERNAL |
| CK1610 | 0.5 |  |  | INTERNAL |
| CK1611 | 0.5 |  |  | INTERNAL |
| CK1612 | 1.5 |  |  | INTERNAL |
| CK1613 | 1.5 |  |  | INTERNAL |
| CK1614 | 0.5 |  |  | INTERNAL |
| CK1615 | 0.10 | CW0323 | 0.10 | MATCH |

## VERIFICATION GATE
Commands: `### Verification ###` steps 1 and 2 verbatim, from `repo/apps/wired/audit_tasks/codeaudit` in Git Bash.
```
# step 1
0
0
CROSSCHECK OK crosscheck_comlab.csv rows 1338
# step 2
0
187
CK1331
CK1615
# git status --porcelain (before commit)
 M apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv
?? apps/wired/audit_tasks/progress_notes/T-AUD-52.blocker.json
?? apps/wired/audit_tasks/progress_notes/T-AUD-52.md
```
- Expected success: step 1 = 0 (P4), 0, P6; step 2 = 0, 187 (P2), `CK1331`, `CK1615`. MET.
- Previous decisive failure absent: baseline step 1 printed 187 RULE errors (rc=1); now 0, no other ERROR line, and the checker prints `CROSSCHECK OK … rows 1338 {'CODE_ONLY': 525, 'INTERNAL': 435, 'MATCH': 236, 'MISMATCH': 142}`.
- Extra: Python field compare against `86f9256`: 187 changed rows, `other fields changed: []`; the script asserted a byte-identical `csv` round-trip before writing; 0 `\r` bytes (`grep -c $'\r'` = 0); `git diff --stat`: 187 insertions, 187 deletions.

## CODE REVIEW
- Scope: one CSV, 187 lines changed; no code, register, wiki or closing file touched.
- Every `wiki_claim` used is a root claim (asserted in the script) in the `--wiki` registers (the checker reports no unknown-claim error).
- `wiki_value` is the register value, or the closing value for a `FIX_` claim: W0933 (FIX_SOURCED ≥ 80 °C). No other cited claim has a `FIX_` status.
- Every MATCH names the wiki quantity and condition, and says which end or element matches. Every MISMATCH names the difference in one sentence. Every CODE_ONLY lists two grep patterns, with "on condition" where the first pattern is a fault name run on the `condition` column. Every INTERNAL says what it scales.
- No findings.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → finish line (one session, plan: NONE) | 2026-12-05T21:26:32Z | 2026-12-05T21:35:26Z | 8 | ABSENT (no context meter exposed to the session) |

Minutes computed with `date -u` arithmetic (`$(( (e-s)/60 ))` = 8); the 50 min stop rule was not reached.
